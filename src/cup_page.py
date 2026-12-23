"""Perpline Trading Cup on Binance Futures — January 2027.
세준 2026-12-23 14:47: 바이낸스 1월 대회, 내 레퍼럴 가입 후 참여, 텔레그램 문의, 테더+상품 섞어서.
세준 2026-12-23 14:52: 1등 10k로, 1등은 200M 채워야 함, 2~10등도 수수료 계산해서 최소 거래량 차등, 디자인·모션 고도화.
최소 거래량 기준: 상품 가치 ≈ 1M당 50 USDT 이하 (바이낸스 평균 수수료 약 0.04% → 1M당 수수료 약 400 USDT, 그중 12.5%).
Page: /cup/. Edit CUP and rebuild with build.py.
"""
import json
from season_event import icon

CUP = {
    "id": "cup-2027-01",
    "path": "cup/",
    "name": "Perpline Trading Cup",
    "start": "2027-01-01T00:00:00Z",
    "end": "2027-01-31T23:59:59Z",
    "period": "1 January 2027, 00:00 UTC to 31 January 2027, 23:59 UTC",
    "reg_period": "now until 20 January 2027, 23:59 UTC",
    "payout": "by 14 February 2027",
    "ref": "https://www.binance.com/register?ref=15579951",
    "team_min": 2, "team_max": 5, "member_min_m": 1,
    # place, usdt, gift, icon, gift value (USDT), minimum team volume (M)
    "places": [
        ("1st", 10000, None, "trophy", 0, 200),
        ("2nd", 3000, "MacBook Air", "laptop", 1100, 80),
        ("3rd", 1500, "iPad Air", "tablet", 600, 40),
        ("4th", 0, "iPhone Pro", "phone", 1100, 22),
        ("5th", 0, "iPhone Pro", "phone", 1100, 22),
        ("6th", 0, "AirPods Pro", "buds", 250, 5),
        ("7th", 0, "AirPods Pro", "buds", 250, 5),
        ("8th", 0, "AirPods Pro", "buds", 250, 5),
        ("9th", 0, "AirPods Pro", "buds", 250, 5),
        ("10th", 0, "AirPods Pro", "buds", 250, 5),
    ],
    "mvp": dict(usdt=200, gift="Apple Watch SE", icon="watch", value=250, min=10),
}


def pool():
    return sum(u + g for _, u, _, _, g, _ in CUP["places"]) + CUP["mvp"]["usdt"] + CUP["mvp"]["value"]


def prize_txt(u, g):
    if u and g:
        return f"{u:,} USDT + {g}"
    return f"{u:,} USDT" if u else g


CSS = r"""
.cu{--y:#F0B90B;--y2:#FFE27A;--cr:#F5F1E6;--so:#9E998C;--ln:rgba(255,255,255,.08);background:#08080A;color:var(--cr);overflow:hidden;position:relative}
.cu:before{content:"";position:fixed;inset:0;pointer-events:none;z-index:50;opacity:.05;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' height='140'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}
.cu a{color:inherit}.cu .wrap{position:relative;z-index:1}
.cu .k{display:inline-flex;align-items:center;gap:10px;font-size:11.5px;font-weight:500;letter-spacing:.26em;text-transform:uppercase;color:var(--y)}
.cu .k i{width:7px;height:7px;background:currentColor;transform:rotate(45deg)}
.cu h2{font-family:var(--display);font-weight:400;font-size:clamp(40px,5.4vw,76px);line-height:.98;margin:14px 0;color:var(--cr);letter-spacing:-.01em}
.cu h2 em{color:var(--y)}
.cu .sub{max-width:60ch;font-weight:300;color:var(--so);margin:0}
.ch{position:relative;min-height:min(100vh,940px);display:flex;align-items:center;padding-block:clamp(80px,10vw,140px)}
.ch>.wrap{width:100%;display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:40px;align-items:center}
@media (max-width:960px){.ch>.wrap{grid-template-columns:1fr}}
.blob{position:absolute;border-radius:50%;filter:blur(80px);opacity:.55;pointer-events:none;animation:drift 18s ease-in-out infinite alternate}
.blob.b1{width:52vw;height:52vw;max-width:760px;max-height:760px;right:-12vw;top:-18vw;background:radial-gradient(circle,#F0B90B 0,rgba(240,185,11,0) 65%)}
.blob.b2{width:40vw;height:40vw;max-width:560px;max-height:560px;left:-14vw;bottom:-16vw;background:radial-gradient(circle,#7A4BFF 0,rgba(122,75,255,0) 65%);opacity:.32;animation-duration:22s}
.blob.b3{width:30vw;height:30vw;max-width:420px;max-height:420px;left:40%;top:20%;background:radial-gradient(circle,#FF6A3D 0,rgba(255,106,61,0) 65%);opacity:.18;animation-duration:26s}
@keyframes drift{to{transform:translate(-6vw,5vw) scale(1.15)}}
.ch canvas{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.ch .grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.04) 1px,transparent 1px);background-size:72px 72px;mask-image:radial-gradient(ellipse 70% 60% at 50% 40%,#000 30%,transparent 75%);-webkit-mask-image:radial-gradient(ellipse 70% 60% at 50% 40%,#000 30%,transparent 75%);pointer-events:none}
.ch h1{font-family:var(--display);font-weight:400;font-size:clamp(58px,9.6vw,150px);line-height:.9;margin:24px 0 0;letter-spacing:-.02em}
.ch h1 .ln{display:block;overflow:hidden;padding-bottom:.18em;margin-bottom:-.12em}
.ch h1 .ln span{display:block;transform:translateY(105%);animation:rise 1s cubic-bezier(.16,1,.3,1) forwards}
.ch h1 .ln:nth-child(2) span{font-style:italic;background:linear-gradient(100deg,#C99410 0,#FFE58A 35%,#F0B90B 55%,#FFE58A 80%);background-size:250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:rise 1s .12s cubic-bezier(.16,1,.3,1) forwards,shine 5s 1.2s linear infinite}
@keyframes rise{to{transform:none}}
@keyframes shine{to{background-position:-250% 0}}
.fi{opacity:0;transform:translateY(20px);animation:fin .9s cubic-bezier(.16,1,.3,1) forwards}
@keyframes fin{to{opacity:1;transform:none}}
.champ{margin-top:30px;display:inline-flex;align-items:center;gap:18px;padding:14px 24px 14px 14px;border-radius:99px;background:rgba(240,185,11,.08);border:1px solid rgba(240,185,11,.35);backdrop-filter:blur(10px);animation-delay:.35s}
.champ .ic{width:44px;height:44px;padding:10px;border-radius:50%;background:var(--y);color:#08080A}
.champ b{font-family:var(--display);font-weight:400;font-size:clamp(26px,3vw,38px);color:#fff;line-height:1}
.champ small{display:block;font-size:11.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--y);margin-top:4px}
.ch .lede{margin-top:24px;max-width:54ch;font-weight:300;font-size:clamp(17px,1.5vw,20px);color:#D8D2C2;animation-delay:.5s}
.ch .crow{display:flex;flex-wrap:wrap;align-items:flex-end;gap:26px 36px;margin-top:36px;animation-delay:.65s}
.cd{display:flex;gap:8px}
.cd div{min-width:70px;padding:12px 8px 10px;border-radius:14px;border:1px solid var(--ln);background:rgba(255,255,255,.04);backdrop-filter:blur(10px);text-align:center}
.cd b{display:block;font-family:var(--display);font-weight:400;font-size:38px;line-height:1;font-variant-numeric:tabular-nums}
.cd small{font-size:10px;letter-spacing:.22em;text-transform:uppercase;color:var(--so)}
.cd-l{font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:var(--y);margin-bottom:10px}
.yb{position:relative;display:inline-flex;align-items:center;gap:10px;padding:18px 30px;border-radius:99px;background:var(--y);color:#08080A!important;text-decoration:none;font-size:12.5px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;border:0;overflow:hidden;transition:transform .3s cubic-bezier(.16,1,.3,1),box-shadow .3s;box-shadow:0 14px 50px -14px rgba(240,185,11,.9);cursor:pointer;font-family:inherit}
.yb:after{content:"";position:absolute;inset:0;background:linear-gradient(110deg,transparent 30%,rgba(255,255,255,.55) 50%,transparent 70%);transform:translateX(-120%);transition:transform .8s}
.yb:hover:after{transform:translateX(120%)}
.yb.ln{background:rgba(255,255,255,.05);color:var(--cr)!important;border:1px solid rgba(255,255,255,.18);box-shadow:none;backdrop-filter:blur(10px)}
.cstage{position:relative;aspect-ratio:1;max-width:520px;width:100%;margin-inline:auto;perspective:1000px;transition:transform .6s cubic-bezier(.16,1,.3,1)}
@media (max-width:960px){.cstage{max-width:340px;margin-top:10px}}
.cstage .ring{position:absolute;inset:6%;border-radius:50%;background:conic-gradient(from 0deg,transparent 0 20%,rgba(240,185,11,.7) 30%,transparent 45% 70%,rgba(255,226,122,.5) 82%,transparent 95%);-webkit-mask:radial-gradient(circle,transparent 62%,#000 63%,#000 64.5%,transparent 65.5%);mask:radial-gradient(circle,transparent 62%,#000 63%,#000 64.5%,transparent 65.5%);animation:spin 12s linear infinite}
.cstage .ring.r2{inset:0;animation-duration:22s;animation-direction:reverse;opacity:.5}
@keyframes spin{to{transform:rotate(360deg)}}
.cstage .glow{position:absolute;inset:20%;border-radius:50%;background:radial-gradient(circle,rgba(240,185,11,.45),transparent 70%);filter:blur(30px);animation:pulse 4s ease-in-out infinite}
@keyframes pulse{50%{transform:scale(1.12);opacity:.7}}
.cstage .trophy{position:absolute;inset:18%;width:64%;height:auto;animation:turn 8s ease-in-out infinite;filter:drop-shadow(0 40px 60px rgba(240,185,11,.4))}
@keyframes turn{0%,100%{transform:rotateY(-18deg) translateY(0)}50%{transform:rotateY(18deg) translateY(-14px)}}
.orbit{position:absolute;inset:0;animation:spin 16s linear infinite}
.orbit i{position:absolute;width:34px;height:34px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFF3C2,#F0B90B 45%,#8D6600);box-shadow:0 0 24px rgba(240,185,11,.6);display:grid;place-items:center;font-style:normal;font-weight:800;font-size:15px;color:#5A4100}
.orbit i:nth-child(1){top:4%;left:50%}.orbit i:nth-child(2){top:62%;left:4%;transform:scale(.8)}.orbit i:nth-child(3){top:74%;left:84%;transform:scale(.65)}
.cmq{position:relative;z-index:2;background:var(--y);color:#08080A;transform:rotate(-1.5deg);margin:-26px -2vw 0;padding:18px 0;overflow:hidden;box-shadow:0 20px 60px -20px rgba(240,185,11,.6)}
.cmq .t{display:flex;width:max-content;animation:mq 34s linear infinite}
.cmq span{font-family:var(--display);font-size:clamp(26px,3vw,40px);padding:0 28px;white-space:nowrap;display:inline-flex;align-items:center;gap:28px}
.cmq span:after{content:"✦";font-size:.6em}
.cmq.mq2{background:transparent;color:transparent;-webkit-text-stroke:1px rgba(240,185,11,.6);transform:rotate(1deg);margin-top:4px;box-shadow:none}
.cmq.mq2 .t{animation-direction:reverse;animation-duration:44s}
@keyframes mq{to{transform:translateX(-50%)}}
.cs{padding-block:clamp(56px,7vw,90px)}
.cs .wrap{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.cs .wrap>div{padding:26px;border-radius:20px;border:1px solid var(--ln);background:linear-gradient(180deg,rgba(255,255,255,.04),rgba(255,255,255,.01))}
.cs b{display:block;font-family:var(--display);font-weight:400;font-size:clamp(36px,4.2vw,58px);line-height:1;color:#fff}
.cs b em{font-style:normal;color:var(--y)}
.cs small{display:block;margin-top:10px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--so)}
@media (max-width:860px){.cs .wrap{grid-template-columns:1fr 1fr}}
.cp{padding-block:clamp(40px,6vw,90px) clamp(72px,9vw,120px)}
.bento{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-auto-rows:minmax(200px,auto);gap:14px;margin-top:44px}
@media (max-width:1000px){.bento{grid-template-columns:1fr 1fr}}@media (max-width:600px){.bento{grid-template-columns:1fr}}
.tile{position:relative;border-radius:24px;padding:26px;overflow:hidden;background:#121115;border:1px solid var(--ln);display:flex;flex-direction:column;gap:10px;transition:transform .5s cubic-bezier(.16,1,.3,1),border-color .4s,opacity .9s cubic-bezier(.16,1,.3,1);--mx:50%;--my:50%}
.tile:before{content:"";position:absolute;inset:0;background:radial-gradient(420px circle at var(--mx) var(--my),rgba(240,185,11,.16),transparent 45%);opacity:0;transition:opacity .4s;pointer-events:none}
.tile:hover:before{opacity:1}.tile:hover{border-color:rgba(240,185,11,.35)}
.tile .pl{display:flex;align-items:center;justify-content:space-between;gap:10px}
.tile .pl span{font-family:var(--display);font-size:46px;line-height:1;color:var(--y)}
.tile .pl .ic{width:40px;height:40px;padding:9px;border-radius:12px;background:rgba(240,185,11,.12);color:var(--y)}
.tile b{font-family:var(--display);font-weight:400;font-size:clamp(24px,2.4vw,32px);line-height:1.08;color:#fff;margin-top:auto}
.tile small{font-size:13px;color:var(--so)}
.need{margin-top:6px}
.need .lb{display:flex;justify-content:space-between;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--so);margin-bottom:8px}
.need .lb em{font-style:normal;color:#fff;letter-spacing:.04em}
.need .tr{height:6px;border-radius:99px;background:rgba(255,255,255,.08);overflow:hidden}
.need .tr i{display:block;height:100%;width:0;border-radius:inherit;background:linear-gradient(90deg,#B88A06,#FFE27A);transition:width 1.6s cubic-bezier(.16,1,.3,1) .3s}
.tile.in .need .tr i{width:var(--w)}
.tile.big{grid-column:span 2;grid-row:span 2;background:radial-gradient(120% 100% at 100% 0%,rgba(240,185,11,.28),transparent 55%),#121115;padding:34px}
.tile.big .pl span{font-size:84px}
.tile.big b{font-size:clamp(54px,6.4vw,96px);background:linear-gradient(100deg,#C99410 0,#FFE58A 35%,#F0B90B 55%,#FFE58A 80%);background-size:250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:shine 6s linear infinite}
.tile.big .need .tr{height:10px}
@media (max-width:600px){.tile.big{grid-column:auto;grid-row:auto}}
.tile.wide{grid-column:span 2}
@media (max-width:600px){.tile.wide{grid-column:auto}}
.lad{margin-top:56px;padding:clamp(22px,3vw,34px);border-radius:24px;border:1px solid var(--ln);background:#0E0D11}
.lad h4{margin:0 0 6px;font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:var(--y)}
.lad p{margin:0 0 22px;font-size:14px;color:var(--so);max-width:70ch}
.lad .r{display:grid;grid-template-columns:52px minmax(0,1fr) 64px;gap:14px;align-items:center;padding:6px 0}
.lad .r span{font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--so)}
.lad .r em{font-style:normal;text-align:right;font-variant-numeric:tabular-nums;color:#fff;font-size:14px}
.lad .bar{height:26px;border-radius:8px;background:rgba(255,255,255,.05);overflow:hidden;position:relative}
.lad .bar i{position:absolute;inset:0 auto 0 0;width:0;border-radius:8px;background:linear-gradient(90deg,rgba(240,185,11,.3),#F0B90B);transition:width 1.4s cubic-bezier(.16,1,.3,1);transition-delay:calc(var(--d)*80ms)}
.lad.in .bar i{width:var(--w)}
.lad .bar b{position:absolute;left:10px;top:50%;transform:translateY(-50%);font-size:12.5px;font-weight:500;color:#fff;white-space:nowrap;z-index:1;text-shadow:0 1px 6px rgba(0,0,0,.6)}
.cf{padding-block:clamp(72px,9vw,120px)}
.cf .g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:36px}
@media (max-width:900px){.cf .g{grid-template-columns:1fr 1fr}}@media (max-width:560px){.cf .g{grid-template-columns:1fr}}
.cf .g div{position:relative;border-radius:22px;padding:28px;border:1px solid var(--ln);background:#121115;overflow:hidden}
.cf .g div:after{content:"";position:absolute;left:0;top:0;height:3px;width:0;background:var(--y);transition:width 1s cubic-bezier(.16,1,.3,1) .2s}
.cf .g div.in:after{width:100%}
.cf .g b{font-family:var(--display);font-weight:400;font-size:52px;color:var(--y);line-height:1}
.cf .g h3{margin:18px 0 8px;font-size:18px;font-weight:500;color:var(--cr)}
.cf .g p{margin:0;font-weight:300;color:var(--so)}
.cf .g a{text-decoration:underline;text-underline-offset:3px}
.cf .acts{display:flex;gap:12px;flex-wrap:wrap;margin-top:34px}
.ct{padding-block:clamp(40px,6vw,90px) clamp(72px,9vw,120px)}
.ct .in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,72px);align-items:start}
@media (max-width:860px){.ct .in{grid-template-columns:1fr}}
.ct .card{background:#121115;border-radius:24px;padding:clamp(22px,3vw,34px);border:1px solid var(--ln)}
.ct .card h4{margin:0 0 14px;font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:var(--y)}
.ct .card ul{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.ct .card li{display:flex;gap:12px;font-weight:300;color:#E7E1D1}
.ct .card li:before{content:"";flex:none;width:7px;height:7px;margin-top:9px;background:var(--y);transform:rotate(45deg)}
.msg{font-family:ui-monospace,Menlo,monospace;font-size:14px;line-height:1.7;background:#08080A;border:1px dashed rgba(240,185,11,.45);border-radius:16px;padding:18px 20px;color:#F5F1E6;white-space:pre-wrap;margin-top:16px}
.cr{padding-block:clamp(64px,8vw,104px);border-top:1px solid var(--ln)}
.cr details{border-top:1px solid rgba(255,255,255,.1);max-width:880px}
.cr details:last-of-type{border-bottom:1px solid rgba(255,255,255,.1)}
.cr summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:16px;padding:18px 0;font-size:16.5px;color:var(--cr)}
.cr summary::-webkit-details-marker{display:none}
.cr summary:after{content:"+";font-size:22px;line-height:1;color:var(--y);transition:transform .3s}
.cr details[open] summary:after{transform:rotate(45deg)}
.cr details p{margin:0 0 18px;font-weight:300;line-height:1.75;color:var(--so);max-width:74ch}
.cr details a{text-decoration:underline;text-underline-offset:3px}
.cr .fine{margin-top:26px;font-size:13px;color:var(--so);max-width:74ch}
.rv{opacity:0;transform:translateY(30px);transition:opacity .9s cubic-bezier(.16,1,.3,1),transform .9s cubic-bezier(.16,1,.3,1);transition-delay:calc(var(--i,0)*70ms)}
.rv.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.cu *,.cu *:before,.cu *:after{animation:none!important;transition:none!important}.ch h1 .ln span,.fi,.rv{opacity:1;transform:none}.need .tr i,.lad .bar i{width:var(--w)!important}}
"""

JS = r"""
(function(){var C=window.__CUP,RM=matchMedia('(prefers-reduced-motion:reduce)').matches,fine=matchMedia('(pointer:fine)').matches;
var cv=document.querySelector('.ch canvas');
if(cv&&!RM){var c=cv.getContext('2d'),W,H,P=[],dpr=Math.min(2,devicePixelRatio||1);
 function rs(){W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;c.setTransform(dpr,0,0,dpr,0,0);}rs();addEventListener('resize',rs);
 for(var i=0;i<80;i++)P.push({x:Math.random()*W,y:Math.random()*H,r:Math.random()*1.8+.4,s:Math.random()*.45+.12,a:Math.random()*6.28});
 var vis=true;new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe(cv);
 (function t(){if(vis){c.clearRect(0,0,W,H);P.forEach(function(p){p.y-=p.s;p.a+=.02;if(p.y<-5){p.y=H+5;p.x=Math.random()*W;}c.globalAlpha=.3+.35*Math.sin(p.a);c.fillStyle='#F0B90B';c.beginPath();c.arc(p.x,p.y,p.r,0,6.283);c.fill();});}requestAnimationFrame(t);})();}
var cd=document.getElementById('cd'),cl=document.getElementById('cdL');function pad(n){return(n<10?'0':'')+n}
function tick(){var n=Date.now(),s=Date.parse(C.start),e=Date.parse(C.end),t,l;if(n<s){t=s-n;l='Cup starts in';}else if(n<e){t=e-n;l='Cup ends in';}else{t=0;l='Cup finished';}
 var d=Math.floor(t/864e5),h=Math.floor(t%864e5/36e5),m=Math.floor(t%36e5/6e4),x=Math.floor(t%6e4/1e3);cl.textContent=l;
 cd.innerHTML=[[d,'days'],[pad(h),'hrs'],[pad(m),'min'],[pad(x),'sec']].map(function(a){return'<div><b>'+a[0]+'</b><small>'+a[1]+'</small></div>'}).join('');}
tick();setInterval(tick,1000);
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;e.target.classList.add('in');io.unobserve(e.target);if(e.target.dataset.count!==undefined)cu(e.target);});},{threshold:.15});
document.querySelectorAll('.rv,[data-count],.lad,.cf .g div').forEach(function(el){io.observe(el)});
function cu(el){var to=+el.dataset.count,pre=el.dataset.pre||'',suf=el.dataset.suf||'',t0=null;if(RM){el.innerHTML=pre+to.toLocaleString('en-US')+suf;return;}
 (function f(ts){if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/1600),v=Math.round(to*(1-Math.pow(1-p,3)));el.innerHTML=pre+v.toLocaleString('en-US')+suf;if(p<1)requestAnimationFrame(f);})(performance.now());}
if(fine&&!RM){document.querySelectorAll('.tile').forEach(function(t){t.addEventListener('mousemove',function(e){var r=t.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;t.style.setProperty('--mx',x*100+'%');t.style.setProperty('--my',y*100+'%');t.style.transform='perspective(900px) rotateX('+((.5-y)*6)+'deg) rotateY('+((x-.5)*8)+'deg)';});t.addEventListener('mouseleave',function(){t.style.transform='';});});
 document.querySelectorAll('.yb').forEach(function(b){b.addEventListener('mousemove',function(e){var r=b.getBoundingClientRect();b.style.transform='translate('+((e.clientX-r.left-r.width/2)*.15)+'px,'+((e.clientY-r.top-r.height/2)*.25)+'px)';});b.addEventListener('mouseleave',function(){b.style.transform='';});});
 var st=document.querySelector('.cstage');if(st)document.querySelector('.ch').addEventListener('mousemove',function(e){var x=e.clientX/innerWidth-.5,y=e.clientY/innerHeight-.5;st.style.transform='translate('+x*-18+'px,'+y*-18+'px)';});}
var cp=document.getElementById('cpy');if(cp)cp.addEventListener('click',function(){var t=document.getElementById('tmpl').innerText;try{navigator.clipboard.writeText(t);cp.textContent='Copied ✓';setTimeout(function(){cp.textContent='Copy message'},1800);}catch(e){}});
})();
"""

TROPHY = ('<svg class="trophy" viewBox="0 0 200 220" aria-hidden="true" fill="none">'
          '<defs><linearGradient id="tg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF0B0"/><stop offset=".45" stop-color="#F0B90B"/><stop offset="1" stop-color="#8D6600"/></linearGradient>'
          '<linearGradient id="tg2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
          '<path d="M55 20h90v50c0 30-20 52-45 52S55 100 55 70z" fill="url(#tg)"/>'
          '<path d="M72 26h10v44c0 14 6 26 14 32-16-4-24-18-24-32z" fill="url(#tg2)"/>'
          '<path d="M55 34H30c0 28 12 44 30 48M145 34h25c0 28-12 44-30 48" stroke="url(#tg)" stroke-width="9" stroke-linecap="round"/>'
          '<rect x="90" y="120" width="20" height="38" fill="url(#tg)"/><rect x="62" y="156" width="76" height="16" rx="3" fill="url(#tg)"/>'
          '<rect x="50" y="172" width="100" height="28" rx="5" fill="#1C1606" stroke="url(#tg)" stroke-width="3"/>'
          '<text x="100" y="191" text-anchor="middle" font-family="Georgia,serif" font-size="11" letter-spacing="3" fill="#F0B90B">2027</text>'
          '<path d="M100 42l7 14 15 2-11 11 3 15-14-7-14 7 3-15-11-11 15-2z" fill="#08080A" opacity=".5"/></svg>')


def build_cup_page(head, header, footer, esc, common_js, config, tg_dm, fab):
    C = CUP
    pre = config["domain"] + "/"
    P = pool()
    places = C["places"]
    top_min = places[0][5]
    mvp = C["mvp"]

    def need(m, label="Team volume needed"):
        return f'<div class="need"><div class="lb">{label}<em>{m}M USDT</em></div><div class="tr"><i style="--w:{max(4, m / top_min * 100):.0f}%"></i></div></div>'

    t = []
    p1 = places[0]
    t.append(f'<div class="tile big rv"><div class="pl"><span>1st</span>{icon("trophy")}</div><small>Champion team · all in USDT</small><b>{p1[1]:,} USDT</b>{need(p1[5])}<small>Reach {p1[5]}M USDT of team futures volume and finish first.</small></div>')
    for i, (pl, u, g, ic, gv, m) in enumerate(places[1:3], 1):
        t.append(f'<div class="tile rv" style="--i:{i}"><div class="pl"><span>{pl}</span>{icon(ic)}</div><b>{u:,} USDT<br>+ {g}</b>{need(m)}</div>')
    t.append(f'<div class="tile rv" style="--i:3"><div class="pl"><span>4–5</span>{icon("phone")}</div><b>iPhone Pro</b><small>latest model, or {places[3][4]:,} USDT</small>{need(places[3][5])}</div>')
    t.append(f'<div class="tile rv" style="--i:4"><div class="pl"><span>6–10</span>{icon("buds")}</div><b>AirPods Pro</b><small>or {places[5][4]:,} USDT each</small>{need(places[5][5])}</div>')
    t.append(f'<div class="tile wide rv" style="--i:5"><div class="pl"><span>MVP</span>{icon(mvp["icon"])}</div><small>The single trader with the most volume on any team</small><b>{mvp["gift"]} + {mvp["usdt"]} USDT</b>{need(mvp["min"], "Personal volume needed")}</div>')
    t.append(f'<div class="tile wide rv" style="--i:6"><div class="pl"><span>+50%</span>{icon("usdt")}</div><small>Every member, every week, win or not</small><b>Your fee rebate keeps running</b><small>Perpline sends 50% of your Binance trading fees back in USDT every week during the Cup.</small></div>')

    rows = "".join(f'<div class="r"><span>{pl}</span><div class="bar"><i style="--w:{max(2.5, m / top_min * 100):.1f}%;--d:{i}"></i><b>{esc(prize_txt(u, g))}</b></div><em>{m}M</em></div>'
                   for i, (pl, u, g, ic, gv, m) in enumerate(places))

    marquee_items = [f"{p1[1]:,} USDT champion", f"{top_min}M to win", "MacBook Air", "iPad Air", "iPhone Pro", "AirPods Pro", "Apple Watch SE", "Teams of 2 to 5", "January 2027"]
    mq = "".join(f"<span>{esc(x)}</span>" for x in marquee_items) * 2

    tmpl = "CUP\nTeam name: \nCaptain UID: \nMember UIDs: \n(every account opened through the Perpline Binance link)"
    msg_url = tg_dm + "?text=CUP%0ATeam%20name%3A%20%0ACaptain%20UID%3A%20%0AMember%20UIDs%3A%20"
    prize_line = "; ".join(f"{pl}: {prize_txt(u, g)} (minimum {m}M)" for pl, u, g, ic, gv, m in places)
    rules = [
        ("Who runs this", f"{config['brand']}. All prizes are paid by {config['brand']} from our partner commission. The Cup is not organised, sponsored or endorsed by Binance."),
        ("Cup period", C["period"] + f". Team registration is open {C['reg_period']}. Volume from the whole Cup period counts for teams registered in time."),
        ("Who can join", "Anyone 18 or over whose Binance account was opened through the Perpline referral link (ref 15579951) and who lives where Binance serves users. Residents of the Republic of Korea and the United States cannot take part."),
        ("Teams", f"{C['team_min']} to {C['team_max']} members. One person, one account, one team. The captain registers the team on Telegram with the team name and every member's UID. Members can be added until registration closes; nobody can move between teams after that."),
        ("Ranking and minimum volume", f"Teams are ranked by total USDⓈ-M futures volume on Binance during the Cup period, as shown in Binance's partner report to Perpline. Each place also has a minimum team volume: {prize_line}. "
         "A team receives the prize for its rank only if it reached that place's minimum; otherwise it receives the highest remaining prize whose minimum it did reach. Prizes nobody qualifies for are not awarded."),
        ("Who counts in a team", f"A member counts only after trading at least {C['member_min_m']}M USDT, and a team needs at least {C['team_min']} counting members to place. Ties go to the team that reached the volume first."),
        ("Cup MVP", f"The single member, on any team, with the most futures volume, provided it is at least {mvp['min']}M USDT: an {mvp['gift']} and {mvp['usdt']} USDT."),
        ("Splitting a team prize", "Team prizes are paid to the captain, or split between members in the shares the captain tells us in writing before payout. Every gift can be taken as its listed USDT value instead."),
        ("Payout and shipping", f"USDT {C['payout']}, to Binance UIDs or wallets you give us. Gifts ship within 30 days after the Cup to countries we can deliver to; otherwise we pay the USDT value."),
        ("Fair play", "Wash trading, trading between members or linked accounts, multiple accounts per person, or offsetting positions opened only to build volume remove the whole team. We may ask for proof, and our check of the partner report is final."),
        ("Taxes", "Winners are responsible for any tax on prizes in their own country."),
        ("Changes", "If Binance changes its partner terms we may change or end the Cup; any change is posted on this page first."),
        ("Risk", "Leveraged futures can lose all of your margin quickly. Never trade more than you can afford to lose to chase a prize."),
    ]
    rules_html = "".join(f"<details><summary>{esc(k)}</summary><p>{v}</p></details>" for k, v in rules)
    data = dict(start=C["start"], end=C["end"])
    body = f"""<!--BODY-->{header(pre)}<main class="cu">
<section class="ch"><span class="blob b1"></span><span class="blob b2"></span><span class="blob b3"></span><div class="grid"></div><canvas aria-hidden="true"></canvas><div class="wrap">
 <div>
  <span class="k fi"><i></i>January 2027 · Binance Futures · Team cup</span>
  <h1><span class="ln"><span>Perpline</span></span><span class="ln"><span>Trading Cup.</span></span></h1>
  <div class="champ fi">{icon('trophy')}<div><b>{p1[1]:,} USDT</b><small>to the champion team · {top_min}M to win</small></div></div>
  <p class="lede fi">Build a team of {C['team_min']} to {C['team_max']} traders and trade Binance futures through January. Hit {top_min}M USDT and finish first for {p1[1]:,} USDT. Ten teams and one MVP share {P:,} USDT in cash and gifts.</p>
  <div class="crow fi"><div><div class="cd-l" id="cdL">Cup starts in</div><div class="cd" id="cd"></div></div>
  <div style="display:flex;gap:12px;flex-wrap:wrap"><a class="yb" href="{C['ref']}" target="_blank" rel="sponsored noopener" data-place="cup_hero">Open Binance account →</a><a class="yb ln" href="#join">How to enter</a></div></div>
 </div>
 <div class="cstage fi" aria-hidden="true" style="animation-delay:.3s"><span class="glow"></span><span class="ring"></span><span class="ring r2"></span>{TROPHY}<div class="orbit"><i>T</i><i>T</i><i>T</i></div></div>
</div></section>
<div class="cmq" aria-hidden="true"><div class="t">{mq}</div></div>
<div class="cmq mq2" aria-hidden="true"><div class="t">{mq}</div></div>
<section class="cs"><div class="wrap">
  <div class="rv"><b data-count="{p1[1]}">{p1[1]:,}</b><small>USDT to the champion</small></div>
  <div class="rv" style="--i:1"><b data-count="{top_min}" data-suf="<em>M</em>">{top_min}<em>M</em></b><small>team volume to win it</small></div>
  <div class="rv" style="--i:2"><b data-count="{P}">{P:,}</b><small>USDT prize pool</small></div>
  <div class="rv" style="--i:3"><b data-count="11">11</b><small>prizes · 10 teams + MVP</small></div>
</div></section>
<section class="cp"><div class="wrap">
  <span class="k rv"><i></i>Prizes</span>
  <h2 class="rv">Cash at the top. <em>Gifts all the way down.</em></h2>
  <p class="sub rv">Every place has its own volume target. Reach it and the prize is yours; every gift can be taken as USDT instead.</p>
  <div class="bento">{''.join(t)}</div>
  <div class="lad rv"><h4>The volume ladder</h4><p>Minimum team futures volume for each place. Rank first but fall short of {top_min}M, and your team takes the highest prize whose target it did reach.</p>{rows}</div>
</div></section>
<section class="cf" id="join"><div class="wrap">
  <span class="k rv"><i></i>How to enter</span><h2 class="rv">Four steps to the Cup.</h2>
  <div class="g">
    <div class="rv"><b>01</b><h3>Open Binance through Perpline</h3><p>Every member signs up with <a href="{C['ref']}" target="_blank" rel="sponsored noopener">our Binance link</a>. Accounts opened another way can't count.</p></div>
    <div class="rv" style="--i:1"><b>02</b><h3>Build your team</h3><p>{C['team_min']} to {C['team_max']} traders. Pick a captain and a team name.</p></div>
    <div class="rv" style="--i:2"><b>03</b><h3>Register on Telegram</h3><p>The captain sends CUP, the team name and every UID to <a href="{tg_dm}" target="_blank" rel="noopener">@{esc(config['telegram_dm'])}</a> by 20 January.</p></div>
    <div class="rv" style="--i:3"><b>04</b><h3>Trade in January</h3><p>USDⓈ-M futures volume from 1 to 31 January counts. Results and payouts {C['payout']}.</p></div>
  </div>
  <div class="acts rv"><a class="yb" href="{C['ref']}" target="_blank" rel="sponsored noopener" data-place="cup_steps">Open Binance account →</a><a class="yb ln" href="{msg_url}" target="_blank" rel="noopener">Register team on Telegram</a></div>
</div></section>
<section class="ct"><div class="wrap in">
  <div class="rv"><span class="k"><i></i>Registration message</span><h2>Copy, fill in, send.</h2>
    <p class="sub">Send this to <a href="{tg_dm}" target="_blank" rel="noopener">@{esc(config['telegram_dm'])}</a>. We reply to confirm your team, usually within a day. Questions about the Cup go to the same place.</p>
    <div class="msg" id="tmpl">{esc(tmpl)}</div>
    <div style="margin-top:16px"><button type="button" id="cpy" class="yb ln">Copy message</button></div></div>
  <div class="card rv" style="--i:1"><h4>Good to know</h4><ul>
    <li>Ranking is by team futures volume, the one number Binance reports to us for every account, so nobody has to send screenshots.</li>
    <li>A member needs at least {C['member_min_m']}M USDT of volume to count, and a team needs {C['team_min']} counting members.</li>
    <li>Each place has its own volume target, from {places[-1][5]}M for 6th to 10th up to {top_min}M for the title.</li>
    <li>Your 50% fee rebate keeps coming every week during the Cup.</li>
    <li>Not open to residents of Korea or the United States.</li>
  </ul></div>
</div></section>
<section class="cr" id="rules"><div class="wrap">
  <span class="k"><i></i>The fine print</span><h2>Cup rules</h2>
  {rules_html}
  <p class="fine">Cup ID {C['id']}. Join <a href="{config['telegram_group_url']}" target="_blank" rel="noopener">{esc(config['telegram_group_name'])}</a> on Telegram for standings updates.</p>
</div></section>
</main>{footer(pre)}{fab}<script>{common_js}btcPill();</script><script>window.__CUP={json.dumps(data)};{JS}</script>"""
    title = f"{C['name']}: {p1[1]:,} USDT to the champion team on Binance Futures | {config['brand']}"
    desc = f"January 2027 team trading cup on Binance Futures: {p1[1]:,} USDT for the team that reaches {top_min}M and finishes first, {P:,} USDT in cash and gifts for ten teams and an MVP. Sign up through Perpline and register on Telegram."
    return head(title, desc, pre + C["path"]) + f"<style>{CSS}</style>" + body
