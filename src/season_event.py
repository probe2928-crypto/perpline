"""Perpline · monthly trading event (seasonal). 세준 지시 2026-12-21: 매달 1번 이벤트, 이번 달은 크리스마스.
12/21 23:43 세준: 거래소마다 탭으로 따로, 상품·USDT 다양하게, 모션, 페이지 고도화. 한도는 괜찮다고 함.
- Page: /xmas/  (SEASON["path"]) — tabs per exchange (#btcc #crypfine #toobit #deepcoin), reward calculator, motion
- Banner + top bar + popup: assets/event/season.js (generated below; off by itself outside show_from..end, skips /ko/)
Change amounts here only, then run build.py. Next month: copy SEASON, change id/name/dates/path/theme, rebuild.
"""
import json

SEASON = {
    "id": "xmas-2026",
    "path": "xmas/",
    "name": "Holiday Volume Event",
    "kicker": "Christmas on Perpline",
    "start": "2026-12-22T00:00:00Z",
    "show_from": "2026-12-21T00:00:00Z",  # 배너·팝업 노출 시작(이벤트 시작 전 예고 포함)
    "end": "2027-01-21T23:59:59Z",
    "period": "22 December 2026, 00:00 UTC to 21 January 2027, 23:59 UTC",
    "period_short": "22 Dec – 21 Jan",
    "payout": "by 31 January 2027",
    "cap": 3000,
    "tg_word": "XMAS",
    # per = USDT for every full 1,000,000 USDT of futures volume; min = volume (millions) needed to qualify
    # each venue also runs its own extra: fast start / leaderboard / gift ladder / streak
    "venues": [
        dict(slug="btcc", name="BTCC", per=50, min=5, theme="arctic", kind="Volume Ladder",
             title="The Arctic Ladder",
             line="The highest rate on Perpline this month, a fast-start bonus for new accounts and a pair of AirPods Pro at 50M.",
             ref="https://partner.btcc.com/kr/c/DDHOR6",
             fast=dict(days=7, vol=10, usdt=150),
             gifts=[(50, "AirPods Pro", "buds", 250)]),
        dict(slug="crypfine", name="Crypfine", per=45, min=3, theme="velvet", kind="Leaderboard",
             title="The Velvet Leaderboard",
             line="Every million pays, and the ten biggest traders of the month split 5,050 USDT on top.",
             ref="https://www.crypfine.com/auth/NDVTRSK",
             board=[(1, 2000), (2, 1000), (3, 500)], board_rest=(4, 10, 150), board_min=20),
        dict(slug="toobit", name="Toobit", per=40, min=3, theme="evergreen", kind="Gift Ladder",
             title="The Evergreen Gift Ladder",
             line="Climb three steps and unwrap an Apple Watch, an iPad Air and the latest iPhone Pro, or take the USDT instead.",
             ref="https://www.toobit.com/t/gz2tIx",
             gifts=[(20, "Apple Watch SE", "watch", 250), (60, "iPad Air", "tablet", 600), (150, "iPhone Pro (latest model)", "phone", 1100)]),
        dict(slug="deepcoin", name="Deepcoin", per=30, min=1, theme="ember", kind="Advent Streak",
             title="The Ember Advent Streak",
             line="Every million counts from the first one. Trade on more days and the streak rewards stack up to a Nintendo Switch 2.",
             ref="https://s.deepcoin.com/jdhaafj",
             streak_vol=1,
             streak=[(7, "50 USDT", None, 50), (15, "150 USDT", None, 150), (25, "Nintendo Switch 2", "console", 450)]),
    ],
    "club": dict(volume=300, usdt=1000, gift="MacBook Air", days=60),
}

THEMES = {  # bg, card, accent, ink-on-accent, soft text, glow
    "arctic":    ("#0B1734", "#14244F", "#9CC7FF", "#0B1734", "#C9D8F2", "#3E6BD6"),
    "velvet":    ("#1E0D33", "#2F174D", "#D3B0FF", "#1E0D33", "#DCCDEB", "#8B4FE0"),
    "evergreen": ("#082C28", "#0F423B", "#7FE0C2", "#082C28", "#C3E3DA", "#22A88A"),
    "ember":     ("#2E1008", "#47190D", "#FF9A52", "#2E1008", "#F0D2C2", "#E2561E"),
}

ICONS = {  # generic line icons, not product drawings
    "buds": '<path d="M7 5a3 3 0 0 1 3 3v6a2 2 0 0 1-4 0V8a1 1 0 0 0-1-1M17 5a3 3 0 0 0-3 3v6a2 2 0 0 0 4 0V8a1 1 0 0 1 1-1"/>',
    "watch": '<rect x="7" y="7" width="10" height="10" rx="3"/><path d="M9 7V3h6v4M9 17v4h6v-4M12 10v2.5l1.5 1"/>',
    "tablet": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M11 18h2"/>',
    "phone": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M10.5 5h3"/>',
    "console": '<rect x="2.5" y="7" width="19" height="10" rx="3"/><path d="M7 10v4M5 12h4"/><circle cx="16" cy="11" r=".8"/><circle cx="18" cy="13" r=".8"/>',
    "laptop": '<rect x="5" y="5" width="14" height="10" rx="1.5"/><path d="M3 18h18"/>',
    "gift": '<rect x="3.5" y="9" width="17" height="11" rx="1"/><path d="M3 9h18v3H3zM12 9v11M12 9c-2-4-6-4-6-1.5S10 9 12 9c2 0 6 0 6-1.5S14 5 12 9"/>',
    "trophy": '<path d="M8 4h8v5a4 4 0 0 1-8 0zM8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M8.5 20h7M10 17h4"/>',
    "bolt": '<path d="M13 2 5 13h6l-1 9 8-11h-6z"/>',
    "usdt": '<circle cx="12" cy="12" r="9"/><path d="M8 8h8M12 8v9M8.5 11.5c1 .7 2.2 1 3.5 1s2.5-.3 3.5-1"/>',
}


def icon(name, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


def cap_at(v):
    """Full millions needed to reach the cap."""
    return -(-SEASON["cap"] // v["per"])


def tiers(v):
    pts = sorted({v["min"], 10, 30, cap_at(v)})
    return [(m, min(SEASON["cap"], m * v["per"])) for m in pts]


CSS = r"""
.xm{--night:#07130E;--pine:#0E2419;--gold:#E2BE68;--gold2:#F3D891;--cream:#F6EEDC;--soft:#BDB6A3;background:var(--night);color:var(--cream);overflow:hidden}
.xm a{color:inherit}
.xm .wrap{position:relative;z-index:1}
.xm .k{display:inline-flex;align-items:center;gap:10px;font-size:11.5px;font-weight:500;letter-spacing:.26em;text-transform:uppercase;color:var(--gold)}
.xm .k i{width:7px;height:7px;background:currentColor;transform:rotate(45deg)}
.xm h2{font-family:var(--display);font-weight:400;font-size:clamp(38px,5vw,68px);line-height:1;margin:14px 0 14px;color:var(--cream)}
.xm h2 em{color:var(--gold)}
.xm .sub{max-width:60ch;font-weight:300;color:var(--soft);margin:0}
/* hero */
.xh{position:relative;min-height:min(92vh,880px);display:flex;align-items:center;padding-block:clamp(72px,10vw,140px) clamp(64px,8vw,110px);background:radial-gradient(120% 90% at 78% 8%,#1C4632 0,#0E2419 42%,#07130E 100%)}
.xh>.wrap{width:100%}
.xh canvas{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.xh h1{font-family:var(--display);font-weight:400;font-size:clamp(52px,8.6vw,132px);line-height:.94;margin:26px 0 0;max-width:12ch;color:var(--cream)}
.xh h1 span{display:block;opacity:0;transform:translateY(28px);animation:xUp .9s cubic-bezier(.2,.7,.2,1) forwards}
.xh h1 span:nth-child(2){animation-delay:.12s}.xh h1 span:nth-child(3){animation-delay:.24s;color:var(--gold);font-style:italic}
.xh .lede{opacity:0;animation:xUp .9s .4s cubic-bezier(.2,.7,.2,1) forwards;margin-top:28px;max-width:54ch;font-weight:300;font-size:clamp(17px,1.5vw,20px);color:#D8D2C2}
@keyframes xUp{to{opacity:1;transform:none}}
.xh .row{display:flex;flex-wrap:wrap;align-items:flex-end;gap:28px 40px;margin-top:40px;opacity:0;animation:xUp .9s .55s cubic-bezier(.2,.7,.2,1) forwards}
.cd{display:flex;gap:10px}
.cd div{min-width:74px;padding:12px 10px 10px;border:1px solid rgba(226,190,104,.35);background:rgba(7,19,14,.45);backdrop-filter:blur(6px);text-align:center}
.cd b{display:block;font-family:var(--display);font-weight:400;font-size:40px;line-height:1;color:var(--cream);font-variant-numeric:tabular-nums}
.cd small{font-size:10.5px;letter-spacing:.22em;text-transform:uppercase;color:var(--soft)}
.cd-l{font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);margin-bottom:10px}
.gb{display:inline-flex;align-items:center;gap:10px;padding:17px 28px;background:var(--gold);color:#0E2419!important;text-decoration:none;font-size:12.5px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;border:1px solid var(--gold);transition:transform .25s,background .25s,box-shadow .25s;box-shadow:0 10px 40px -12px rgba(226,190,104,.7)}
.gb:hover{transform:translateY(-2px);background:var(--gold2)}
.gb.ln{background:transparent;color:var(--cream)!important;border-color:rgba(246,238,220,.35);box-shadow:none}
.gb.ln:hover{border-color:var(--cream);background:rgba(246,238,220,.06)}
.orn{position:absolute;top:0;right:clamp(10px,7vw,120px);display:flex;gap:clamp(18px,3vw,46px);z-index:0;pointer-events:none}
.orn span{position:relative;display:block;width:2px;background:linear-gradient(rgba(226,190,104,.0),rgba(226,190,104,.6));transform-origin:top center;animation:sw 5s ease-in-out infinite}
.orn span:after{content:"";position:absolute;left:50%;bottom:-1px;transform:translate(-50%,100%);width:var(--s);height:var(--s);border-radius:50%;background:radial-gradient(circle at 32% 30%,rgba(255,255,255,.75),var(--c) 30%,rgba(0,0,0,.45) 100%);box-shadow:0 0 40px -4px var(--c)}
.orn span:before{content:"";position:absolute;left:50%;bottom:-2px;transform:translate(-50%,0);width:10px;height:7px;background:var(--gold);border-radius:2px}
.orn span:nth-child(1){height:150px;--s:64px;--c:#B8403A;animation-delay:-1s}
.orn span:nth-child(2){height:260px;--s:92px;--c:#E2BE68;animation-duration:6s}
.orn span:nth-child(3){height:110px;--s:52px;--c:#3E6BD6;animation-delay:-2.5s}
.orn span:nth-child(4){height:200px;--s:72px;--c:#22A88A;animation-delay:-.4s;animation-duration:5.6s}
@keyframes sw{0%,100%{transform:rotate(3deg)}50%{transform:rotate(-3deg)}}
@media (max-width:860px){.orn{opacity:.35;right:-20px}.orn span:nth-child(n+3){display:none}}
/* stats */
.xs{border-top:1px solid rgba(226,190,104,.18);border-bottom:1px solid rgba(226,190,104,.18);background:#0A1912}
.xs .wrap{display:grid;grid-template-columns:repeat(4,1fr)}
.xs div{padding:28px 18px 26px 0}
.xs b{display:block;font-family:var(--display);font-weight:400;font-size:clamp(34px,4vw,52px);line-height:1;color:var(--gold)}
.xs small{font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--soft)}
@media (max-width:760px){.xs .wrap{grid-template-columns:1fr 1fr}}
/* tabs */
.xe{position:relative;padding-block:clamp(72px,9vw,128px);background:var(--bg,#0B1734);transition:background .6s ease}
.xe:before{content:"";position:absolute;inset:-20% -10% auto auto;width:70vw;height:70vw;max-width:900px;max-height:900px;border-radius:50%;background:radial-gradient(circle,var(--glow,#3E6BD6) 0,transparent 62%);opacity:.22;filter:blur(10px);transition:background .6s;pointer-events:none}
.xt{position:sticky;top:64px;z-index:5;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin:30px 0 clamp(36px,4vw,56px);padding:8px;background:rgba(5,10,8,.55);backdrop-filter:blur(14px);border:1px solid rgba(255,255,255,.08);border-radius:16px}
.xt button{all:unset;cursor:pointer;display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:11px;color:#CFC8B6;transition:background .3s,color .3s;position:relative;min-width:0}
.xt button:hover{background:rgba(255,255,255,.05)}
.xt button[aria-selected=true]{background:var(--tac);color:var(--tink)}
.xt button:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
.xt .lg{flex:none;width:34px;height:34px;border-radius:9px;overflow:hidden;display:grid;place-items:center;background:rgba(255,255,255,.1);font-family:var(--display);font-size:18px}
.xt .lg img{width:100%;height:100%;object-fit:cover}
.xt .tx{min-width:0}
.xt b{display:block;font-size:13px;letter-spacing:.16em;text-transform:uppercase;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.xt small{display:block;font-size:12px;opacity:.8;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
@media (max-width:760px){.xt{grid-template-columns:1fr 1fr;position:relative;top:auto}.xt button{padding:10px;gap:10px}.xt .lg{width:30px;height:30px}.xt b{font-size:12px;letter-spacing:.12em}.xt small{font-size:11px}}
.xpn{color:var(--soft)}
.xpn[hidden]{display:none}
.xpn.on{animation:pIn .55s cubic-bezier(.2,.7,.2,1)}
@keyframes pIn{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
.xp-top{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(28px,5vw,72px);align-items:start}
@media (max-width:900px){.xp-top{grid-template-columns:1fr}}
.xp-kind{display:inline-flex;gap:8px;align-items:center;font-size:11.5px;letter-spacing:.22em;text-transform:uppercase;color:var(--ac);border:1px solid color-mix(in srgb,var(--ac) 55%,transparent);padding:6px 12px;border-radius:99px}
.xp-kind .ic{width:15px;height:15px}
.xpn h3{font-family:var(--display);font-weight:400;font-size:clamp(34px,4.2vw,58px);line-height:1;color:#fff;margin:18px 0 0}
.xp-rate{display:flex;align-items:flex-end;gap:16px;margin:26px 0 8px}
.xp-rate b{font-family:var(--display);font-weight:400;font-size:clamp(88px,11vw,156px);line-height:.8;color:var(--ac);letter-spacing:-.02em;text-shadow:0 0 60px color-mix(in srgb,var(--ac) 40%,transparent)}
.xp-rate span{font-size:15px;line-height:1.4;color:var(--soft);padding-bottom:8px}
.xp-line{font-weight:300;font-size:17px;max-width:52ch;margin:16px 0 0;color:#E8E2D3}
.xp-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.xp-chips span{font-size:12.5px;letter-spacing:.04em;background:var(--card);padding:7px 12px;border-radius:8px;color:#E8E2D3}
.xp-acts{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}
.xp-acts a{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:0 24px;font-size:12.5px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;text-decoration:none;border-radius:8px;transition:transform .2s,filter .2s}
.xp-acts a:hover{transform:translateY(-2px);filter:brightness(1.08)}
.xp-acts .p{background:var(--ac);color:var(--aci)!important;box-shadow:0 12px 40px -14px var(--ac)}
.xp-acts .s{border:1px solid rgba(255,255,255,.28);color:#fff!important}
/* calculator */
.xcalc{background:color-mix(in srgb,var(--card) 88%,#000);border:1px solid rgba(255,255,255,.08);border-radius:18px;padding:clamp(22px,2.6vw,30px);box-shadow:0 40px 80px -40px rgba(0,0,0,.7)}
.xcalc h4{margin:0 0 4px;font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:var(--ac);font-weight:600}
.xcalc p.n{margin:0 0 18px;font-size:13.5px;color:var(--soft)}
.xcalc label{display:flex;justify-content:space-between;align-items:baseline;font-size:13px;color:var(--soft);margin-top:14px}
.xcalc label output{font-family:var(--display);font-size:30px;color:#fff;font-variant-numeric:tabular-nums}
.xcalc input[type=range]{-webkit-appearance:none;appearance:none;width:100%;height:6px;border-radius:99px;margin:12px 0 4px;background:linear-gradient(90deg,var(--ac) var(--f,10%),rgba(255,255,255,.14) var(--f,10%));outline:none}
.xcalc input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:24px;height:24px;border-radius:50%;background:#fff;border:5px solid var(--ac);cursor:grab;box-shadow:0 0 0 6px color-mix(in srgb,var(--ac) 25%,transparent)}
.xcalc input[type=range]::-moz-range-thumb{width:16px;height:16px;border-radius:50%;background:#fff;border:5px solid var(--ac);cursor:grab}
.xcalc .chk{display:flex;gap:10px;align-items:center;justify-content:flex-start;font-size:13.5px;color:#E8E2D3;margin-top:16px;cursor:pointer}
.xcalc .chk input{accent-color:var(--ac);width:16px;height:16px}
.xcalc .xres{margin-top:18px;border-top:1px solid rgba(255,255,255,.1)}
.xcalc .xres div{display:flex;justify-content:space-between;gap:12px;padding:11px 0;border-bottom:1px solid rgba(255,255,255,.07);font-size:14.5px}
.xcalc .xres div span{color:var(--soft)}
.xcalc .xres div b{color:#fff;font-weight:500;text-align:right}
.xcalc .xtot{display:flex;justify-content:space-between;align-items:baseline;margin-top:16px}
.xcalc .xtot span{font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--ac)}
.xcalc .xtot b{font-family:var(--display);font-weight:400;font-size:44px;color:#fff;font-variant-numeric:tabular-nums}
.xcalc .fine{font-size:11.5px;color:var(--soft);margin-top:10px;opacity:.85}
/* mechanic blocks */
.xm-blk{margin-top:clamp(48px,6vw,80px)}
.xm-blk>h4{font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:var(--ac);margin:0 0 18px;font-weight:600}
.xlad{display:grid;grid-template-columns:repeat(var(--n,3),minmax(0,1fr));gap:14px;position:relative}
.xlad:before{content:"";position:absolute;left:0;right:0;top:44px;height:2px;background:rgba(255,255,255,.1)}
.xlad:after{content:"";position:absolute;left:0;top:44px;height:2px;width:var(--lp,0%);background:var(--ac);box-shadow:0 0 18px var(--ac);transition:width .5s cubic-bezier(.2,.7,.2,1)}
@media (max-width:700px){.xlad{grid-template-columns:1fr}.xlad:before,.xlad:after{display:none}}
.xstep{position:relative;z-index:1;background:var(--card);border:1px solid rgba(255,255,255,.07);border-radius:16px;padding:20px;transition:transform .4s,border-color .4s,box-shadow .4s}
.xstep .bub{width:56px;height:56px;border-radius:50%;display:grid;place-items:center;background:var(--bg);border:2px solid rgba(255,255,255,.15);color:var(--soft);margin-top:-2px;transition:all .4s}
.xstep .bub .ic{width:26px;height:26px}
.xstep.hit{border-color:color-mix(in srgb,var(--ac) 60%,transparent);transform:translateY(-4px);box-shadow:0 20px 50px -24px var(--ac)}
.xstep.hit .bub{background:var(--ac);color:var(--aci);border-color:var(--ac);box-shadow:0 0 0 6px color-mix(in srgb,var(--ac) 22%,transparent)}
.xstep small{display:block;margin-top:16px;font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:var(--ac)}
.xstep b{display:block;font-family:var(--display);font-weight:400;font-size:26px;line-height:1.1;color:#fff;margin-top:6px}
.xstep span{display:block;font-size:13.5px;color:var(--soft);margin-top:6px}
.xpod{display:grid;grid-template-columns:1fr 1.1fr 1fr;align-items:end;gap:12px;max-width:760px}
.xpod div{display:flex;flex-direction:column;align-items:center;gap:10px}
.xpod .bar{width:100%;border-radius:14px 14px 0 0;background:linear-gradient(180deg,var(--ac),color-mix(in srgb,var(--ac) 30%,var(--card)));height:0;transition:height 1.1s cubic-bezier(.2,.7,.2,1);display:flex;align-items:flex-start;justify-content:center;padding-top:14px;font-family:var(--display);font-size:44px;color:var(--aci)}
.xpod.in .p1 .bar{height:230px}.xpod.in .p2 .bar{height:170px;transition-delay:.15s}.xpod.in .p3 .bar{height:130px;transition-delay:.3s}
.xpod b{font-family:var(--display);font-weight:400;font-size:clamp(24px,3vw,34px);color:#fff}
.xpod small{font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--soft)}
.xbrest{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.xbrest span{background:var(--card);border-radius:8px;padding:8px 12px;font-size:13.5px;color:#E8E2D3}
.xcal{display:grid;grid-template-columns:repeat(16,minmax(0,1fr));gap:8px;max-width:900px}
@media (max-width:700px){.xcal{grid-template-columns:repeat(8,minmax(0,1fr))}}
.xcal i{aspect-ratio:1;border-radius:8px;background:var(--card);border:1px solid rgba(255,255,255,.06);display:grid;place-items:center;font-style:normal;font-size:12px;color:var(--soft);transition:background .35s,color .35s,transform .35s;transition-delay:calc(var(--d)*12ms)}
.xcal i.on{background:color-mix(in srgb,var(--ac) 55%,var(--card));color:#fff}
.xcal i.m{border-color:var(--ac);color:var(--ac);font-weight:600}
.xcal i.m.on{background:var(--ac);color:var(--aci);transform:scale(1.08)}
.xfast{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
@media (max-width:700px){.xfast{grid-template-columns:1fr}}
.xfast>div{background:var(--card);border-radius:16px;padding:24px;border:1px solid rgba(255,255,255,.07);display:flex;gap:18px;align-items:flex-start}
.xfast .ic{flex:none;width:44px;height:44px;padding:10px;border-radius:12px;background:color-mix(in srgb,var(--ac) 18%,transparent);color:var(--ac)}
.xfast b{display:block;font-family:var(--display);font-weight:400;font-size:28px;color:#fff;line-height:1.1}
.xfast span{display:block;margin-top:6px;font-size:14px;color:var(--soft)}
.xtiers{width:100%;max-width:640px;border-collapse:collapse;font-size:14.5px}
.xtiers th,.xtiers td{padding:11px 0;border-bottom:1px solid rgba(255,255,255,.08);text-align:left;font-weight:300}
.xtiers td{text-align:right;color:#fff;font-weight:400;font-variant-numeric:tabular-nums}
.xtiers tr.mx td{color:var(--ac);font-weight:600}
/* club */
.xc{position:relative;padding-block:clamp(80px,10vw,150px);background:radial-gradient(90% 120% at 20% 100%,#3A2C10 0,#120D05 55%,#07130E 100%);overflow:hidden}
.xc .in{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:clamp(32px,6vw,90px);align-items:center}
@media (max-width:900px){.xc .in{grid-template-columns:1fr}}
.xc .num{font-family:var(--display);font-size:clamp(120px,19vw,280px);line-height:.8;letter-spacing:-.03em;background:linear-gradient(100deg,#B8892F 0,#F6E2A6 40%,#C99A3B 60%,#F6E2A6 80%);background-size:250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:shine 6s linear infinite}
.xc .num small{font-size:.32em;letter-spacing:0}
@keyframes shine{to{background-position:-250% 0}}
.xc .or{display:grid;grid-template-columns:1fr auto 1fr;gap:14px;align-items:stretch}
.xc .pz{border:1px solid rgba(226,190,104,.35);background:rgba(10,8,4,.5);padding:26px 22px;display:flex;flex-direction:column;gap:8px;border-radius:16px;transition:transform .3s}
.xc .pz:hover{transform:translateY(-4px)}
.xc .pz .ic{width:38px;height:38px;color:var(--gold)}
.xc .pz b{font-family:var(--display);font-weight:400;font-size:clamp(28px,3vw,40px);color:var(--cream);line-height:1}
.xc .pz small{font-size:13px;color:var(--soft)}
.xc .orx{align-self:center;font-family:var(--display);font-style:italic;font-size:26px;color:var(--gold)}
.xc ul{margin:24px 0 0;padding:0;list-style:none;display:grid;gap:10px}
.xc li{display:flex;gap:10px;font-weight:300;color:#E8E2D3}
.xc li:before{content:"";flex:none;width:7px;height:7px;margin-top:9px;background:var(--gold);transform:rotate(45deg)}
/* steps + rules */
.xw{padding-block:clamp(72px,9vw,120px);background:#0A1912}
.xw .g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:36px}
@media (max-width:760px){.xw .g{grid-template-columns:1fr}}
.xw .g div{border:1px solid rgba(226,190,104,.18);border-radius:16px;padding:26px;background:rgba(255,255,255,.02)}
.xw .g b{font-family:var(--display);font-weight:400;font-size:48px;color:var(--gold);line-height:1}
.xw .g h3{margin:16px 0 6px;font-size:18px;font-weight:500;color:var(--cream)}
.xw .g p{margin:0;font-weight:300;color:var(--soft)}
.xw .g a{text-decoration:underline;text-underline-offset:3px}
.xr{padding-block:clamp(64px,8vw,104px);background:var(--night)}
.xr details{border-top:1px solid rgba(255,255,255,.1);max-width:860px}
.xr details:last-of-type{border-bottom:1px solid rgba(255,255,255,.1)}
.xr summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:16px;padding:18px 0;font-size:16.5px;color:var(--cream)}
.xr summary::-webkit-details-marker{display:none}
.xr summary:after{content:"+";font-size:22px;line-height:1;color:var(--gold);transition:transform .3s}
.xr details[open] summary:after{transform:rotate(45deg)}
.xr details p{margin:0 0 18px;font-weight:300;line-height:1.75;color:var(--soft);max-width:74ch}
.xr details a{text-decoration:underline;text-underline-offset:3px}
.xr .fine{margin-top:26px;font-size:13px;color:var(--soft);max-width:74ch}
/* reveal */
.rv{opacity:0;transform:translateY(26px);transition:opacity .8s cubic-bezier(.2,.7,.2,1),transform .8s cubic-bezier(.2,.7,.2,1)}
.rv.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.xm *,.xm *:before,.xm *:after{animation:none!important;transition:none!important}.xh h1 span,.xh .lede,.xh .row,.rv{opacity:1;transform:none}}
"""

PAGE_JS = r"""
(function(){
var X=window.__XM||{};var RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* snow */
var cv=document.querySelector('.xh canvas');
if(cv&&!RM){var c=cv.getContext('2d'),W,H,F=[],dpr=Math.min(2,devicePixelRatio||1);
 function rs(){W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;c.setTransform(dpr,0,0,dpr,0,0);}
 rs();addEventListener('resize',rs);
 for(var i=0;i<Math.min(140,Math.round(W/9));i++)F.push({x:Math.random()*W,y:Math.random()*H,r:Math.random()*2.2+.6,s:Math.random()*.6+.25,w:Math.random()*6.28});
 var vis=true;new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe(cv);
 (function tick(){if(vis){c.clearRect(0,0,W,H);c.fillStyle='rgba(255,255,255,.85)';F.forEach(function(f){f.y+=f.s;f.w+=.012;f.x+=Math.sin(f.w)*.35;if(f.y>H+4){f.y=-4;f.x=Math.random()*W;}c.globalAlpha=Math.min(1,f.r/2.4);c.beginPath();c.arc(f.x,f.y,f.r,0,6.283);c.fill();});}requestAnimationFrame(tick);})();}
/* countdown */
var cd=document.getElementById('cd'),cl=document.getElementById('cdL');
function pad(n){return (n<10?'0':'')+n}
function cdt(){var now=Date.now(),s=Date.parse(X.start),e=Date.parse(X.end),t,lab;
 if(now<s){t=s-now;lab='Starts in';}else if(now<e){t=e-now;lab='Ends in';}else{t=0;lab='Event ended';}
 var d=Math.floor(t/864e5),h=Math.floor(t%864e5/36e5),m=Math.floor(t%36e5/6e4),sc=Math.floor(t%6e4/1e3);
 if(cl)cl.textContent=lab;if(cd)cd.innerHTML=[[d,'days'],[pad(h),'hrs'],[pad(m),'min'],[pad(sc),'sec']].map(function(a){return '<div><b>'+a[0]+'</b><small>'+a[1]+'</small></div>'}).join('');}
cdt();setInterval(cdt,1000);
/* reveal + count-up */
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;e.target.classList.add('in');io.unobserve(e.target);
 if(e.target.dataset.count!==undefined)countUp(e.target);});},{threshold:.18});
document.querySelectorAll('.rv,[data-count],.xpod').forEach(function(el){io.observe(el)});
function countUp(el){var to=+el.dataset.count,pre=el.dataset.pre||'',t0=null;if(RM){el.textContent=pre+to.toLocaleString('en-US');return;}
 (function f(ts){if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/1400),v=Math.round(to*(1-Math.pow(1-p,3)));el.textContent=pre+v.toLocaleString('en-US');if(p<1)requestAnimationFrame(f);})(performance.now());}
/* tabs */
var sec=document.getElementById('events'),tabs=[].slice.call(document.querySelectorAll('.xt button')),pans=[].slice.call(document.querySelectorAll('.xpn'));
function sel(slug,push){var v=X.v[slug];if(!v)return;tabs.forEach(function(b){var on=b.dataset.s===slug;b.setAttribute('aria-selected',on);b.tabIndex=on?0:-1;});
 pans.forEach(function(p){var on=p.id==='p-'+slug;p.hidden=!on;p.classList.toggle('on',on);});
 ['bg','card','ac','aci','glow'].forEach(function(k){sec.style.setProperty('--'+k,v.t[k]);});
 if(push&&history.replaceState)history.replaceState(null,'','#'+slug);calc(slug);}
tabs.forEach(function(b,i){b.addEventListener('click',function(){sel(b.dataset.s,true);});
 b.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!d)return;var n=tabs[(i+d+tabs.length)%tabs.length];n.focus();sel(n.dataset.s,true);});});
/* calculator */
function fmt(n){return n.toLocaleString('en-US')}
function calc(slug){var v=X.v[slug],p=document.getElementById('p-'+slug);if(!p)return;
 var r=p.querySelector('input[name=vol]'),M=+r.value,dEl=p.querySelector('input[name=days]'),D=dEl?+dEl.value:0,nw=p.querySelector('input[name=new]').checked;
 r.style.setProperty('--f',(M/+r.max*100)+'%');if(dEl)dEl.style.setProperty('--f',(D/+dEl.max*100)+'%');
 p.querySelector('output[for=vol]').textContent=M+'M';if(dEl)p.querySelector('output[for=days]').textContent=D;
 var bonus=M>=v.min?Math.min(X.cap,M*v.per):0,rows=[],usd=bonus;
 rows.push(['Volume bonus',M<v.min?'from '+v.min+'M':fmt(bonus)+' USDT']);
 (v.gifts||[]).forEach(function(g){if(M>=g[0]){rows.push([g[0]+'M gift',g[1]+' or '+fmt(g[3])+' USDT']);usd+=g[3];}});
 if(v.fast&&nw){rows.push(['Fast start ('+v.fast.vol+'M in '+v.fast.days+' days)','+'+fmt(v.fast.usdt)+' USDT if reached']);}
 (v.streak||[]).forEach(function(s){if(D>=s[0]){rows.push([s[0]+'-day streak',s[1]+(s[2]?' or '+fmt(s[3])+' USDT':'')]);usd+=s[3];}});
 if(v.board&&M>=v.bmin)rows.push(['Leaderboard','in the race for up to '+fmt(v.board)+' USDT']);
 if(nw&&M>=X.club.volume){rows.push([X.club.volume+'M Club',X.club.gift+' or '+fmt(X.club.usdt)+' USDT']);usd+=X.club.usdt;}
 p.querySelector('.xres').innerHTML=rows.map(function(x){return '<div><span>'+x[0]+'</span><b>'+x[1]+'</b></div>'}).join('');
 p.querySelector('.xtot b').textContent='≈ '+fmt(usd);
 // ladder / calendar light-up
 var lad=p.querySelector('.xlad');if(lad){var st=[].slice.call(lad.querySelectorAll('.xstep')),hit=0;st.forEach(function(s){var on=s.dataset.d?D>=+s.dataset.d:M>=+s.dataset.v;s.classList.toggle('hit',on);if(on)hit++;});lad.style.setProperty('--lp',(hit/st.length*100)+'%');}
 var cal=p.querySelector('.xcal');if(cal)[].slice.call(cal.children).forEach(function(i,k){i.classList.toggle('on',k<D);});}
pans.forEach(function(p){p.querySelectorAll('input').forEach(function(i){i.addEventListener('input',function(){calc(p.id.slice(2));});});});
var h=(location.hash||'').slice(1);sel(X.v[h]?h:tabs[0].dataset.s,false);
if(X.v[h]){setTimeout(function(){sec.scrollIntoView({behavior:RM?'auto':'smooth'});},300);}
addEventListener('hashchange',function(){var s=location.hash.slice(1);if(X.v[s]){sel(s,false);sec.scrollIntoView({behavior:RM?'auto':'smooth'});}});
document.querySelectorAll('a[data-tab]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();sel(a.dataset.tab,true);sec.scrollIntoView({behavior:RM?'auto':'smooth'});});});
})();
"""


def _cta(v, tg_dm):
    if v["ref"]:
        return v["ref"], f"Open {v['name']} account"
    return f"{tg_dm}?text=" + "Hi%2C%20please%20send%20me%20the%20" + v["name"] + "%20sign-up%20link%20for%20the%20XMAS%20event", f"Get the {v['name']} link"


def _mechanic(v, esc):
    if v.get("board"):
        b = {r: p for r, p in v["board"]}
        a, z, each = v["board_rest"]
        return f"""<div class="xm-blk rv"><h4>Holiday leaderboard · top {z} by event volume</h4>
  <div class="xpod"><div class="p2"><b>{b[2]:,} USDT</b><small>2nd place</small><span class="bar">2</span></div>
  <div class="p1"><b>{b[1]:,} USDT</b><small>1st place</small><span class="bar">1</span></div>
  <div class="p3"><b>{b[3]:,} USDT</b><small>3rd place</small><span class="bar">3</span></div></div>
  <div class="xbrest">{''.join(f'<span>{n}th · {each:,} USDT</span>' for n in range(a, z + 1))}</div>
  <p class="sub" style="margin-top:18px">Ranked by Crypfine futures volume over the whole event. You need at least {v['board_min']}M to place. Ties go to whoever reached the volume first. Leaderboard prizes are paid on top of the volume bonus.</p></div>"""
    if v.get("streak"):
        marks = {d: (lab, ic) for d, lab, ic, _ in v["streak"]}
        cells = "".join(f'<i class="{"m" if d in marks else ""}" style="--d:{d}">{d}</i>' for d in range(1, 32))
        steps = "".join(f'<div class="xstep" data-d="{d}"><span class="bub">{icon(ic or "usdt")}</span><small>{d} trading days</small><b>{esc(lab)}</b><span>{"or " + format(usd, ",") + " USDT" if ic else "paid in USDT"}</span></div>'
                        for d, lab, ic, usd in v["streak"])
        return f"""<div class="xm-blk rv"><h4>Advent streak · trade at least {v['streak_vol']}M USDT on a day and it counts</h4>
  <div class="xcal">{cells}</div>
  <div class="xlad" style="--n:{len(v['streak'])};margin-top:26px">{steps}</div>
  <p class="sub" style="margin-top:18px">Days are counted in UTC and do not need to be in a row. Each reward is paid once, and reaching a higher one also pays the lower ones. Move the days slider in the calculator to see it light up.</p></div>"""
    out = ""
    if v.get("fast"):
        f = v["fast"]
        g = v["gifts"][0]
        out += f"""<div class="xm-blk rv"><h4>Two extras on {esc(v['name'])}</h4><div class="xfast">
  <div>{icon('bolt')}<div><b>+{f['usdt']} USDT fast start</b><span>New accounts that trade {f['vol']}M within {f['days']} days of opening.</span></div></div>
  <div>{icon(g[2])}<div><b>{esc(g[1])} at {g[0]}M</b><span>Or take {g[3]:,} USDT instead. Shipped where we can deliver.</span></div></div></div></div>"""
        return out
    if v.get("gifts"):
        steps = "".join(f'<div class="xstep" data-v="{m}"><span class="bub">{icon(ic)}</span><small>{m}M volume</small><b>{esc(n)}</b><span>or {usd:,} USDT</span></div>'
                        for m, n, ic, usd in v["gifts"])
        return f"""<div class="xm-blk rv"><h4>Gift ladder · unlock each step once</h4><div class="xlad" style="--n:{len(v['gifts'])}">{steps}</div>
  <p class="sub" style="margin-top:18px">Reaching a higher step also gives you the lower ones. Every gift can be taken as USDT instead, and we ship gifts only where we can deliver them. Drag the volume slider to watch the ladder light up.</p></div>"""
    return out


def _panel(v, i, S, pre, tg_dm, esc, logo):
    bg, card, ac, aci, soft, glow = THEMES[v["theme"]]
    href, lab = _cta(v, tg_dm)
    reg = f"{tg_dm}?text=XMAS%20{v['name']}%20UID%3A%20"
    rows = "".join(f'<tr class="{"mx" if pay >= S["cap"] else ""}"><th>{m}M USDT traded</th><td>{pay:,} USDT{" · max" if pay >= S["cap"] else ""}</td></tr>' for m, pay in tiers(v))
    kind_ic = {"Volume Ladder": "bolt", "Leaderboard": "trophy", "Gift Ladder": "gift", "Advent Streak": "gift"}[v["kind"]]
    days = ""
    if v.get("streak"):
        days = '<label>Trading days with 1M+ <output for="days">10</output></label><input type="range" name="days" min="0" max="31" value="10" aria-label="Trading days">'
    start_vol = 60 if v.get("gifts") and not v.get("fast") else 30
    return f"""<div class="xpn" id="p-{v['slug']}" role="tabpanel" aria-labelledby="t-{v['slug']}" style="--bg:{bg};--card:{card};--ac:{ac};--aci:{aci};--soft:{soft}"{' hidden' if i else ''}>
 <div class="xp-top">
  <div>
   <span class="xp-kind">{icon(kind_ic)}{esc(v['name'])} · {esc(v['kind'])}</span>
   <h3>{esc(v['title'])}</h3>
   <div class="xp-rate"><b>${v['per']}</b><span>for every 1M USDT<br>of futures volume</span></div>
   <p class="xp-line">{esc(v['line'])}</p>
   <div class="xp-chips"><span>Starts at {v['min']}M</span><span>Up to {S['cap']:,} USDT at {cap_at(v)}M</span><span>On top of your fee rebate</span></div>
   <div class="xp-acts"><a class="p" href="{esc(href)}" target="_blank" rel="sponsored noopener" data-place="xmas_{v['slug']}">{esc(lab)} →</a><a class="s" href="{reg}" target="_blank" rel="noopener">Send XMAS + UID</a></div>
  </div>
  <div class="xcalc" role="group" aria-label="{esc(v['name'])} reward calculator">
   <h4>Reward calculator</h4><p class="n">Drag to your expected volume this month.</p>
   <label>Futures volume <output for="vol">{start_vol}M</output></label>
   <input type="range" name="vol" min="0" max="300" step="1" value="{start_vol}" aria-label="Futures volume in millions of USDT">
   {days}
   <label class="chk"><input type="checkbox" name="new" checked> New account opened through Perpline</label>
   <div class="xres"></div>
   <div class="xtot"><span>Estimated value</span><b>≈ 0</b></div>
   <p class="fine">USDT value, gifts at their USDT option. Your weekly fee rebate comes on top. An estimate, not a promise of volume or profit.</p>
  </div>
 </div>
 {_mechanic(v, esc)}
 <div class="xm-blk rv"><h4>Volume bonus table</h4><table class="xtiers">{rows}</table></div>
</div>"""


def build_season_page(head, header, footer, esc, common_js, config, tg_dm, fab, logo):
    S = SEASON
    pre = config["domain"] + "/"
    club = S["club"]
    best = max(v["per"] for v in S["venues"])
    names = ", ".join(v["name"] for v in S["venues"][:-1]) + " and " + S["venues"][-1]["name"]
    tabs, panels, jsv = [], [], {}
    for i, v in enumerate(S["venues"]):
        bg, card, ac, aci, soft, glow = THEMES[v["theme"]]
        lg = logo(dict(slug=v["slug"], name=v["name"]), pre, "lgi") or ""
        lg_html = lg.replace('<span class="lgi">', '').replace('</span>', '') if lg else esc(v["name"][:1])
        tabs.append(f'<button type="button" role="tab" id="t-{v["slug"]}" data-s="{v["slug"]}" aria-controls="p-{v["slug"]}" aria-selected="{"true" if not i else "false"}" style="--tac:{ac};--tink:{aci}"><span class="lg">{lg_html}</span><span class="tx"><b>{esc(v["name"])}</b><small>${v["per"]}/1M · {esc(v["kind"])}</small></span></button>')
        panels.append(_panel(v, i, S, pre, tg_dm, esc, logo))
        board_total = sum(p for _, p in v.get("board", [])) + ((v["board_rest"][1] - v["board_rest"][0] + 1) * v["board_rest"][2] if v.get("board") else 0)
        jsv[v["slug"]] = dict(per=v["per"], min=v["min"], gifts=[list(g) for g in v.get("gifts", [])] if not v.get("fast") else [list(g) for g in v["gifts"]],
                              fast=v.get("fast"), streak=[list(s) for s in v.get("streak", [])], board=board_total or None, bmin=v.get("board_min"),
                              t=dict(bg=bg, card=card, ac=ac, aci=aci, glow=glow))
    data = dict(start=S["start"], end=S["end"], cap=S["cap"], club=club, v=jsv)
    first = THEMES[S["venues"][0]["theme"]]
    gifts_all = sum(len(v.get("gifts", [])) + (1 if v.get("streak") else 0) for v in S["venues"]) + 1
    rules = [
        ("Who runs this", f"{config['brand']}. Every bonus and prize is paid by {config['brand']} from our partner commission. The event is not run, endorsed or funded by {names}."),
        ("Event period", S["period"] + "."),
        ("Who can join", f"Anyone 18 or over with a {names} account opened through a Perpline sign-up link, new or existing. "
         "Residents of the Republic of Korea, the United States and any place where that exchange does not serve users cannot take part."),
        ("How to join", f"Send <b>{S['tg_word']}</b>, the exchange name and your UID to <a href=\"{tg_dm}\" target=\"_blank\" rel=\"noopener\">@{esc(config['telegram_dm'])}</a> on Telegram before the event ends. "
         "If you already sent us your UID for rebates, just send XMAS and the exchange name. Volume from the whole event period counts once you are registered."),
        ("What counts as volume", "USDT-margined perpetual futures volume traded during the event period, as shown in the exchange's partner report to Perpline. "
         "Only full millions count (12.7M counts as 12M). Each exchange has its own starting point, shown in its tab."),
        ("Volume bonus", f"The USDT amount shown in each exchange's tab for every full 1,000,000 USDT, up to {S['cap']:,} USDT per person on each exchange, on top of your normal weekly fee rebate."),
        ("BTCC extras", "Fast start: accounts opened during the event that trade 10M USDT within 7 days of opening get 150 USDT. Gift: reaching 50M during the event earns AirPods Pro or 250 USDT."),
        ("Crypfine leaderboard", "The ten registered accounts with the most Crypfine futures volume over the event (minimum 20M) win 2,000, 1,000 and 500 USDT for the top three and 150 USDT each for 4th to 10th. Ties go to whoever reached the volume first."),
        ("Toobit gift ladder", "20M: Apple Watch SE or 250 USDT. 60M: iPad Air or 600 USDT. 150M: the latest iPhone Pro or 1,100 USDT. Each step once per person; reaching a higher step also gives the lower ones."),
        ("Deepcoin advent streak", "A day counts when you trade at least 1M USDT of Deepcoin futures in that UTC day. 7 days: 50 USDT. 15 days: 150 USDT. 25 days: Nintendo Switch 2 or 450 USDT. Days need not be in a row; each reward is paid once and higher steps include the lower ones."),
        (f"{club['volume']}M Club", f"Accounts opened through Perpline during the event period that reach {club['volume']},000,000 USDT of futures volume within {club['days']} days of opening receive "
         f"{club['usdt']:,} USDT or a {club['gift']} (13-inch, current base model), winner's choice, once per person on each exchange, on top of everything else."),
        ("Gifts and shipping", "Every gift can be taken as its USDT amount instead. We ship gifts only to countries we can deliver to, with the model and colour we can source; otherwise the prize is paid in USDT. Product names belong to their owners, who are not involved in this event."),
        ("Payout", f"Volume bonuses, streak and leaderboard prizes are paid in USDT {S['payout']}, to your exchange UID or a wallet you give us. Gifts ship within 30 days after the event, and {club['volume']}M Club prizes within 14 days after the volume is confirmed."),
        ("Fair play", "Wash trading, trading against your own or linked accounts, multiple accounts, or hedged positions opened only to build volume cancel every bonus. We may ask for proof, and our check of the partner report is final."),
        ("Taxes", "You are responsible for any tax on what you receive in your own country."),
        ("Changes", "If an exchange changes its partner terms we may change or end the event for that exchange. We will post it on this page first, and volume traded before the change keeps the rules that applied when it was traded."),
        ("Risk", "Leveraged futures can lose all of your margin quickly. A bonus is never a reason to trade more than you would anyway."),
    ]
    rules_html = "".join(f"<details><summary>{esc(k)}</summary><p>{v}</p></details>" for k, v in rules)
    body = f"""<!--BODY-->{header(pre)}<main class="xm">
<section class="xh"><canvas aria-hidden="true"></canvas><div class="orn" aria-hidden="true"><span></span><span></span><span></span><span></span></div><div class="wrap">
  <span class="k"><i></i>{esc(S['kicker'])} · {esc(S['period_short'])}</span>
  <h1><span>Trade through</span><span>the holidays.</span><span>Get paid twice.</span></h1>
  <p class="lede">Four exchanges, four different events. Your usual fee rebate, plus up to ${best} for every million USDT you trade, gifts to unwrap, a leaderboard, a streak and a {club['gift']} for the {club['volume']}M Club.</p>
  <div class="row"><div><div class="cd-l" id="cdL">Starts in</div><div class="cd" id="cd"></div></div>
  <div style="display:flex;gap:12px;flex-wrap:wrap"><a class="gb" href="#events">Pick your exchange</a><a class="gb ln" href="#club">The {club['volume']}M Club</a></div></div>
</div></section>
<section class="xs"><div class="wrap">
  <div><b data-count="4">4</b><small>exchanges, 4 events</small></div>
  <div><b data-count="{best}" data-pre="$">${best}</b><small>top rate per 1M USDT</small></div>
  <div><b data-count="{S['cap'] * len(S['venues'])}">{S['cap'] * len(S['venues']):,}</b><small>USDT volume bonus, all four</small></div>
  <div><b data-count="{gifts_all}">{gifts_all}</b><small>gifts & prize steps</small></div>
</div></section>
<section class="xe" id="events" style="--bg:{first[0]};--card:{first[1]};--ac:{first[2]};--aci:{first[3]};--glow:{first[5]}"><div class="wrap">
  <span class="k rv"><i></i>One exchange, one event</span>
  <h2 class="rv">Four ways to <em>get paid</em> this holiday.</h2>
  <p class="sub rv">Pick a tab. Each exchange has its own rate, starting point and extra prize. Trade on one or all four; each has its own {S['cap']:,} USDT bonus limit.</p>
  <div class="xt" role="tablist" aria-label="Exchanges">{''.join(tabs)}</div>
  {''.join(panels)}
</div></section>
<section class="xc" id="club"><div class="wrap in">
  <div class="rv"><span class="k"><i></i>New accounts only · all four exchanges</span>
    <p class="num">{club['volume']}<small>M</small></p>
    <h2>The {club['volume']}M Club.</h2>
    <p class="sub">Open a new account through Perpline on any of the four exchanges during the event. Reach {club['volume']}M USDT of futures volume within {club['days']} days and pick your prize, on top of everything else.</p></div>
  <div class="rv"><div class="or"><div class="pz">{icon('usdt')}<small>Option one</small><b>{club['usdt']:,} USDT</b><small>sent to your UID or wallet</small></div><span class="orx">or</span><div class="pz">{icon('laptop')}<small>Option two</small><b>{club['gift']}</b><small>13-inch, shipped to you</small></div></div>
    <ul><li>Once per person on each exchange, so up to four</li><li>Stacks with the volume bonus, gifts and your fee rebate</li><li>Register your UID with XMAS so we can track it</li></ul></div>
</div></section>
<section class="xw"><div class="wrap">
  <span class="k rv"><i></i>How it works</span><h2 class="rv">Three steps.</h2>
  <div class="g">
    <div class="rv"><b>01</b><h3>Open an account</h3><p>Use the button in the exchange's tab. Already signed up through Perpline? Skip this.</p></div>
    <div class="rv"><b>02</b><h3>Send XMAS and your UID</h3><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{esc(config['telegram_dm'])}</a> on Telegram with XMAS, the exchange and your UID.</p></div>
    <div class="rv"><b>03</b><h3>Trade and get paid</h3><p>Bonuses are paid in USDT {S['payout']}. Your weekly rebate keeps coming as usual.</p></div>
  </div>
</div></section>
<section class="xr" id="rules"><div class="wrap">
  <span class="k"><i></i>The fine print</span><h2>Event rules</h2>
  {rules_html}
  <p class="fine">We run one trading event a month. Join <a href="{config['telegram_group_url']}" target="_blank" rel="noopener">{esc(config['telegram_group_name'])}</a> on Telegram to hear about the next one first. Event ID {S['id']}.</p>
</div></section>
</main>{footer(pre)}{fab}<script>{common_js}btcPill();</script><script>window.__XM={json.dumps(data, separators=(',', ':'))};{PAGE_JS}</script>"""
    title = f"{S['name']}: 4 exchanges, 4 events, up to {S['cap']:,} USDT each | {config['brand']}"
    desc = f"Christmas trading events on Perpline: up to ${best} per 1M USDT of futures volume on {names}, plus gifts, a leaderboard, a streak and a MacBook Air for the 300M Club."
    return head(title, desc, pre + S["path"]) + f"<style>{CSS}</style>" + body


def season_js(config, tg_dm, logo_src):
    """Self-contained banner + top bar + popup. Runs only on English Perpline pages, only between start and end."""
    S = SEASON
    data = dict(id=S["id"], start=S.get("show_from", S["start"]), end=S["end"], url=config["domain"] + "/" + S["path"], cap=S["cap"],
                short=S["period_short"], club=S["club"],
                v=[dict(s=v["slug"], k=v["kind"], n=v["name"], p=v["per"], m=v["min"], c=THEMES[v["theme"]][2], bg=THEMES[v["theme"]][0], img=logo_src(v)) for v in S["venues"]])
    from cups import CUPS, top, series_total  # 1월 컵 시리즈 배너·팝업
    data["cups"] = [dict(s=c["slug"], n=c["ex"], t=c["tag"], u=config["domain"] + "/" + c["path"], c=c["a"], p=top(c)[2], m=top(c)[1], img=logo_src(dict(slug=c["slug"], name=c["ex"]))) for c in CUPS]
    data["ctot"] = series_total()
    data["curl"] = config["domain"] + "/cups/"
    return "/* Perpline monthly event — banner, top bar, popup. Generated by src/season_event.py; edit there. */\n(function(){var D=" + json.dumps(data, separators=(",", ":")) + ";" + r"""
if(window.__plSeasonRun)return;window.__plSeasonRun=1;
var now=Date.now(),pv=/[?&]season_preview=1/.test(location.search);
if(!pv&&(now<Date.parse(D.start)||now>Date.parse(D.end)))return;
if(/^ko/i.test(document.documentElement.lang)||/\/ko(\/|$)/.test(location.pathname))return;
window.__plSeason=1;
var onPage=location.pathname.indexOf('/xmas')>-1,onCup=/\/cups?\//.test(location.pathname);
function ls(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v);}catch(e){return null;}}
function h(s){var d=document.createElement('div');d.innerHTML=s.trim();return d.firstChild;}
var best=Math.max.apply(null,D.v.map(function(x){return x.p}));
var css='.pls,.pls *{box-sizing:border-box}.pls{font-family:"Jost","Futura",system-ui,sans-serif;-webkit-font-smoothing:antialiased;--pine:#10291F;--gold:#D9B45A;--cream:#F6EEDC}.pls a{text-decoration:none}'
+'.pls-bar{position:relative;z-index:19;background:var(--pine);color:var(--cream);font-size:13.5px;letter-spacing:.02em}.pls-bar .in{max-width:1180px;margin:0 auto;padding:10px 48px 10px 20px;display:flex;align-items:center;justify-content:center;gap:14px;flex-wrap:wrap;text-align:center}'
+'.pls-bar b{color:var(--gold);font-weight:600}.pls-bar a.go{color:var(--pine);background:var(--gold);padding:5px 12px;border-radius:99px;font-size:11.5px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;white-space:nowrap}.pls-bar button{position:absolute;right:12px;top:50%;transform:translateY(-50%);background:none;border:0;color:#BFB8A6;font-size:20px;cursor:pointer;line-height:1;padding:6px}'
+'.pls-bn{margin:clamp(28px,4vw,48px) auto;max-width:1180px;padding:0 clamp(16px,4vw,40px)}.pls-bn .in{position:relative;overflow:hidden;background:var(--pine);color:var(--cream);display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:28px;align-items:center;padding:clamp(26px,3.4vw,44px)}'
+'.pls-bn .in:before{content:"";position:absolute;inset:0;opacity:.4;background-image:radial-gradient(1.6px 1.6px at 30px 40px,#fff,transparent),radial-gradient(1px 1px at 140px 90px,#fff,transparent),radial-gradient(1.4px 1.4px at 240px 20px,#fff,transparent);background-size:300px 130px;pointer-events:none}'
+'.pls-bn .k{font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);font-weight:500}.pls-bn h3{font-family:"DM Serif Display",Georgia,serif;font-weight:400;font-size:clamp(30px,3.6vw,48px);line-height:1.02;margin:12px 0 10px;color:var(--cream)}.pls-bn h3 em{color:var(--gold)}.pls-bn p{margin:0;font-weight:300;color:#D2CBBA;font-size:15.5px;max-width:48ch}'
+'.pls-bn .cta{display:inline-flex;margin-top:20px;background:var(--gold);color:var(--pine);font-size:12px;font-weight:600;letter-spacing:.18em;text-transform:uppercase;padding:14px 22px}'
+'.pls-bn .vs{display:grid;grid-template-columns:1fr 1fr;gap:10px;position:relative}.pls-v{border-radius:10px;padding:14px 14px 12px;color:#fff;display:flex;flex-direction:column;gap:4px}.pls-v .t{display:flex;align-items:center;gap:8px;font-size:11.5px;letter-spacing:.18em;text-transform:uppercase}.pls-v img{width:22px;height:22px;border-radius:6px;object-fit:cover}.pls-v b{font-family:"DM Serif Display",Georgia,serif;font-weight:400;font-size:30px;line-height:1}.pls-v small{font-size:11.5px;opacity:.8}.pls-v{transition:transform .25s}.pls-v:hover{transform:translateY(-3px)}'
+'@media(max-width:760px){.pls-bn .in{grid-template-columns:1fr}}'
+'.plc{margin:0 auto clamp(28px,4vw,48px);max-width:1180px;padding:0 clamp(16px,4vw,40px)}.plc .in{position:relative;overflow:hidden;background:#09090B;color:#F5F1E6;display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:26px;align-items:center;padding:clamp(26px,3.4vw,44px);border-radius:22px}'
+'.plc .gl{position:absolute;right:-12%;top:-60%;width:70%;height:160%;background:conic-gradient(from 0deg,#F0B90B,#E6E9EF,#22D3E6,#6B8CFF,#A3E635,#FF8A1F,#F0B90B);filter:blur(90px);opacity:.28;animation:plcspin 18s linear infinite;pointer-events:none}@keyframes plcspin{to{transform:rotate(360deg)}}'
+'.plc .hd{position:relative}.plc .k{font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:#F0B90B;font-weight:500}.plc h3{font-family:"DM Serif Display",Georgia,serif;font-weight:400;font-size:clamp(30px,3.6vw,48px);line-height:1.02;margin:12px 0 10px;color:#F5F1E6}.plc h3 em{color:#F0B90B}.plc p{margin:0;font-weight:300;color:#BDB6A3;font-size:15.5px;max-width:46ch}.plc p b{color:#fff;font-weight:500}'
+'.plc .cta{display:inline-flex;margin-top:20px;background:#F0B90B;color:#09090B;font-size:12px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;padding:14px 22px;border-radius:99px}'
+'.plc .cs{position:relative;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}.plc-c{position:relative;overflow:hidden;border-radius:14px;padding:14px;background:#141318;border:1px solid rgba(255,255,255,.08);color:#fff;display:flex;flex-direction:column;gap:4px;transition:transform .3s,border-color .3s}.plc-c:hover{transform:translateY(-3px);border-color:var(--c)}'
+'.plc-c:before{content:"";position:absolute;right:-30px;top:-30px;width:90px;height:90px;border-radius:50%;background:radial-gradient(circle,var(--c),transparent 65%);opacity:.45}.plc-c .t{position:relative;display:flex;align-items:center;gap:7px;font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--c)}.plc-c img{width:20px;height:20px;border-radius:6px}.plc-c b{position:relative;font-family:"DM Serif Display",Georgia,serif;font-weight:400;font-size:20px}.plc-c small{position:relative;font-size:12px;color:#BDB6A3}'
+'@media(max-width:860px){.plc .in{grid-template-columns:1fr}.plc .cs{grid-template-columns:1fr 1fr}}'
+'.plp{position:relative;width:min(460px,100%);max-height:calc(100vh - 32px);overflow:auto;background:#09090B;color:#F5F1E6;border-radius:22px;border:1px solid rgba(240,185,11,.3);transform:translateY(12px) scale(.98);transition:transform .35s cubic-bezier(.16,1,.3,1)}.pls-ov.on .plp{transform:none}'
+'.plp .top{position:relative;overflow:hidden;padding:30px 26px 22px;text-align:center}.plp .top:before{content:"";position:absolute;inset:-60% -20% auto;height:220%;background:conic-gradient(from 0deg,#F0B90B,#E6E9EF,#22D3E6,#6B8CFF,#A3E635,#FF8A1F,#F0B90B);filter:blur(70px);opacity:.3;animation:plcspin 14s linear infinite}'
+'.plp .k{position:relative;font-size:10.5px;letter-spacing:.26em;text-transform:uppercase;color:#F0B90B}.plp h4{position:relative;font-family:"DM Serif Display",Georgia,serif;font-weight:400;font-size:36px;line-height:1.02;margin:10px 0 6px;color:#fff}.plp h4 em{color:#F0B90B}.plp .top p{position:relative;margin:0;font-size:13.5px;color:#BDB6A3}.plp .top p b{color:#fff}'
+'.plp .bd{padding:6px 22px 22px}.plp ul{list-style:none;margin:0;padding:0}.plp li a{display:flex;align-items:center;gap:10px;padding:11px 4px;border-bottom:1px solid rgba(255,255,255,.08);font-size:14.5px;color:#F5F1E6}.plp li i{width:10px;height:10px;border-radius:50%;flex:none;box-shadow:0 0 12px currentColor}.plp li span{flex:1}.plp li small{opacity:.55}.plp li b{font-variant-numeric:tabular-nums;font-weight:500;font-size:13.5px}'
+'.plp .go{display:flex;justify-content:center;margin-top:16px;background:#F0B90B;color:#09090B;padding:15px;border-radius:99px;font-size:12.5px;font-weight:700;letter-spacing:.18em;text-transform:uppercase}.plp .ft{display:flex;justify-content:space-between;margin-top:12px;font-size:12px;color:#8B8577}.plp .ft button{background:none;border:0;padding:0;color:inherit;font:inherit;cursor:pointer;text-decoration:underline}.plp .x{position:absolute;right:10px;top:8px;z-index:2;background:none;border:0;color:#F5F1E6;font-size:24px;cursor:pointer;line-height:1;padding:4px 8px}'
+'.pls-ov{position:fixed;inset:0;z-index:2147483000;background:rgba(8,14,11,.62);display:flex;align-items:center;justify-content:center;padding:16px;opacity:0;transition:opacity .25s}.pls-ov.on{opacity:1}'
+'.pls-pop{position:relative;width:min(440px,100%);max-height:calc(100vh - 32px);overflow:auto;background:var(--cream);color:#10291F;transform:translateY(12px);transition:transform .3s}.pls-ov.on .pls-pop{transform:none}'
+'.pls-pop .top{position:relative;background:var(--pine);color:var(--cream);padding:30px 26px 26px;overflow:hidden}.pls-pop .top:after{content:"";position:absolute;left:50%;top:0;bottom:0;width:18px;margin-left:-9px;background:#B8403A;opacity:.9}.pls-pop .top:before{content:"";position:absolute;left:0;right:0;top:50%;height:18px;margin-top:-9px;background:#B8403A;opacity:.9}'
+'.pls-pop .top .tx{position:relative;z-index:1;background:var(--pine);padding:16px 14px;text-align:center;border:1px solid rgba(217,180,90,.5)}.pls-pop .k{font-size:10.5px;letter-spacing:.26em;text-transform:uppercase;color:var(--gold)}.pls-pop h4{font-family:"DM Serif Display",Georgia,serif;font-weight:400;font-size:34px;line-height:1.02;margin:8px 0 6px;color:var(--cream)}.pls-pop h4 em{color:var(--gold)}.pls-pop .top p{margin:0;font-size:13.5px;color:#D2CBBA}'
+'.pls-pop .bd{padding:20px 24px 22px}.pls-pop ul{list-style:none;margin:0;padding:0}.pls-pop li{display:flex;align-items:center;gap:10px;padding:10px 0;border-bottom:1px solid #E3D8BE;font-size:14.5px}.pls-pop li i{width:10px;height:10px;border-radius:50%;flex:none}.pls-pop li span{flex:1}.pls-pop li b{font-variant-numeric:tabular-nums}'
+'.pls-pop .club{margin-top:14px;background:#10291F;color:var(--cream);padding:12px 14px;font-size:13.5px;display:flex;gap:10px;align-items:center}.pls-pop .club b{color:var(--gold);font-family:"DM Serif Display",Georgia,serif;font-weight:400;font-size:24px}'
+'.pls-pop .go{display:flex;justify-content:center;margin-top:16px;background:#10291F;color:var(--cream);padding:15px;font-size:12.5px;font-weight:600;letter-spacing:.18em;text-transform:uppercase}.pls-pop .go:hover{background:#173A2C}.pls-pop .ft{display:flex;justify-content:space-between;margin-top:12px;font-size:12px;color:#6B6455}.pls-pop .ft button{background:none;border:0;padding:0;color:inherit;font:inherit;cursor:pointer;text-decoration:underline}'
+'.pls-pop .x{position:absolute;right:10px;top:8px;z-index:2;background:none;border:0;color:var(--cream);font-size:24px;cursor:pointer;line-height:1;padding:4px 8px}';
function run(){
var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
var U=D.url;
// 1) slim bar under the header, every page (closable for a day)
if(!onPage&&ls('pls_bar_'+D.id)!==new Date().toDateString()){
 var CU=D.curl,m1='<span>&#10022; Holiday Volume Event · '+D.short+': up to <b>$'+best+' per 1M USDT</b> traded on 4 exchanges, max '+D.cap.toLocaleString('en-US')+' USDT each</span><a class="go" href="'+U+'" data-place="xmas_bar">See the event</a>',
 m2='<span>&#9733; January Cup Series: <b>6 trading cups</b> on 6 exchanges, <b>'+D.ctot.toLocaleString('en-US')+' USDT</b> in cash and gifts</span><a class="go" href="'+CU+'" data-place="cups_bar">Pick your cup</a>';
 var bar=h('<div class="pls pls-bar" role="region" aria-label="Events"><div class="in">'+m1+'</div><button type="button" aria-label="Close">&times;</button></div>');
 var bi=0,bin=bar.querySelector('.in');if(!onCup)setInterval(function(){bi^=1;bin.style.opacity=0;setTimeout(function(){bin.innerHTML=bi?m2:m1;bin.style.opacity=1;},300);},6000);bin.style.transition='opacity .3s';
 var hd=document.querySelector('header.top');if(hd&&hd.parentNode)hd.parentNode.insertBefore(bar,hd.nextSibling);else document.body.insertBefore(bar,document.body.firstChild);
 bar.querySelector('button').onclick=function(){bar.remove();ls('pls_bar_'+D.id,new Date().toDateString());};
}
// 2) banner above the exchange list (home) / end of main (exchange + guide pages)
if(!onPage){
 var vs=D.v.map(function(x){return '<a class="pls-v" href="'+U+'#'+x.s+'" data-place="xmas_banner_'+x.s+'" style="background:'+x.bg+'"><span class="t">'+(x.img?'<img src="'+x.img+'" alt="">':'')+x.n+'</span><b style="color:'+x.c+'">$'+x.p+'</b><small>per 1M · '+x.k+'</small></a>';}).join('');
 var bn=h('<div class="pls pls-bn"><div class="in"><div><span class="k">Christmas on Perpline · '+D.short+'</span><h3>Trade through the holidays. <em>Get paid twice.</em></h3><p>Four exchanges, four events: a USDT bonus for every million you trade, plus AirPods, an iPad Air, an iPhone Pro, a 5,050 USDT leaderboard and a '+D.club.gift+' for the '+D.club.volume+'M Club.</p><a class="cta" href="'+U+'" data-place="xmas_banner">Join the event &rarr;</a></div><div class="vs">'+vs+'</div></div></div>');
 var ven=document.getElementById('venues');
 if(onCup){}else if(ven)ven.parentNode.insertBefore(bn,ven);else{var m=document.querySelector('main');if(m&&/\/(exchanges|guides|tools)\//.test(location.pathname))m.appendChild(bn);}
}
if(!onCup){
 var cc=D.cups.map(function(x){return '<a class="plc-c" href="'+x.u+'" data-place="cups_banner_'+x.s+'" style="--c:'+x.c+'"><span class="t">'+(x.img?'<img src="'+x.img+'" alt="">':'')+x.n+'</span><b>'+x.t+'</b><small>'+x.p+'</small></a>';}).join('');
 var cb=h('<div class="pls plc"><div class="in"><span class="gl"></span><div class="hd"><span class="k">January Cup Series · 1–31 Jan</span><h3>Six cups. <em>Pick your race.</em></h3><p>Team, solo, duo, weekly heats, newcomer and squad cups on six exchanges. <b>'+D.ctot.toLocaleString('en-US')+' USDT</b> in cash and gifts, 10,000 USDT to the Binance champion team.</p><a class="cta" href="'+D.curl+'" data-place="cups_banner">See all six cups &rarr;</a></div><div class="cs">'+cc+'</div></div></div>');
 var anchor=document.querySelector('.pls-bn');
 if(anchor)anchor.parentNode.insertBefore(cb,anchor.nextSibling);else{var v2=document.getElementById('venues');if(v2)v2.parentNode.insertBefore(cb,v2);else if(onPage){var mm=document.querySelector('main');if(mm)mm.appendChild(cb);}}
}
// 3) popup — once every 2 days, not on the event page itself
var K='pls_pop_'+D.id,last=+ls(K)||0,force=/[?&]showpop=/.test(location.search);
var clean=document.documentElement.classList.contains('adclean')||/[?&]nopop=1/.test(location.search)||navigator.webdriver;
if(onCup||(!force&&(clean||now-last<1728e5)))return;
var kind=/[?&]showpop=cups/.test(location.search)||onPage?'c':(/[?&]showpop=1/.test(location.search)?'x':(ls('pls_pop_kind')==='x'?'c':'x'));
setTimeout(function(){
 var gb=document.getElementById('gBar');if(!force&&gb&&!gb.hidden)return;
 ls(K,String(Date.now()));ls('pls_pop_kind',kind);
 var ov;
 if(kind==='c'){
  var cl=D.cups.map(function(x){return '<li><a href="'+x.u+'" data-place="cups_pop_'+x.s+'"><i style="background:'+x.c+';color:'+x.c+'"></i><span>'+x.n+' <small>· '+x.t+'</small></span><b>'+x.p+'</b></a></li>';}).join('');
  ov=h('<div class="pls pls-ov" role="dialog" aria-modal="true" aria-label="January Cup Series"><div class="plp"><button class="x" type="button" data-x="1" aria-label="Close">&times;</button><div class="top"><span class="k">January Cup Series · 1–31 Jan</span><h4>Six cups. <em>One month.</em></h4><p><b>'+D.ctot.toLocaleString('en-US')+' USDT</b> in cash and gifts across six exchanges</p></div><div class="bd"><ul>'+cl+'</ul><a class="go" href="'+D.curl+'" data-place="cups_pop">Pick your cup &rarr;</a><div class="ft"><button type="button" data-x="1">Not now</button><span>Region limits apply · see rules</span></div></div></div></div>');
 }else{
 var li=D.v.map(function(x){return '<li><i style="background:'+x.c+';box-shadow:0 0 0 3px '+x.bg+'"></i><span>'+x.n+' <small style="opacity:.6">· '+x.k+'</small></span><b>$'+x.p+' / 1M</b></li>';}).join('');
 ov=h('<div class="pls pls-ov" role="dialog" aria-modal="true" aria-label="Holiday Volume Event"><div class="pls-pop"><button class="x" type="button" data-x="1" aria-label="Close">&times;</button><div class="top"><div class="tx"><span class="k">Christmas on Perpline</span><h4>Get paid <em>twice</em> this holiday.</h4><p>Fee rebate + up to '+D.cap.toLocaleString('en-US')+' USDT bonus per exchange · '+D.short+'</p></div></div><div class="bd"><ul>'+li+'</ul><div class="club"><b>'+D.club.volume+'M</b><span>New accounts that reach '+D.club.volume+'M USDT: '+D.club.usdt.toLocaleString('en-US')+' USDT or a '+D.club.gift+'</span></div><a class="go" href="'+U+'" data-place="xmas_pop">Join the event &rarr;</a><div class="ft"><button type="button" data-x="1">Not now</button><span>Not for KR / US residents</span></div></div></div></div>');
 }
 document.body.appendChild(ov);requestAnimationFrame(function(){ov.classList.add('on');});
 function close(){ov.classList.remove('on');setTimeout(function(){ov.remove();},260);document.removeEventListener('keydown',kd);}
 function kd(e){if(e.key==='Escape')close();}
 document.addEventListener('keydown',kd);
 ov.addEventListener('click',function(e){if(e.target===ov||(e.target.closest&&e.target.closest('[data-x]')))close();});
},2500);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();
})();
"""
