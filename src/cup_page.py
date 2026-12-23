"""Perpline Trading Cup on Binance Futures — January 2027. 세준 지시 2026-12-23 14:47:
"바이낸스 이벤트로 크게, 상금 30k 상당, 1월 대회, 내 레퍼럴 가입 후 참여, 텔레그램 문의, 1등팀 20k 테더, 나머지 테더+상품 섞어서."
Page: /cup/  · Ranked by team futures volume (the only number we can verify from the Binance partner report).
Edit prizes/dates in CUP, rebuild with build.py.
"""
import json
from season_event import icon

CUP = {
    "id": "cup-2027-01",
    "path": "cup/",
    "name": "Perpline Trading Cup",
    "start": "2027-01-01T00:00:00Z",
    "end": "2027-01-31T23:59:59Z",
    "reg_end": "2027-01-20T23:59:59Z",
    "period": "1 January 2027, 00:00 UTC to 31 January 2027, 23:59 UTC",
    "reg_period": "now until 20 January 2027, 23:59 UTC",
    "payout": "by 14 February 2027",
    "ref": "https://www.binance.com/register?ref=15579951",
    "team_min": 2, "team_max": 5, "member_min_m": 1,
    # (place label, usdt, gift name or None, gift icon, gift usdt value)
    "prizes": [
        ("1st team", 20000, None, None, 0),
        ("2nd team", 3000, "MacBook Air", "laptop", 1100),
        ("3rd team", 1500, "iPad Air", "tablet", 600),
        ("4th team", 0, "iPhone Pro (latest)", "phone", 1100),
        ("5th team", 0, "iPhone Pro (latest)", "phone", 1100),
    ],
    "rest": dict(places="6th to 10th team", gift="AirPods Pro", icon="buds", each=250, n=5),
    "mvp": dict(usdt=200, gift="Apple Watch SE", icon="watch", value=250),
}


def pool():
    c = CUP
    return sum(u + g for _, u, _, _, g in c["prizes"]) + c["rest"]["each"] * c["rest"]["n"] + c["mvp"]["usdt"] + c["mvp"]["value"]


CSS = r"""
.cu{--ink:#0B0B0D;--y:#F0B90B;--y2:#FFD84D;--cr:#F5F1E6;--so:#A9A497;background:#0B0B0D;color:var(--cr);overflow:hidden}
.cu a{color:inherit}.cu .wrap{position:relative;z-index:1}
.cu .k{display:inline-flex;align-items:center;gap:10px;font-size:11.5px;font-weight:500;letter-spacing:.26em;text-transform:uppercase;color:var(--y)}
.cu .k i{width:7px;height:7px;background:currentColor;transform:rotate(45deg)}
.cu h2{font-family:var(--display);font-weight:400;font-size:clamp(38px,5vw,68px);line-height:1;margin:14px 0;color:var(--cr)}
.cu h2 em{color:var(--y)}
.cu .sub{max-width:60ch;font-weight:300;color:var(--so);margin:0}
.ch{position:relative;min-height:min(94vh,900px);display:flex;align-items:center;padding-block:clamp(72px,10vw,140px);background:radial-gradient(90% 80% at 80% 0%,#3B2E05 0,#141107 45%,#0B0B0D 100%)}
.ch>.wrap{width:100%}
.ch canvas{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.ch h1{font-family:var(--display);font-weight:400;font-size:clamp(54px,9vw,140px);line-height:.92;margin:24px 0 0;color:var(--cr)}
.ch h1 span{display:block;opacity:0;transform:translateY(30px);animation:cUp .9s cubic-bezier(.2,.7,.2,1) forwards}
.ch h1 span:nth-child(2){animation-delay:.12s;color:var(--y);font-style:italic}
.ch .pool{margin-top:30px;display:flex;align-items:baseline;gap:16px;flex-wrap:wrap;opacity:0;animation:cUp .9s .3s forwards}
.ch .pool b{font-family:var(--display);font-weight:400;font-size:clamp(64px,10vw,150px);line-height:.85;background:linear-gradient(100deg,#C99410 0,#FFE58A 35%,#F0B90B 55%,#FFE58A 80%);background-size:250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:shine 5s linear infinite}
.ch .pool span{font-size:13px;letter-spacing:.22em;text-transform:uppercase;color:var(--so)}
@keyframes shine{to{background-position:-250% 0}}
@keyframes cUp{to{opacity:1;transform:none}}
.ch .lede{opacity:0;animation:cUp .9s .45s forwards;margin-top:22px;max-width:56ch;font-weight:300;font-size:clamp(17px,1.5vw,20px);color:#DAD4C4}
.ch .row{display:flex;flex-wrap:wrap;align-items:flex-end;gap:26px 40px;margin-top:38px;opacity:0;animation:cUp .9s .6s forwards}
.cd{display:flex;gap:10px}
.cd div{min-width:74px;padding:12px 10px 10px;border:1px solid rgba(240,185,11,.35);background:rgba(11,11,13,.5);backdrop-filter:blur(6px);text-align:center}
.cd b{display:block;font-family:var(--display);font-weight:400;font-size:40px;line-height:1;font-variant-numeric:tabular-nums}
.cd small{font-size:10.5px;letter-spacing:.22em;text-transform:uppercase;color:var(--so)}
.cd-l{font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:var(--y);margin-bottom:10px}
.yb{display:inline-flex;align-items:center;gap:10px;padding:17px 28px;background:var(--y);color:#0B0B0D!important;text-decoration:none;font-size:12.5px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;border:1px solid var(--y);transition:transform .25s,background .25s;box-shadow:0 10px 40px -12px rgba(240,185,11,.7)}
.yb:hover{transform:translateY(-2px);background:var(--y2)}
.yb.ln{background:transparent;color:var(--cr)!important;border-color:rgba(245,241,230,.35);box-shadow:none}
.trophy{position:absolute;right:clamp(-40px,5vw,90px);top:50%;transform:translateY(-50%);width:clamp(240px,30vw,440px);color:var(--y);opacity:.95;animation:fl 6s ease-in-out infinite;filter:drop-shadow(0 30px 60px rgba(240,185,11,.35))}
@keyframes fl{0%,100%{transform:translateY(-50%)}50%{transform:translateY(calc(-50% - 14px))}}
@media (max-width:900px){.trophy{opacity:.14;right:-80px}}
.cs{border-top:1px solid rgba(240,185,11,.2);border-bottom:1px solid rgba(240,185,11,.2);background:#111012}
.cs .wrap{display:grid;grid-template-columns:repeat(4,1fr)}
.cs div{padding:28px 18px 26px 0}
.cs b{display:block;font-family:var(--display);font-weight:400;font-size:clamp(34px,4vw,52px);line-height:1;color:var(--y)}
.cs small{font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--so)}
@media (max-width:760px){.cs .wrap{grid-template-columns:1fr 1fr}}
.cp{padding-block:clamp(72px,9vw,128px)}
.cpod{display:grid;grid-template-columns:1fr 1.15fr 1fr;align-items:end;gap:14px;margin-top:44px}
.cpod>div{display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px}
.cpod .bar{width:100%;border-radius:16px 16px 0 0;height:0;transition:height 1.2s cubic-bezier(.2,.7,.2,1);background:linear-gradient(180deg,var(--c),color-mix(in srgb,var(--c) 25%,#16151A));display:flex;justify-content:center;padding-top:16px;font-family:var(--display);font-size:56px;color:#0B0B0D}
.cpod.in .p1 .bar{height:300px}.cpod.in .p2 .bar{height:210px;transition-delay:.15s}.cpod.in .p3 .bar{height:160px;transition-delay:.3s}
.cpod .p1{--c:#F0B90B}.cpod .p2{--c:#D9D9E0}.cpod .p3{--c:#D89355}
.cpod b{font-family:var(--display);font-weight:400;font-size:clamp(26px,3.4vw,46px);color:#fff;line-height:1}
.cpod .p1 b{font-size:clamp(34px,4.6vw,64px);color:var(--y)}
.cpod small{font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:var(--so)}
.cpod .gift{display:inline-flex;align-items:center;gap:8px;font-size:14px;color:#E7E1D1}
.cpod .gift .ic{width:20px;height:20px;color:var(--y)}
@media (max-width:640px){.cpod{grid-template-columns:1fr}.cpod .p1{order:-1}.cpod.in .bar{height:70px!important}}
.cgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:26px}
@media (max-width:1100px){.cgrid{grid-template-columns:1fr 1fr}}@media (max-width:600px){.cgrid{grid-template-columns:1fr}}
.cgrid>div{background:#16151A;border:1px solid rgba(255,255,255,.07);border-radius:18px;padding:24px;display:flex;gap:16px;align-items:flex-start;transition:transform .3s,border-color .3s}
.cgrid>div:hover{transform:translateY(-4px);border-color:rgba(240,185,11,.4)}
.cgrid .ic{flex:none;width:46px;height:46px;padding:11px;border-radius:12px;background:rgba(240,185,11,.12);color:var(--y)}
.cgrid small{display:block;font-size:11.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--y)}
.cgrid b{display:block;font-family:var(--display);font-weight:400;font-size:26px;line-height:1.1;color:#fff;margin-top:6px}
.cgrid span{display:block;font-size:13.5px;color:var(--so);margin-top:6px}
.cf{padding-block:clamp(72px,9vw,120px);background:#111012}
.cf .g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:36px}
@media (max-width:900px){.cf .g{grid-template-columns:1fr 1fr}}@media (max-width:560px){.cf .g{grid-template-columns:1fr}}
.cf .g div{border:1px solid rgba(240,185,11,.2);border-radius:18px;padding:26px;background:rgba(255,255,255,.02)}
.cf .g b{font-family:var(--display);font-weight:400;font-size:48px;color:var(--y);line-height:1}
.cf .g h3{margin:16px 0 6px;font-size:18px;font-weight:500;color:var(--cr)}
.cf .g p{margin:0;font-weight:300;color:var(--so)}
.cf .g a{text-decoration:underline;text-underline-offset:3px}
.cf .acts{display:flex;gap:12px;flex-wrap:wrap;margin-top:34px}
.ct{padding-block:clamp(72px,9vw,120px)}
.ct .in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,72px);align-items:start}
@media (max-width:860px){.ct .in{grid-template-columns:1fr}}
.ct .card{background:#16151A;border-radius:20px;padding:clamp(22px,3vw,34px);border:1px solid rgba(255,255,255,.07)}
.ct .card h4{margin:0 0 14px;font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:var(--y)}
.ct .card ul{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.ct .card li{display:flex;gap:12px;font-weight:300;color:#E7E1D1}
.ct .card li:before{content:"";flex:none;width:7px;height:7px;margin-top:9px;background:var(--y);transform:rotate(45deg)}
.msg{font-family:ui-monospace,Menlo,monospace;font-size:14px;line-height:1.7;background:#0B0B0D;border:1px dashed rgba(240,185,11,.4);border-radius:12px;padding:16px 18px;color:#F5F1E6;white-space:pre-wrap;margin-top:14px}
.cr{padding-block:clamp(64px,8vw,104px);background:#0B0B0D;border-top:1px solid rgba(255,255,255,.06)}
.cr details{border-top:1px solid rgba(255,255,255,.1);max-width:860px}
.cr details:last-of-type{border-bottom:1px solid rgba(255,255,255,.1)}
.cr summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:16px;padding:18px 0;font-size:16.5px;color:var(--cr)}
.cr summary::-webkit-details-marker{display:none}
.cr summary:after{content:"+";font-size:22px;line-height:1;color:var(--y);transition:transform .3s}
.cr details[open] summary:after{transform:rotate(45deg)}
.cr details p{margin:0 0 18px;font-weight:300;line-height:1.75;color:var(--so);max-width:74ch}
.cr details a{text-decoration:underline;text-underline-offset:3px}
.cr .fine{margin-top:26px;font-size:13px;color:var(--so);max-width:74ch}
.rv{opacity:0;transform:translateY(26px);transition:opacity .8s cubic-bezier(.2,.7,.2,1),transform .8s cubic-bezier(.2,.7,.2,1)}
.rv.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.cu *,.cu *:before,.cu *:after{animation:none!important;transition:none!important}.ch h1 span,.ch .pool,.ch .lede,.ch .row,.rv{opacity:1;transform:none}.cpod .bar{height:120px!important}}
"""

JS = r"""
(function(){var C=window.__CUP,RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
var cv=document.querySelector('.ch canvas');
if(cv&&!RM){var c=cv.getContext('2d'),W,H,P=[],dpr=Math.min(2,devicePixelRatio||1);
 function rs(){W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;c.setTransform(dpr,0,0,dpr,0,0);}rs();addEventListener('resize',rs);
 for(var i=0;i<90;i++)P.push({x:Math.random()*W,y:Math.random()*H,r:Math.random()*2+.5,s:Math.random()*.5+.15,a:Math.random()*6.28});
 var vis=true;new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe(cv);
 (function t(){if(vis){c.clearRect(0,0,W,H);P.forEach(function(p){p.y-=p.s;p.a+=.02;if(p.y<-5){p.y=H+5;p.x=Math.random()*W;}c.globalAlpha=.35+.35*Math.sin(p.a);c.fillStyle='#F0B90B';c.beginPath();c.arc(p.x,p.y,p.r,0,6.283);c.fill();});}requestAnimationFrame(t);})();}
var cd=document.getElementById('cd'),cl=document.getElementById('cdL');function pad(n){return(n<10?'0':'')+n}
function tick(){var n=Date.now(),s=Date.parse(C.start),e=Date.parse(C.end),t,l;if(n<s){t=s-n;l='Cup starts in';}else if(n<e){t=e-n;l='Cup ends in';}else{t=0;l='Cup finished';}
 var d=Math.floor(t/864e5),h=Math.floor(t%864e5/36e5),m=Math.floor(t%36e5/6e4),x=Math.floor(t%6e4/1e3);cl.textContent=l;
 cd.innerHTML=[[d,'days'],[pad(h),'hrs'],[pad(m),'min'],[pad(x),'sec']].map(function(a){return'<div><b>'+a[0]+'</b><small>'+a[1]+'</small></div>'}).join('');}
tick();setInterval(tick,1000);
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;e.target.classList.add('in');io.unobserve(e.target);if(e.target.dataset.count!==undefined)cu(e.target);});},{threshold:.2});
document.querySelectorAll('.rv,[data-count],.cpod').forEach(function(el){io.observe(el)});
function cu(el){var to=+el.dataset.count,pre=el.dataset.pre||'',t0=null;if(RM){el.textContent=pre+to.toLocaleString('en-US');return;}
 (function f(ts){if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/1500),v=Math.round(to*(1-Math.pow(1-p,3)));el.textContent=pre+v.toLocaleString('en-US');if(p<1)requestAnimationFrame(f);})(performance.now());}
var cp=document.getElementById('cpy');if(cp)cp.addEventListener('click',function(){var t=document.getElementById('tmpl').innerText;try{navigator.clipboard.writeText(t);cp.textContent='Copied';setTimeout(function(){cp.textContent='Copy message'},1800);}catch(e){}});
})();
"""

TROPHY = ('<svg class="trophy" viewBox="0 0 200 220" aria-hidden="true" fill="none">'
          '<defs><linearGradient id="tg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE58A"/><stop offset=".5" stop-color="#F0B90B"/><stop offset="1" stop-color="#9C7406"/></linearGradient></defs>'
          '<path d="M55 20h90v50c0 30-20 52-45 52S55 100 55 70z" fill="url(#tg)"/>'
          '<path d="M55 34H30c0 28 12 44 30 48M145 34h25c0 28-12 44-30 48" stroke="url(#tg)" stroke-width="9" stroke-linecap="round"/>'
          '<rect x="90" y="120" width="20" height="38" fill="url(#tg)"/><rect x="62" y="156" width="76" height="16" rx="3" fill="url(#tg)"/>'
          '<rect x="50" y="172" width="100" height="26" rx="4" fill="#2A2108" stroke="url(#tg)" stroke-width="3"/>'
          '<path d="M100 42l7 14 15 2-11 11 3 15-14-7-14 7 3-15-11-11 15-2z" fill="#0B0B0D" opacity=".55"/></svg>')


def build_cup_page(head, header, footer, esc, common_js, config, tg_dm, fab):
    C = CUP
    pre = config["domain"] + "/"
    P = pool()
    pz = {p[0]: p for p in C["prizes"]}

    def pod(lbl, cls, num):
        _, u, g, ic, gv = pz[lbl]
        gift = f'<span class="gift">{icon(ic)} + {esc(g)}</span>' if g else '<span class="gift">all in USDT</span>'
        return f'<div class="{cls}"><small>{lbl}</small><b>{u:,} USDT</b>{gift}<span class="bar">{num}</span></div>'

    cards = []
    for lbl, u, g, ic, gv in C["prizes"][3:]:
        cards.append(f'<div class="rv">{icon(ic)}<div><small>{lbl}</small><b>{esc(g)}</b><span>or {gv:,} USDT, winner\'s choice</span></div></div>')
    r = C["rest"]
    cards.append(f'<div class="rv">{icon(r["icon"])}<div><small>{r["places"]}</small><b>{r["gift"]} each</b><span>or {r["each"]:,} USDT each</span></div></div>')
    m = C["mvp"]
    cards.append(f'<div class="rv">{icon("trophy")}<div><small>Cup MVP · top single trader</small><b>{m["gift"]} + {m["usdt"]} USDT</b><span>the member with the most volume on any team</span></div></div>')

    tmpl = f"CUP\nTeam name: \nCaptain UID: \nMember UIDs: \n(each account opened through the Perpline Binance link)"
    msg_url = tg_dm + "?text=CUP%0ATeam%20name%3A%20%0ACaptain%20UID%3A%20%0AMember%20UIDs%3A%20"
    rules = [
        ("Who runs this", f"{config['brand']}. All prizes are paid by {config['brand']} from our partner commission. The Cup is not organised, sponsored or endorsed by Binance."),
        ("Cup period", C["period"] + f". Team registration is open {C['reg_period']}. Volume from the whole Cup period counts for teams registered in time."),
        ("Who can join", "Anyone 18 or over whose Binance account was opened through the Perpline referral link (ref 15579951) and who lives where Binance serves users. Residents of the Republic of Korea and the United States cannot take part."),
        ("Teams", f"{C['team_min']} to {C['team_max']} members. One person, one account, one team. The captain registers the team on Telegram with the team name and every member's UID. Members can be added until registration closes; nobody can move between teams after that."),
        ("How teams are ranked", f"By the team's total USDⓈ-M futures volume on Binance during the Cup period, as shown in Binance's partner report to Perpline. A member counts only after trading at least {C['member_min_m']}M USDT, and a team needs at least {C['team_min']} counting members to place. Ties go to the team that reached the volume first."),
        ("Prizes", "1st team: 20,000 USDT. 2nd: 3,000 USDT and a MacBook Air. 3rd: 1,500 USDT and an iPad Air. 4th and 5th: the latest iPhone Pro each. 6th to 10th: AirPods Pro each. Cup MVP (the single member with the most volume): an Apple Watch SE and 200 USDT."),
        ("Splitting a team prize", "Team prizes are paid to the captain, or split between members in the shares the captain tells us in writing before payout. Gifts can be taken as their listed USDT value instead."),
        ("Payout and shipping", f"USDT {C['payout']}, to Binance UIDs or wallets you give us. Gifts ship within 30 days after the Cup to countries we can deliver to; otherwise we pay the USDT value."),
        ("Fair play", "Wash trading, trading between members or linked accounts, multiple accounts per person, or offsetting positions opened only to build volume remove the whole team. We may ask for proof, and our check of the partner report is final."),
        ("Fee rebate", "Your usual 50% Perpline fee rebate on Binance keeps running during the Cup."),
        ("Taxes", "Winners are responsible for any tax on prizes in their own country."),
        ("Changes", "If Binance changes its partner terms we may change or end the Cup; any change is posted on this page first."),
        ("Risk", "Leveraged futures can lose all of your margin quickly. Never trade more than you can afford to lose to chase a prize."),
    ]
    rules_html = "".join(f"<details><summary>{esc(k)}</summary><p>{v}</p></details>" for k, v in rules)
    data = dict(start=C["start"], end=C["end"])
    body = f"""<!--BODY-->{header(pre)}<main class="cu">
<section class="ch"><canvas aria-hidden="true"></canvas>{TROPHY}<div class="wrap">
  <span class="k"><i></i>January 2027 · on Binance Futures</span>
  <h1><span>Perpline</span><span>Trading Cup.</span></h1>
  <div class="pool"><b>{P:,}</b><span>USDT prize pool<br>in cash and gifts</span></div>
  <p class="lede">Build a team of {C['team_min']} to {C['team_max']} traders, trade Binance futures through January, and the team with the most volume takes 20,000 USDT. Ten teams and one MVP win.</p>
  <div class="row"><div><div class="cd-l" id="cdL">Cup starts in</div><div class="cd" id="cd"></div></div>
  <div style="display:flex;gap:12px;flex-wrap:wrap"><a class="yb" href="{C['ref']}" target="_blank" rel="sponsored noopener" data-place="cup_hero">Open Binance account</a><a class="yb ln" href="#join">How to enter</a></div></div>
</div></section>
<section class="cs"><div class="wrap">
  <div><b data-count="{P}">{P:,}</b><small>USDT prize pool</small></div>
  <div><b data-count="20000">20,000</b><small>USDT to the winning team</small></div>
  <div><b data-count="11">11</b><small>prizes, 10 teams + MVP</small></div>
  <div><b data-count="31">31</b><small>days of trading</small></div>
</div></section>
<section class="cp"><div class="wrap">
  <span class="k rv"><i></i>The prizes</span>
  <h2 class="rv">Cash at the top, <em>gifts all the way down.</em></h2>
  <p class="sub rv">Every gift can be taken as USDT instead. Prizes stack with your usual 50% fee rebate.</p>
  <div class="cpod">{pod('2nd team', 'p2', 2)}{pod('1st team', 'p1', 1)}{pod('3rd team', 'p3', 3)}</div>
  <div class="cgrid">{''.join(cards)}</div>
</div></section>
<section class="cf" id="join"><div class="wrap">
  <span class="k rv"><i></i>How to enter</span><h2 class="rv">Four steps to the Cup.</h2>
  <div class="g">
    <div class="rv"><b>01</b><h3>Open Binance through Perpline</h3><p>Every member signs up with <a href="{C['ref']}" target="_blank" rel="sponsored noopener">our Binance link</a>. Accounts opened another way can't count.</p></div>
    <div class="rv"><b>02</b><h3>Build your team</h3><p>{C['team_min']} to {C['team_max']} traders. Pick a captain and a team name.</p></div>
    <div class="rv"><b>03</b><h3>Register on Telegram</h3><p>The captain sends CUP, the team name and every UID to <a href="{tg_dm}" target="_blank" rel="noopener">@{esc(config['telegram_dm'])}</a> by 20 January.</p></div>
    <div class="rv"><b>04</b><h3>Trade in January</h3><p>USDⓈ-M futures volume from 1 to 31 January counts. Results and payouts {C['payout']}.</p></div>
  </div>
  <div class="acts rv"><a class="yb" href="{C['ref']}" target="_blank" rel="sponsored noopener" data-place="cup_steps">Open Binance account</a><a class="yb ln" href="{msg_url}" target="_blank" rel="noopener">Register team on Telegram</a></div>
</div></section>
<section class="ct"><div class="wrap in">
  <div class="rv"><span class="k"><i></i>Registration message</span><h2>Copy, fill in, send.</h2>
    <p class="sub">Send this to <a href="{tg_dm}" target="_blank" rel="noopener">@{esc(config['telegram_dm'])}</a>. We reply to confirm your team, usually within a day. Questions about the Cup go to the same place.</p>
    <div class="msg" id="tmpl">{esc(tmpl)}</div>
    <div style="margin-top:14px"><button type="button" id="cpy" class="yb ln" style="cursor:pointer;font:inherit;font-size:12px;letter-spacing:.2em;text-transform:uppercase">Copy message</button></div></div>
  <div class="card rv"><h4>Good to know</h4><ul>
    <li>Ranking is by team futures volume, the one number Binance reports to us for every account, so nobody has to send screenshots.</li>
    <li>A member needs at least {C['member_min_m']}M USDT of volume to count, and a team needs {C['team_min']} counting members.</li>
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
    title = f"{C['name']}: {P:,} USDT team trading competition on Binance Futures | {config['brand']}"
    desc = f"January 2027 team trading cup on Binance Futures: {P:,} USDT in prizes, 20,000 USDT to the winning team, gifts for ten teams. Sign up through Perpline and register on Telegram."
    return head(title, desc, pre + C["path"]) + f"<style>{CSS}</style>" + body
