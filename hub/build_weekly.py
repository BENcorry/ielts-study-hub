#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 hub/papers.json 渲染为单文件 weekly.html（零外部依赖，可离线双击）。
每周任务只需向 papers.json 追加一个 paper 对象后重跑本脚本。
"""
import json, os, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(HERE, "papers.json")
OUT_PATH = os.path.join(HERE, "weekly.html")

with open(DATA_PATH, encoding="utf-8") as f:
    PAPERS = json.load(f)

DATA_JSON = json.dumps(PAPERS, ensure_ascii=False).replace("</", "<\\/")

TPL = r'''<!DOCTYPE html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>每周试题 · 雅思备考工作台</title>
<style>
:root{--bg:#f5f7fc;--panel:#fff;--ink:#18202f;--muted:#6c778d;--line:#e2e7f1;--accent:#2f6feb;--accent-soft:#e9f0ff;--chip:#f0f3f9;--ok:#128a5c;--ok-soft:#e7f6ee;--warn:#b96a06;--warn-soft:#fff4e3;--bad:#c0392b;--bad-soft:#fdecec;--shadow:0 1px 2px rgba(20,35,70,.05),0 8px 24px rgba(20,35,70,.06)}
html[data-theme=dark]{--bg:#0f141d;--panel:#171e2a;--ink:#e7edf8;--muted:#98a5bb;--line:#2a3446;--accent:#7aa5ff;--accent-soft:#1e2b45;--chip:#202a3b;--ok:#4ade80;--ok-soft:#16352a;--warn:#fbbf24;--warn-soft:#3a2e18;--bad:#ff8a80;--bad-soft:#3a2222;--shadow:0 1px 2px rgba(0,0,0,.2),0 8px 24px rgba(0,0,0,.25)}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.68 -apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--accent);text-decoration:none}button,input,select{font:inherit;color:inherit}code{background:var(--chip);padding:1px 5px;border-radius:5px;font-size:12px}
.wrap{max-width:1240px;margin:0 auto;padding:0 18px}
header{position:sticky;top:0;z-index:20;background:var(--panel);border-bottom:1px solid var(--line)}
.hd{display:flex;align-items:center;gap:12px;padding:11px 0;flex-wrap:wrap}
.brand{font-weight:700;font-size:17px;white-space:nowrap}.brand small{display:block;font-weight:400;font-size:11px;color:var(--muted);letter-spacing:.5px}
.hd .spacer{flex:1}
.iconbtn{border:1px solid var(--line);background:var(--panel);border-radius:9px;padding:7px 10px;cursor:pointer;font-size:12.5px;white-space:nowrap}
.iconbtn:hover{border-color:var(--accent)}.iconbtn.on{background:var(--accent-soft);border-color:var(--accent);color:var(--accent)}
.navlink{border:1px solid var(--accent);background:var(--accent-soft);color:var(--accent);border-radius:9px;padding:7px 10px;font-size:12.5px;white-space:nowrap;font-weight:600}
body.embed .navlink{display:none}
.sectabs{display:flex;gap:6px;flex-wrap:wrap;padding:0 0 10px}
.sectab{border:1px solid var(--line);background:var(--chip);border-radius:9px;padding:7px 13px;cursor:pointer;font-size:13px;font-weight:600}
.sectab.on{background:var(--accent);border-color:var(--accent);color:#fff}
.sub{display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding:12px 0;border-bottom:1px solid var(--line);font-size:12.5px;color:var(--muted)}
.sub select{border:1px solid var(--line);background:var(--panel);border-radius:8px;padding:6px 9px}
.pill{background:var(--accent-soft);color:var(--accent);border-radius:20px;padding:3px 10px;font-size:11.5px;font-weight:600}
.bar{height:7px;background:var(--chip);border-radius:7px;overflow:hidden;width:120px}.bar i{display:block;height:100%;background:var(--ok);width:0;transition:width .25s}
.toolrow{display:flex;gap:8px;align-items:center;flex-wrap:wrap;padding:14px 0 0}
.search{flex:1;min-width:190px;border:1px solid var(--line);background:var(--panel);border-radius:9px;padding:8px 12px;outline:none}
.search:focus{border-color:var(--accent)}
.timer{display:none;align-items:center;gap:9px;background:var(--accent-soft);border-radius:10px;padding:8px 12px;font-size:13px;flex-wrap:wrap}
.timer.show{display:flex}.timer .clock{font-size:21px;font-weight:700;font-variant-numeric:tabular-nums}
.grid{display:grid;grid-template-columns:230px 1fr;gap:22px;padding:18px 0 70px}
aside{position:sticky;top:150px;align-self:start;max-height:calc(100vh - 170px);overflow:auto}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow)}
.sidetitle{font-size:11px;color:var(--muted);letter-spacing:1px;padding:14px 14px 6px;text-transform:uppercase}
.nav{display:flex;width:100%;border:0;background:transparent;text-align:left;padding:7px 12px;cursor:pointer;gap:9px;align-items:center;border-radius:9px;font-size:12.5px}
.nav:hover{background:var(--chip)}.nav.on{background:var(--accent-soft);color:var(--accent);font-weight:600}
.nav .n{width:24px;height:22px;border-radius:6px;display:grid;place-items:center;background:var(--chip);font-size:11px;font-weight:700;flex:none}
.nav .tick{margin-left:auto;font-size:11px;color:var(--ok);font-weight:700}
.card{padding:18px 22px;margin-bottom:16px}
.card h2{font-size:17px;margin:0 0 4px}.card h3{font-size:14.5px;margin:18px 0 6px;color:var(--accent)}
.meta{font-size:12px;color:var(--muted);margin-bottom:10px}
.srcnote{font-size:12px;color:var(--muted);background:var(--chip);border-radius:8px;padding:9px 12px;margin:0 0 14px}
.script{background:var(--chip);border-radius:10px;padding:13px 15px;font-size:14px;line-height:1.8;margin:10px 0 16px}
.passage{font-size:15px;line-height:1.9;margin:10px 0 18px}
.chart{width:100%;border-collapse:collapse;margin:12px 0;font-size:13px}.chart th,.chart td{border:1px solid var(--line);padding:7px 9px;text-align:center}.chart th{background:var(--chip)}
.q{border-top:1px solid var(--line);padding:12px 0}.q:first-of-type{border-top:0}
.q .stem{font-size:14px;margin-bottom:7px}.q .num{display:inline-grid;place-items:center;min-width:24px;height:24px;border-radius:7px;background:var(--accent-soft);color:var(--accent);font-size:12px;font-weight:700;margin-right:8px}
.opts{margin:6px 0 8px;padding-left:8px;font-size:13.5px;color:var(--muted)}.opts div{padding:2px 0}
.ans{display:none;margin-top:8px;border-left:3px solid var(--ok);background:var(--ok-soft);border-radius:0 9px 9px 0;padding:10px 13px;font-size:13.5px}
.ans.show{display:block}.ans .k{font-weight:700;color:var(--ok)}.ans .ex{display:block;margin-top:5px;color:var(--ink)}
.ans .mistake{display:block;margin-top:6px;color:var(--bad);font-size:12.5px}
.acts{display:flex;gap:7px;flex-wrap:wrap;margin-top:7px}
.mini{border:1px solid var(--line);background:var(--panel);border-radius:8px;padding:5px 9px;cursor:pointer;font-size:12px}
.mini:hover{border-color:var(--accent)}.mini.done{border-color:var(--ok);color:var(--ok);background:var(--ok-soft)}
.model{background:var(--chip);border-radius:10px;padding:13px 15px;font-size:14px;line-height:1.85;margin:10px 0}
.steps{counter-reset:s;margin:8px 0 0;padding:0;list-style:none}.steps li{position:relative;padding:6px 0 6px 30px;font-size:13.5px}.steps li:before{counter-increment:s;content:counter(s);position:absolute;left:0;top:6px;width:20px;height:20px;border-radius:6px;background:var(--accent-soft);color:var(--accent);font-size:11px;font-weight:700;display:grid;place-items:center}
.hide{display:none!important}.empty{padding:40px;text-align:center;color:var(--muted)}
.toast{position:fixed;bottom:22px;left:50%;transform:translateX(-50%);background:var(--ink);color:var(--panel);padding:9px 16px;border-radius:9px;font-size:13px;z-index:99;opacity:0;pointer-events:none;transition:opacity .25s;max-width:88vw;text-align:center}
.toast.show{opacity:1}
@media(max-width:860px){.grid{grid-template-columns:1fr}aside{position:static;max-height:210px}.card{padding:15px 16px}.brand small{display:none}.hd{gap:7px;padding:9px 0}}

/* === 手机端布局优化（移动端优先补丁，置于所有规则之后） === */
@media(max-width:760px){
  html,body{overflow-x:hidden}
  header{position:sticky;top:0}
  .hd{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch;gap:6px;padding:7px 0}
  .hd::-webkit-scrollbar{display:none}
  .brand{flex:none;font-size:14px;max-width:42vw;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .brand small{display:none}
  .hd .progline,.progline{display:none}
  .iconbtn,.navlink,.sectab,.mini{flex:none;padding:6px 8px;font-size:11.5px}
  .navlink{font-size:11.5px}
  .spacer{display:none}
  .toolbar{flex-wrap:wrap;gap:6px;padding-top:8px}
  .search{flex:1 1 100%;min-width:0;width:100%;order:-1}
  .timer{flex:1 1 100%;order:0;justify-content:flex-start;gap:7px;padding:7px 10px}
  .timer .clock{font-size:18px}
  select.sel,.tabbar select{flex:none;max-width:46vw}
  .grid{grid-template-columns:1fr!important;gap:12px;padding:12px 0 48px}
  aside{position:static!important;max-height:96px!important;overflow-x:auto!important;overflow-y:hidden!important;display:flex!important;gap:7px!important;align-items:flex-start;scrollbar-width:none;-webkit-overflow-scrolling:touch}
  aside::-webkit-scrollbar{display:none}
  aside .panel{flex:none!important;width:auto!important;min-width:132px;max-width:70vw;padding:6px 8px}
  aside .sidetitle{padding:3px 6px 5px}
  aside .nav{padding:5px 7px;font-size:11.5px;white-space:nowrap}
  aside .nav .n{width:20px;height:19px;font-size:10px}
  .card,.hero,.sec{padding:13px 15px!important;border-radius:11px}
  .card h2{font-size:15.5px}
  .card h3{font-size:13.5px}
  .passage,.script,.model{font-size:13.5px;line-height:1.78;overflow-wrap:anywhere;word-break:break-word;white-space:pre-wrap}
  .stem,.q .stem{font-size:13.2px;overflow-wrap:anywhere}
  .opts{font-size:12.5px}
  .ans{font-size:12.8px;padding:9px 11px}
  .acts{gap:5px}
  .chart,table{border-collapse:collapse;width:100%;display:block;overflow-x:auto;-webkit-overflow-scrolling:touch}
  .chart th,.chart td,table th,table td{white-space:nowrap;padding:6px 8px;font-size:12px}
  .wordgrid,.pairgrid,.bankgrid,.chiprow{grid-template-columns:1fr!important}
  .sectabs{gap:5px}
  .sub{gap:6px;padding:9px 0}
  .sub .pill{font-size:11px}
  .toast{bottom:14px;font-size:12px}
  /* 防止表格/长内容撑开网格，避免手机端显示不全 */
  .grid>*,main,aside,.panel,.card,.sec,.hero{min-width:0!important;max-width:100%!important}
  table,.chart{max-width:100%!important}
  .passage,.script,.model,.stem,.q .stem{overflow-wrap:anywhere!important;word-break:break-word!important}
}

</style>
</head>
<body>
<header><div class="wrap">
 <div class="hd">
  <div class="brand">每周试题<small>WEEKLY PAPERS · 题型对齐官方格式 · 含答案解析</small></div>
  <div class="spacer"></div>
  <button class="iconbtn" id="ansAllBtn">显示全部答案</button>
  <button class="iconbtn" id="readBtn">朗读本段</button>
  <button class="iconbtn" id="stopBtn">停止朗读</button>
  <a class="navlink" target="_top" href="index.html#weekly">返回总览 ↑</a>
  <button class="iconbtn" id="themeBtn">深色</button>
 </div>
</div></header>
<div class="wrap">
 <div class="sectabs" id="sectabs"></div>
 <div class="sub" id="sub"></div>
 <div class="toolrow">
  <input class="search" id="q" placeholder="搜索题目 / 答案 / 解析（输入即筛选）">
  <div class="timer" id="timer"><span class="clock" id="clock">00:00</span><span class="lbl" id="lbl">计时</span><button class="mini" id="tStart">开始</button><button class="mini" id="tReset">重置</button></div>
 </div>
 <div class="grid"><aside><div class="panel" id="side"></div></aside><main id="main"></main></div>
</div>
<div class="toast" id="toast"></div>
<script>
const DATA=__DATA__;
const $=s=>document.querySelector(s);
const SEC=[{k:"listening",n:"听力 Listening",min:30},{k:"reading",n:"阅读 Reading",min:60},{k:"writing",n:"写作 Writing",min:60},{k:"speaking",n:"口语 Speaking",min:11}];
let paperIdx=0,sec="listening",query="",revealed={},done={};
const SK="ielts-weekly-progress";
try{var sv=JSON.parse(localStorage.getItem(SK)||"{}");if(sv.paperIdx!==undefined)paperIdx=sv.paperIdx;if(sv.revealed)revealed=sv.revealed;if(sv.done)done=sv.done;}catch(e){}
function save(){try{localStorage.setItem(SK,JSON.stringify({paperIdx:paperIdx,revealed:revealed,done:done}));}catch(e){}}
function toast(m){var t=$("#toast");t.textContent=m;t.classList.add("show");clearTimeout(t._t);t._t=setTimeout(function(){t.classList.remove("show");},1800);}
function esc(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function pick(secData){return (DATA[paperIdx]&&DATA[paperIdx][secData])||null;}
function qkey(s,n){return DATA[paperIdx].id+"-"+s+"-"+n;}
function speak(t){try{speechSynthesis.cancel();var u=new SpeechSynthesisUtterance(t);if(window.IELTS_pickVoice)window.IELTS_pickVoice(u);u.rate=.95;speechSynthesis.speak(u);}catch(e){toast("浏览器不支持朗读");}}

function buildSectabs(){
 $("#sectabs").innerHTML=SEC.map(function(s){return '<button class="sectab'+(s.k===sec?' on':'')+'" data-k="'+s.k+'">'+s.n+'</button>';}).join("");
 $("#sectabs").querySelectorAll(".sectab").forEach(function(b){b.onclick=function(){sec=b.dataset.k;render();resetTimer();};});
}
function buildSub(){
 var p=DATA[paperIdx];if(!p)return;
 $("#sub").innerHTML='<span class="pill">'+esc(p.title||p.id)+'</span><span>'+esc(p.range||"")+'</span><span>本周焦点：'+esc(p.focus||"")+'</span><span class="spacer" style="flex:1"></span><span>卷次</span><select id="paperSel">'+DATA.map(function(x,i){return '<option value="'+i+'"'+(i===paperIdx?' selected':'')+'>'+esc(x.title||x.id)+'</option>';}).join("")+'</select><span class="bar"><i id="pbar"></i></span><span id="pnum"></span>';
 $("#paperSel").onchange=function(e){paperIdx=+e.target.value;save();render();};
}
function buildSide(){
 var d=pick(sec);if(!d)return $("#side").innerHTML="";
 var items=[];
 if(d.parts)items=d.parts.map(function(p,i){return {i:i,label:(p.no||("第"+(i+1)+"部分"))+" · "+(p.type||""),count:(p.questions||[]).length};});
 else if(d.passages)items=d.passages.map(function(p,i){return {i:i,label:p.title||("Passage "+(i+1)),count:(p.questions||[]).length};});
 else if(d.tasks)items=d.tasks.map(function(t,i){return {i:i,label:t.task+" · "+(t.type||""),count:1};});
 else if(d.sections)items=d.sections.map(function(s,i){return {i:i,label:s.part+" · "+(s.topic||""),count:1};});
 $("#side").innerHTML='<div class="sidetitle">'+SEC.find(function(s){return s.k===sec}).n+'</div>'+items.map(function(x){return '<button class="nav" data-i="'+x.i+'"><span class="n">'+(x.i+1)+'</span><span>'+esc(x.label)+'</span><span class="tick">'+x.count+'</span></button>';}).join("");
 $("#side").querySelectorAll(".nav").forEach(function(b){b.onclick=function(){var el=document.getElementById("blk-"+b.dataset.i);if(el)el.scrollIntoView({behavior:"smooth",block:"start"});};});
}
function qhtml(s,n,q){
 var k=qkey(s,n),on=!!revealed[k],isd=!!done[k];
 var opts=q.options&&q.options.length?'<div class="opts">'+q.options.map(function(o){return '<div>'+esc(o)+'</div>';}).join("")+'</div>':"";
 return '<div class="q" data-q="'+n+'"><div class="stem"><span class="num">'+n+'</span>'+esc(q.q)+(q.type?' <code>'+esc(q.type)+'</code>':'')+'</div>'+opts+
  '<div class="acts"><button class="mini" data-act="ans" data-k="'+k+'">'+(on?'隐藏答案与详解':'显示答案与详解')+'</button><button class="mini'+(isd?' done':'')+'" data-act="done" data-k="'+k+'">'+(isd?'✓ 已做':'标记已做')+'</button>'+(q.audio?'<button class="mini" data-act="read" data-t="'+esc(q.audio)+'">▶ 朗读题干</button>':'')+'</div>'+
  '<div class="ans'+(on?' show':'')+'" data-ans="'+k+'"><span class="k">答案：'+esc(q.a)+'</span><span class="ex"><strong>详解：</strong>'+esc(q.ex||"")+'</span>'+(q.mistake?'<span class="mistake"><strong>易错点：</strong>'+esc(q.mistake)+'</span>':'')+'</div></div>';
}
function match(txt){return !query||String(txt).toLowerCase().indexOf(query)>=0;}
function blockHtml(s,blk,i,keys){
 if(blk.questions){var qs=blk.questions.filter(function(q){return match(q.q+" "+q.a+" "+(q.ex||"")+" "+(q.type||""));});if(!qs.length)return "";return '<div class="card panel" id="blk-'+i+'"><h2>'+esc(blk.no||blk.title||("Passage "+(i+1)))+'</h2><div class="meta">'+esc(blk.type||"")+(blk.scene?(" · 场景："+esc(blk.scene)):"")+'</div>'+(blk.script?'<div><strong>听力原文（可朗读）：</strong><div class="script">'+esc(blk.script)+'</div><button class="mini" data-act="read" data-t="'+esc(blk.script)+'">▶ 朗读原文</button></div>':'')+(blk.text?'<div class="passage">'+esc(blk.text)+'</div>':'')+(blk.table?'<table class="chart">'+blk.table.map(function(r,ri){return '<tr>'+r.map(function(c){return (ri===0?'<th>':'<td>')+esc(c)+(ri===0?'</th>':'</td>');}).join("")+'</tr>';}).join("")+'</table>':'')+'<h3>题目（'+qs.length+'）</h3>'+qs.map(function(q){return qhtml(s,q.n,q);}).join("")+'</div>';}
 if(blk.model){if(!match(blk.q+" "+blk.model+" "+(blk.why||"")))return "";return '<div class="card panel" id="blk-'+i+'"><h2>'+esc(blk.task||("任务 "+(i+1)))+'</h2><div class="meta">'+esc(blk.type||"")+'</div><div class="stem" style="font-size:14px">'+esc(blk.q)+'</div>'+(blk.data?'<div class="script">'+esc(blk.data)+'</div>':'')+'<button class="mini" data-act="ans" data-k="'+i+'">'+(revealed[i]?'隐藏范文与详解':'显示范文与详解')+'</button><div class="ans'+(revealed[i]?' show':'')+'" data-ans="'+i+'"><span class="k">参考答案（原创范文，非官方答案）</span><div class="model">'+esc(blk.model)+'</div>'+(blk.why?'<div><strong>逐项详解：</strong><ol class="steps">'+blk.why.map(function(w){return '<li>'+esc(w)+'</li>';}).join("")+'</ol></div>':'')+(blk.checklist?'<div><strong>自检清单：</strong><ul>'+blk.checklist.map(function(c){return '<li>'+esc(c)+'</li>';}).join("")+'</ul></div>':'')+'</div></div>';}
 return "";
}
function render(){
 buildSectabs();buildSub();buildSide();
 var d=pick(sec);var main=$("#main");
 if(!d){main.innerHTML='<div class="panel empty">暂无内容</div>';updateBar();return;}
 var blks=d.parts||d.passages||d.tasks||d.sections||[];
 var html=blks.map(function(b,i){return blockHtml(sec,b,i);}).join("");
 main.innerHTML=html||'<div class="panel empty">没有匹配「'+esc(query)+'」的题目</div>';
 main.querySelectorAll("[data-act]").forEach(function(b){b.onclick=function(){
  var a=b.dataset.act,k=b.dataset.k;
  if(a==="read"){speak(b.dataset.t);return;}
  if(a==="done"){done[k]=!done[k];save();render();return;}
  if(a==="ans"){revealed[k]=!revealed[k];save();var box=b.closest(".card").querySelector('[data-ans="'+k+'"]');if(box)box.classList.toggle("show",revealed[k]);b.textContent=revealed[k]?'隐藏答案与详解':(k.indexOf("W")>=0?'显示范文与详解':'显示答案与详解');return;}
 };});
 updateBar();
}
function updateBar(){var p=DATA[paperIdx];if(!p)return;var tot=0,dn=0;["listening","reading"].forEach(function(s){(p[s]&&(p[s].parts||p[s].passages)||[]).forEach(function(b){(b.questions||[]).forEach(function(q){tot++;if(done[qkey(s,q.n)])dn++;});});});var bar=$("#pbar"),num=$("#pnum");if(bar)bar.style.width=(tot?dn/tot*100:0)+"%";if(num)num.textContent=dn+" / "+tot+" 题已做";}
function allAns(){var p=DATA[paperIdx];if(!p)return;var any=false;["listening","reading"].forEach(function(s){(p[s]&&(p[s].parts||p[s].passages)||[]).forEach(function(b){(b.questions||[]).forEach(function(q){if(!revealed[qkey(s,q.n)])any=true;revealed[qkey(s,q.n)]=true;});});});(p.writing&&p.writing.tasks||[]).forEach(function(t,i){if(!revealed[i])any=true;revealed[i]=true;});save();render();toast(any?"已显示全部答案与详解":"答案已全部显示，再次点击可收起");}

/* 计时器 */
var tSec=0,tRun=false,tId=null;
function fmt(s){return String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0");}
function tick(){if(!tRun)return;tSec++;$("#clock").textContent=fmt(tSec);}
function resetTimer(){tRun=false;clearInterval(tId);tSec=0;$("#clock").textContent="00:00";$("#tStart").textContent="开始";var m=SEC.find(function(s){return s.k===sec});$("#lbl").textContent=(m?m.min:0)+" 分钟建议时长";}
$("#tStart").onclick=function(){tRun=!tRun;if(tRun){tId=setInterval(tick,1000);$("#tStart").textContent="暂停";}else{clearInterval(tId);$("#tStart").textContent="继续";}};
$("#tReset").onclick=resetTimer;
$("#q").addEventListener("input",function(e){query=e.target.value.trim().toLowerCase();render();});
$("#ansAllBtn").onclick=allAns;
$("#readBtn").onclick=function(){var d=pick(sec);if(!d)return;var b=(d.parts||d.passages||d.sections||[])[0]||(d.tasks||[])[0];speak((b&&(b.script||b.text||b.q))||"暂无可朗读内容");};
$("#stopBtn").onclick=function(){try{speechSynthesis.cancel();}catch(e){}};

/* 与总览页协同：主题 / 口音 / 搜索焦点 / 停止朗读 */
var embed=new URLSearchParams(location.search).get("embed")==="1";if(embed)document.body.classList.add("embed");
var V=new URLSearchParams(location.search).get("voice");if(!/^en-(GB|US|AU)$/.test(V)){try{V=localStorage.getItem("ielts-hub-voice")||"en-GB";}catch(e){V="en-GB";}}if(!/^en-(GB|US|AU)$/.test(V))V="en-GB";
window.IELTS_VOICE=V;window.IELTS_VOICES=[];
function loadV(){try{window.IELTS_VOICES=(speechSynthesis&&speechSynthesis.getVoices())||[];}catch(e){window.IELTS_VOICES=[];}}
loadV();if(window.speechSynthesis&&"addEventListener" in speechSynthesis)speechSynthesis.addEventListener("voiceschanged",loadV);
window.IELTS_pickVoice=function(u){var v=window.IELTS_VOICE||"en-GB";u.lang=v;var all=window.IELTS_VOICES||[],low=v.toLowerCase(),hit=null,i;for(i=0;i<all.length;i++){if(all[i].lang&&all[i].lang.replace("_","-").toLowerCase().indexOf(low)===0){hit=all[i];break;}}if(!hit)for(i=0;i<all.length;i++){if(all[i].lang&&all[i].lang.toLowerCase().indexOf("en")===0){hit=all[i];break;}}if(hit)u.voice=hit;};
function setTheme(v,fromHub){if(v!=="dark"&&v!=="light")return;document.documentElement.setAttribute("data-theme",v);$("#themeBtn").textContent=v==="dark"?"浅色":"深色";if(!fromHub&&embed&&window.parent!==window)try{window.parent.postMessage({type:"ielts-theme-request",theme:v},"*");}catch(e){}}
$("#themeBtn").onclick=function(){var now=document.documentElement.getAttribute("data-theme");setTheme(now==="dark"?"light":"dark");};
window.addEventListener("message",function(e){var d=e.data;if(!d||typeof d!=="object")return;if(d.type==="ielts-theme")setTheme(d.theme,true);else if(d.type==="ielts-voice")window.IELTS_VOICE=d.voice;else if(d.type==="ielts-stop-speech"){try{speechSynthesis.cancel();}catch(err){}}else if(d.type==="ielts-focus-search"){ $("#q").focus(); }});
document.addEventListener("keydown",function(e){var t=(e.target&&e.target.tagName||"").toLowerCase();if(e.key==="Escape"){if(t==="input"){e.target.value="";query="";render();e.target.blur();}else{try{speechSynthesis.cancel();}catch(err){}}return;}if(["input","textarea","select"].indexOf(t)>=0)return;if(e.key==="/"){e.preventDefault();$("#q").focus();}});
buildSectabs();render();resetTimer();
</script>
</body>
</html>
'''

with open(OUT_PATH, "w", encoding="utf-8") as f:
    f.write(TPL.replace("__DATA__", DATA_JSON))
print("wrote", OUT_PATH, os.path.getsize(OUT_PATH), "bytes;", len(PAPERS), "paper(s)")
