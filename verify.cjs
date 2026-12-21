// Run with node verify.cjs
const assert = require('node:assert/strict');
const {estimate} = require('./public/assets/calculate.js');
const example = {count:400, before:8, after:2, rate:30, monthly:200, upfront:3000};
const run = changes => estimate({...example,...changes});
assert.deepEqual(run({}), {hours:40,net:1000,year:9000,payback:3});
assert.deepEqual(run({after:5}), {hours:20,net:400,year:1800,payback:7.5});
assert.equal(run({monthly:1200}).payback,null);
assert.equal(run({upfront:0}).payback,0);
assert.deepEqual(run({count:0}), {hours:0,net:-200,year:-5400,payback:null});
assert.equal(run({after:11}).hours,-20);
assert.equal(run({count:1,before:4.5,after:3,rate:20,monthly:0}).net,.5);
console.log('PASS: 7 calculator cases');

// Exercise native form payload filtering and source persistence without a network request.
const script = require('node:fs').readFileSync('public/assets/site.js','utf8');
const cache = new Map();
function visit(referrer, search='', storage={getItem:k=>cache.get(k),setItem:(k,v)=>cache.set(k,v)}) {
  const elements = {page:{value:'/test/'}, entryPage:{}, sourceHost:{}, detectedSource:{}};
  const formData = new Map([['company',' '],['service',''],['referral','Recommendation'],['bot-field','']]);
  const form = {elements,addEventListener:(event,callback)=>callback({formData})};
  const document = {referrer,querySelector:q=>q.startsWith('form') ? form : null};
  require('node:vm').runInNewContext(script,{document,location:{hostname:'aetherflow.tech',search},URL,URLSearchParams,sessionStorage:storage});
  assert.deepEqual([...formData.keys()],['referral','bot-field']);
  return elements.detectedSource.value;
}
assert.equal(visit('', '?utm_source=private-value'),'Direct or unknown');
assert.equal(visit('https://www.google.co.uk/'),'Google (referrer)');
assert.equal(visit('https://aetherflow.tech/'),'Google (referrer)');
assert.equal(visit('https://www.perplexity.ai/'),'Perplexity (referrer)');
assert.equal(visit('https://fakechatgpt.com/'),'Other referral');
assert.equal(visit('', '?utm_source=chatgpt.com'),'ChatGPT (UTM)');
assert.equal(visit('https://lnkd.in/', '', null),'LinkedIn (referrer)');
console.log('PASS: 7 attribution scenarios and optional fields');

// Offline checks for the two committed manual n8n templates.
const vm = require('node:vm');
const observed=['template,case,expected,observed,pass'];
for (const [slug,count] of [['crm-routing',10],['ai-reply-routing',12]]) {
  const flow = require('./public/templates/'+slug+'.json');
  assert.equal(flow.active,false);
  assert.equal(flow.nodes.length,7);
  const notes=flow.nodes.slice(4);
  assert.ok(notes.every(n=>n.type==='n8n-nodes-base.stickyNote'));
  assert.deepEqual(notes.map(n=>n.parameters.color),[1,7,7]);
  const overview=notes[0].parameters.content;
  const words=overview.trim().split(/\s+/).length;
  assert.ok(words >= 100 && words <= 300);
  assert.ok(overview.includes('### How it works') && overview.includes('### Setup'));
  assert.ok(notes.slice(1).every(n=>n.parameters.content.trim().split(/\s+/).length<50));
  assert.equal(flow.nodes[0].type,'n8n-nodes-base.manualTrigger');
  assert.equal(flow.nodes[4].type,'n8n-nodes-base.stickyNote');
  assert.equal(Object.keys(flow.connections).length,3);
  const run = (node,rows) => vm.runInNewContext('(function(){'+node.parameters.jsCode+'})()',{$input:{all:()=>rows}},{timeout:1000});
  let rows=[];
  for (let i=1;i<=3;i++) {
    const node=flow.nodes[i];
    assert.equal(node.type,'n8n-nodes-base.code');
    assert.deepEqual(flow.connections[flow.nodes[i-1].name].main,[[{node:node.name,type:'main',index:0}]]);
    rows=run(node,rows);
    assert.equal(rows.length,count);
  }
  assert.ok(rows.every(r=>r.json.pass));
  for (const {json:r} of rows) observed.push([slug,r.id,r.expected,r.decision,r.pass].join(','));
  const changed=run(flow.nodes[1],[]);
  changed[0].json.expected='wrong';
  assert.throws(()=>run(flow.nodes[3],run(flow.nodes[2],changed)),/Unexpected outcome/);
  console.log('PASS:',slug,count,'fixtures and deliberate mismatch');
}

assert.equal(require('node:fs').readFileSync('public/templates/routing-results.csv','utf8').trim().replaceAll('\r',''), observed.join('\n'));
