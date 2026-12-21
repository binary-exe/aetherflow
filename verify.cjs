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
