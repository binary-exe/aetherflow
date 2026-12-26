// Usage: node check.cjs, --mock FILE or --verify LOG
// Only the manual trigger and a copy with local substitutes for all services run.
const fs = require('node:fs'), path = require('node:path'), assert = require('node:assert/strict');
const workflow=JSON.parse(fs.readFileSync(path.join(__dirname,'gmail-reply-triage.json'),'utf8'));
const get=(name,w=workflow)=>w.nodes.find(n=>n.name===name);
const raw=(name)=>get(name).parameters.jsCode;
assert.equal(workflow.active,false);
assert.equal(raw('Test the same policy'),raw('Apply reply policy'));
assert.equal(get('Create unsent Gmail draft').parameters.resource,'draft');
assert.equal(get('Create unsent Gmail draft').parameters.operation,'create');
assert.equal(workflow.nodes.filter(n=>n.type.endsWith('.gmail')).length,1);
assert(!workflow.nodes.some(n=>n.credentials));
// Verify the exact free-tier request contract and fail-closed behavior.
const classifier=get('Classify reply with Groq');
assert.equal(classifier.parameters.url,'https://api.groq.com/openai/v1/chat/completions');
assert.equal(classifier.parameters.authentication,'genericCredentialType');
assert.equal(classifier.parameters.genericAuthType,'httpHeaderAuth');
assert.equal(classifier.onError,'continueRegularOutput');
assert(!classifier.retryOnFail);
const request=JSON.parse(new Function('$json','return '+classifier.parameters.jsonBody.slice(3,-2))({body:'Fictional test reply'}));
assert.equal(request.model,'openai/gpt-oss-20b');
assert.equal(request.messages[1].content,'Fictional test reply');
assert.equal(request.response_format.type,'json_schema');
assert.equal(request.response_format.json_schema.strict,true);
assert(!('store' in request));
const ctx={matched:true,suppressed:false,optOut:false,classify:true,issue:'',message_id:'fixture',received_at:'2026-12-26T00:00:00Z'};
const call=(name,response)=>new Function('$input','$',raw(name))({first:()=>({json:response}),all:()=>[{json:response}]},()=>({first:()=>({json:ctx})}))[0].json;
for(const e of [{error:{statusCode:429,message:'Rate limit'}},{error:{statusCode:401,message:'Unauthorized'}},{error:'timeout'},{choices:[{finish_reason:'length',message:{content:'{}'}}]}]){
 const decision=call('Apply reply policy',call('Validate model output',e));
 assert.equal(decision.decision,'review');
 assert.equal(decision.reason,'model_error_or_refusal');
}
console.log('PASS - Groq request contract and 4 failure responses routed to review');
const reachable=(start,w)=>{
 const seen=new Set();
 function visit(n){if(seen.has(n))return;seen.add(n);assert(get(n,w),n);for(const out of w.connections[n]?.main.flat()||[])visit(out.node)}
 visit(start);return seen;
};
const manual=reachable('Test without accounts',workflow);
assert.equal(manual.size,4);
const live=reachable('Watch labelled replies',workflow);
for(const n of workflow.nodes){
 if(n.type.endsWith('.stickyNote'))continue;
 assert.notEqual(manual.has(n.name),live.has(n.name));
 if(n.type.endsWith('.code'))new Function('$input','$',n.parameters.jsCode);
}
const cases=[
 ['positive','I would like pricing.','draft_ready','interested'],
 ['remove','Please remove me from your list.','blocked','explicit_opt_out'],
 ['prior','Book a call','blocked','prior_suppression'],
 ['unknown','Hi','needs_review','unknown_lead'],
 ['dupe','Hello','needs_review','duplicate_lead'],
 ['blank','No details','needs_review','unknown_permission'],
 ['ooo','I am away until Friday','review_scheduled','out_of_office'],
 ['decline','No thanks','closed','declined'],
 ['low','Maybe','needs_review','confidence'],
 ['refusal','Question','needs_review','model_error_or_refusal'],
 ['invalid','Hello','needs_review','invalid_model_output'],
 ['timeout','How much?','needs_review','model_error_or_refusal'],
 ['modelstop','Leave me alone','blocked','classifier_opt_out'],
 ['mismatch','Tell me more','needs_review','ambiguous_or_conflicting'],
 ['draftfail','Please share pricing','check_gmail','interested'],
 ['seen','Replay',null,null],
 ['empty','','needs_review','empty_or_long_message'],
 ['quote','I am interested\nOn Tue, Alex wrote:\n> Unsubscribe','draft_ready','interested'],
 ['unknownstop','STOP','blocked','explicit_opt_out'],
 ['ambiguous','Perhaps','needs_review','human_check'],
 ['missing','Unsubscribe','needs_review','invalid_sender'],
 ['badreply','Send details','needs_review','different_reply_to'],
 ['priorlead','Please draft','blocked','prior_suppression'],
 ['high','Yes','needs_review','invalid_model_output'],
 ['vanished','Send details','needs_review','lead_update_unconfirmed'],
 ['subjectstop','I am away','blocked','explicit_opt_out'],
 ['tooLong','a'.repeat(4001),'needs_review','empty_or_long_message']
];
const mail=cases.map(([id,text])=>({id,text,threadId:'thread'+id,subject:id==='subjectstop'?'Please stop emailing':'Re: Test',from:{value:id==='missing'?[]:[{address:id+'@example.org'}]},...(id==='badreply'?{replyTo:{value:[{address:'other@example.org'}]}}:{})}));
function mock(){
 const w=structuredClone(workflow);
 w.name='Offline integration checks';
 w.nodes=w.nodes.filter(n=>live.has(n.name));
 for(const k of Object.keys(w.connections))if(!live.has(k))delete w.connections[k];
 function replace(name,type,typeVersion,parameters){
  const n=get(name,w);assert(n,name);Object.assign(n,{type:'n8n-nodes-base.'+type,typeVersion,parameters});
  delete n.onError;delete n.retryOnFail;delete n.alwaysOutputData;
 }
 function stub(name,jsCode){replace(name,'code',2,{jsCode})}
 function fields(name,obj){
  replace(name,'set',3.4,{assignments:{assignments:Object.entries(obj).map(([key,value],i)=>({id:'field-'+i,name:key,type:'string',value}))},options:{}});
 }
 const trigger='Watch labelled replies';
 replace(trigger,'manualTrigger',1,{});
 w.nodes.push({name:'Fake inbox',id:'test-inbox',position:[0,0],type:'n8n-nodes-base.code',typeVersion:2,parameters:{jsCode:'return '+JSON.stringify(mail)+'.map(json=>({json}));'}});
 w.connections['Fake inbox']=w.connections[trigger];w.connections[trigger]={main:[[{node:'Fake inbox',type:'main',index:0}]]};
 for(const n of w.nodes.filter(n=>n.type.endsWith('.googleSheets'))){
  const p=n.parameters;
  if(p.operation!=='read'){const v={...p.columns.value}; if(p.operation==='update')v.last_message_id="={{ $json.last_message_id === 'vanished' ? '' : $json.last_message_id }}"; fields(n.name,v);continue;}
  const key=p.filtersUI.values[0].lookupValue.slice(3,-2);
  const logic={
   Events:"return [{json:key==='seen'?{message_id:key}:{}}]",
   Suppression:"return [{json:key==='prior@example.org'?{email:key}:{}}]",
   Leads:"const id=key.split('@')[0]; if(['unknown','unknownstop','__invalid__'].includes(id))return [{json:{}}];return Array.from({length:id==='dupe'?2:1},()=>({json:{email:key,suppressed:id==='blank'?'':id==='priorlead'?'TRUE':'FALSE'}}))"
  };
  stub(n.name,"const $json=$input.first().json; const key="+key+"; "+logic[p.sheetName.value]);
 }
 const req=get('Classify reply with Groq',w).parameters.jsonBody.slice(3,-2);
 stub('Classify reply with Groq',`const $json=$input.first().json;
 const request=JSON.parse(${req});
 if(request.messages[1].content!==$json.body || !request.response_format.json_schema.strict)throw Error('Bad request');
 const id=$json.message_id;
 if(id==='timeout')return [{json:{error:'timeout'}}];
 const [intent,recommended_action]=({ooo:['ooo','reschedule_ooo_14d'],decline:['negative','mark_not_interested'],modelstop:['unsubscribe','draft_reply'],mismatch:['positive','mark_not_interested']})[id]||['positive','draft_reply'];
 const v={intent,recommended_action,confidence:id==='low'?0.4:id==='high'?1.1:0.95,needs_human_review:id==='ambiguous'};
 return [{json:{choices:[{finish_reason:'stop',message:{content:id==='invalid'?'bad':JSON.stringify(v),refusal:id==='refusal'?'refused':null}}]}}];`);
 const p=get('Create unsent Gmail draft',w).parameters;
 fields('Create unsent Gmail draft',{to:p.options.sendTo,thread:p.options.threadId,subject:p.subject,id:"={{ $json.message_id === 'draftfail' ? '' : 'draft-' + $json.message_id }}"});
 assert(w.nodes.every(n=>['code','set','manualTrigger','if','switch','noOp','splitInBatches'].includes(n.type.split('.').pop())));
 return w;
}
function inspect(result){
 const data=result.data.resultData;
 if(data.error)throw Error(JSON.stringify(data.error).slice(0,800));
 const rows=n=>(data.runData[n]||[]).flatMap(step=>step.data.main[0].map(r=>r.json));
 const events=rows('Record outcome and reason');
 assert.equal(events.length,cases.length-1);
 for(const [id,,state,reason] of cases){
  const e=events.find(r=>r.message_id===id);
  if(!state){assert(!e);continue;}
  assert(e,id);
  assert.equal(e.state,state,id);
  assert.equal(e.reason,reason,id);
  assert.equal(e.email,id==='missing'?'':id.toLowerCase()+'@example.org',id);
  assert.equal(e.draft_id,state==='draft_ready'?'draft-'+id:'',id);
  assert(!('body' in e));
  if(state==='review_scheduled')assert.equal(Date.parse(e.next_review_at)-Date.parse(e.received_at),14*86400000);
  else assert.equal(e.next_review_at,'');
 }
 assert.deepEqual(rows('Save suppression first').map(r=>r.message_id),['remove','prior','modelstop','unknownstop','priorlead','subjectstop']);
 const leads=rows('Pause follow-ups and set status');
 assert.equal(leads.length,events.length-4);
 assert(leads.every(r=>r.follow_up_paused==='TRUE'&&!('suppressed' in r)));
 assert.deepEqual(rows('Reserve draft by message ID').map(r=>r.message_id),['positive','draftfail','quote']);
 assert.deepEqual(rows('Create unsent Gmail draft').map(r=>[r.to,r.thread,r.subject]),['positive','draftfail','quote'].map(id=>[id+'@example.org','thread'+id,'Re: Test']));
 assert.equal(rows('Skip replay').length,1);
 assert.equal(rows('Classify reply with Groq').length,14);
 console.log('PASS - '+cases.length+' simulated Gmail messages including a replay, failures, holds and opt-outs');
}
const arg=process.argv[2];
if(arg==='--mock')fs.writeFileSync(process.argv[3],JSON.stringify(mock()));
else if(arg==='--verify'){
 const log=fs.readFileSync(process.argv[3],'utf8').replace(/^\uFEFF/,'');
 const start=log.search(/^\{\r?\n\s*"data"/m);
 assert(start>=0,'Could not find CLI result');
 inspect(JSON.parse(log.slice(start,log.lastIndexOf('}')+1)));
}else{
 const run=(name,input)=>new Function('$input','$',raw(name))({all:()=>input,first:()=>input[0]});
 const tests=run('Load 12 fictional replies',[]);
 const checked=run('Assert all 12 outcomes',run('Test the same policy',tests));
 assert.equal(checked.length,12);
 tests[0].json.expected='incorrect';
 assert.throws(()=>run('Assert all 12 outcomes',run('Test the same policy',tests)),/Explicit removal/);
 mock();
 console.log('PASS - isolated triggers, graph, identical policies, 12 decisions and deliberate failure');
}
