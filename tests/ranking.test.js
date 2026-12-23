const {test}=require("node:test");
const assert=require("node:assert/strict");
const fs=require("node:fs");
const html=fs.readFileSync("QD_Research_Platform.html","utf8");
const source=html.slice(html.indexOf("function heuristicScore("),html.indexOf("function p1Score("));
const score=new Function(source+"\nreturn heuristicScore;")();
test("weighted average, zero and tie",()=>{
  assert.equal(score({a:10,b:0},{a:1,b:1}),50);
  assert.equal(score({a:9,b:4},{a:0,b:0}),null);
  assert.equal(score({a:10,b:3},{a:0,b:4}),30);
  assert.equal(score({a:2,b:8},{a:1,b:1}),score({a:5,b:5},{a:2,b:2}));
  assert.throws(()=>score({a:11},{a:1}));
});
