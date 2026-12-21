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
