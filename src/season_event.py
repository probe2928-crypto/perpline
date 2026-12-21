"""Perpline · monthly trading event (seasonal). 세준 지시 2026-12-21: 매달 1번 이벤트, 이번 달은 크리스마스.
- Page: /xmas/  (SEASON["path"])
- Banner + top bar + popup: assets/event/season.js (generated from SEASON below; switches itself off after SEASON["end"])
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
    # per = USDT paid for every full 1,000,000 USDT of futures volume; min = volume (in millions) needed to qualify
    "venues": [
        dict(slug="btcc", name="BTCC", per=50, min=5, theme="arctic",
             line="The oldest name on our list, now paying the most per million.",
             ref="https://partner.btcc.com/kr/c/DDHOR6"),
        dict(slug="crypfine", name="Crypfine", per=45, min=3, theme="velvet",
             line="Our newest venue, with a launch-month bonus to match.",
             ref="https://www.crypfine.com/auth/NDVTRSK"),
        dict(slug="toobit", name="Toobit", per=40, min=3, theme="evergreen",
             line="Perpetuals with deep USDT pairs and a clean mobile app.",
             ref=None),  # 세준에게 Toobit 레퍼럴 링크 받으면 채우기 (None = 텔레그램으로 링크 요청)
        dict(slug="deepcoin", name="Deepcoin", per=30, min=1, theme="ember",
             line="The easiest start: every million counts from the first one.",
             ref="https://s.deepcoin.com/jdhaafj"),
    ],
    "club": dict(volume=300, usdt=1000, gift="MacBook Air", days=60),
}

THEMES = {  # bg, card, accent, ink-on-accent, soft text
    "arctic":    ("#0E1B3D", "#16285A", "#9CC7FF", "#0E1B3D", "#C9D8F2"),
    "velvet":    ("#24103A", "#341A52", "#D3B0FF", "#24103A", "#DCCDEB"),
    "evergreen": ("#0B3530", "#114740", "#7FE0C2", "#0B3530", "#C3E3DA"),
    "ember":     ("#38140A", "#4E1E10", "#FF9A52", "#38140A", "#F0D2C2"),
}


def cap_at(v):
    """Full millions needed to reach the cap."""
    return -(-SEASON["cap"] // v["per"])


def tiers(v):
    pts = sorted({v["min"], 10, 30, cap_at(v)})
    return [(m, min(SEASON["cap"], m * v["per"])) for m in pts]


CSS = """
.xm{--pine:#10291F;--pine2:#173A2C;--gold:#D9B45A;--cream:#F6EEDC}
.xm-hero{position:relative;overflow:hidden;background:var(--pine);color:var(--cream);padding-block:clamp(64px,9vw,128px) clamp(56px,7vw,96px)}
.xm-hero .wrap{position:relative;z-index:1}
.xm-hero .kick{display:inline-flex;align-items:center;gap:10px;font-size:11.5px;font-weight:500;letter-spacing:.24em;text-transform:uppercase;color:var(--gold)}
.xm-hero .kick i{width:7px;height:7px;background:var(--gold);transform:rotate(45deg)}
.xm-hero h1{font-family:var(--display);font-weight:400;font-size:clamp(46px,7.4vw,108px);line-height:.98;margin:22px 0 0;max-width:13ch;color:var(--cream)}
.xm-hero h1 em{color:var(--gold)}
.xm-hero .lede{margin-top:26px;max-width:56ch;font-weight:300;font-size:clamp(17px,1.5vw,20px);color:#D8D2C2}
.xm-hero .facts{border:0;border-top:1px solid rgba(217,180,90,.35);padding-top:22px;display:flex;flex-wrap:wrap;gap:10px 28px;margin-top:34px;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:#BFB8A6}
.xm-hero .facts b{display:block;font-family:var(--display);font-size:34px;letter-spacing:0;text-transform:none;color:var(--cream);font-weight:400}
.xm-hero .cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:38px}
.xm .gbtn{display:inline-flex;align-items:center;gap:10px;padding:16px 26px;background:var(--gold);color:#10291F;text-decoration:none;font-size:12.5px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;border:1px solid var(--gold);transition:background .2s,color .2s}
.xm .gbtn:hover{background:transparent;color:var(--gold)}
.xm .gbtn.ln{background:transparent;color:var(--cream);border-color:rgba(246,238,220,.4)}
.xm .gbtn.ln:hover{border-color:var(--cream)}
.xm-snow{position:absolute;inset:0;pointer-events:none;opacity:.55;background-image:radial-gradient(2px 2px at 20px 30px,#fff,transparent),radial-gradient(1.5px 1.5px at 120px 80px,#fff,transparent),radial-gradient(2px 2px at 220px 150px,#fff,transparent),radial-gradient(1px 1px at 300px 40px,#fff,transparent),radial-gradient(1.5px 1.5px at 380px 190px,#fff,transparent);background-size:400px 240px;animation:xmSnow 22s linear infinite}
@keyframes xmSnow{to{background-position:60px 240px}}
@media (prefers-reduced-motion:reduce){.xm-snow{animation:none}}
.xm-tree{position:absolute;right:clamp(-40px,4vw,80px);bottom:-10px;width:clamp(220px,30vw,420px);opacity:.9;z-index:0}
@media (max-width:760px){.xm-tree{opacity:.18;right:-60px}}
.xm-sec{padding-block:clamp(64px,8vw,112px)}
.xm-sec h2{font-family:var(--display);font-weight:400;font-size:clamp(36px,4.6vw,60px);line-height:1.02;margin:0 0 14px}
.xm-sec .sub{max-width:62ch;font-weight:300;color:var(--muted);margin:0 0 clamp(32px,4vw,52px)}
.xm-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(16px,2vw,24px)}
@media (max-width:820px){.xm-grid{grid-template-columns:1fr}}
.xc{position:relative;overflow:hidden;background:var(--bg);color:var(--soft);padding:clamp(26px,3vw,38px);display:flex;flex-direction:column;gap:18px;min-height:100%}
.xc::after{content:"";position:absolute;right:-70px;top:-70px;width:220px;height:220px;border-radius:50%;background:radial-gradient(circle,var(--ac) 0,transparent 68%);opacity:.18}
.xc .hd{display:flex;align-items:center;gap:14px;position:relative;z-index:1}
.xc .lg{width:46px;height:46px;border-radius:12px;background:var(--card);display:grid;place-items:center;overflow:hidden;font-family:var(--display);font-size:22px;color:var(--ac)}
.xc .lg img{width:100%;height:100%;object-fit:cover}
.xc .nm{font-size:13px;letter-spacing:.24em;text-transform:uppercase;color:#fff;font-weight:500}
.xc .tag{margin-left:auto;font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--ac);border:1px solid var(--ac);padding:5px 9px;border-radius:99px}
.xc .big{font-family:var(--display);font-size:clamp(56px,6vw,84px);line-height:.95;color:#fff;margin:6px 0 0}
.xc .big small{font-family:var(--sans);font-size:15px;letter-spacing:.04em;color:var(--soft);display:block;margin-top:10px;line-height:1.4}
.xc .ln{margin:0;font-weight:300;font-size:15.5px}
.xc table{width:100%;border-collapse:collapse;font-size:14.5px}
.xc th,.xc td{padding:9px 0;border-top:1px solid rgba(255,255,255,.12);text-align:left;font-weight:400}
.xc th{font-weight:300;color:var(--soft)}
.xc td{text-align:right;color:#fff;font-variant-numeric:tabular-nums}
.xc tr.mx td{color:var(--ac);font-weight:600}
.xc .meta{display:flex;flex-wrap:wrap;gap:8px}
.xc .meta span{font-size:12px;letter-spacing:.06em;background:var(--card);padding:6px 10px;border-radius:6px}
.xc .acts{display:flex;gap:10px;flex-wrap:wrap;margin-top:auto;padding-top:6px}
.xc .acts a{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:0 20px;font-size:12.5px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;text-decoration:none;border-radius:6px}
.xc .acts .p{background:var(--ac);color:var(--aci)}
.xc .acts .s{border:1px solid rgba(255,255,255,.3);color:#fff}
.xc .acts a:hover{filter:brightness(1.08)}
.xm-club{background:var(--cream,#F6EEDC);border-top:1px solid var(--hair);border-bottom:1px solid var(--hair)}
.xm-club .in{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:clamp(28px,5vw,72px);align-items:center}
@media (max-width:860px){.xm-club .in{grid-template-columns:1fr}}
.xm-club .num{font-family:var(--display);font-size:clamp(96px,14vw,190px);line-height:.85;color:#10291F;letter-spacing:-.02em}
.xm-club .num span{font-size:.36em;letter-spacing:0}
.xm-club .or{display:grid;grid-template-columns:1fr auto 1fr;gap:16px;align-items:stretch;margin-top:26px}
.xm-club .pz{background:#10291F;color:#F6EEDC;padding:24px;display:flex;flex-direction:column;gap:6px}
.xm-club .pz b{font-family:var(--display);font-weight:400;font-size:clamp(28px,3vw,38px);color:#D9B45A;line-height:1}
.xm-club .pz small{font-size:13px;color:#C9C2B0}
.xm-club .orx{align-self:center;font-family:var(--display);font-style:italic;font-size:24px;color:var(--muted)}
.xm-club ul{margin:22px 0 0;padding-left:1.1em;font-weight:300;line-height:1.7}
.xm-steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;border-top:1px solid var(--ink)}
@media (max-width:760px){.xm-steps{grid-template-columns:1fr}}
.xm-steps div{padding:26px 22px 26px 0;border-bottom:1px solid var(--hair)}
.xm-steps b{font-family:var(--display);font-weight:400;font-size:44px;display:block;line-height:1;color:#10291F}
.xm-steps h3{margin:14px 0 6px;font-size:18px;font-weight:500}
.xm-steps p{margin:0;font-weight:300;color:var(--muted)}
.xm-rules ol{margin:0;padding-left:1.3em;display:grid;gap:12px;max-width:74ch;font-weight:300;line-height:1.7}
.xm-rules ol b{font-weight:500}
.xm-rules a{text-decoration:underline;text-underline-offset:3px}
.xm-rules .fine{margin-top:28px;font-size:13px;color:var(--muted);max-width:74ch}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .xm-club{background:#16201B}:root:not([data-theme="light"]) .xm-club .num,:root:not([data-theme="light"]) .xm-steps b{color:#D9B45A}}
:root[data-theme="dark"] .xm-club{background:#16201B}:root[data-theme="dark"] .xm-club .num,:root[data-theme="dark"] .xm-steps b{color:#D9B45A}
"""

TREE = ('<svg class="xm-tree" viewBox="0 0 300 360" aria-hidden="true">'
        '<path d="M150 18 L150 18 L212 120 H178 L244 214 H198 L272 318 H28 L102 214 H56 L122 120 H88 Z" fill="#173A2C"/>'
        '<path d="M150 18 L212 120 H178 L244 214 H198 L272 318 H150 Z" fill="#1C4535"/>'
        '<rect x="136" y="318" width="28" height="36" fill="#3A2A1C"/>'
        '<path d="M150 4 l6 12 13 2 -9.5 9 2.3 13 -11.8 -6.2 -11.8 6.2 2.3 -13 -9.5 -9 13 -2z" fill="#D9B45A"/>'
        '<g fill="#D9B45A"><circle cx="132" cy="96" r="4"/><circle cx="176" cy="150" r="4.5"/><circle cx="110" cy="190" r="4"/>'
        '<circle cx="196" cy="246" r="5"/><circle cx="96" cy="280" r="4.5"/><circle cx="160" cy="292" r="4"/><circle cx="140" cy="228" r="3.5"/></g>'
        '<g fill="#B8403A"><circle cx="160" cy="104" r="3.5"/><circle cx="132" cy="160" r="4"/><circle cx="216" cy="290" r="4"/><circle cx="72" cy="300" r="3.5"/><circle cx="170" cy="210" r="3.5"/></g>'
        '</svg>')


def _cta(v, tg_dm):
    if v["ref"]:
        return v["ref"], f"Open {v['name']} account"
    return f"{tg_dm}?text=" + "Hi%2C%20please%20send%20me%20the%20" + v["name"] + "%20sign-up%20link%20for%20the%20XMAS%20event", f"Get the {v['name']} link"


def build_season_page(head, header, footer, esc, common_js, config, tg_dm, fab, logo):
    S = SEASON
    pre = config["domain"] + "/"
    club = S["club"]
    best = max(v["per"] for v in S["venues"])
    cards = []
    for v in S["venues"]:
        bg, card, ac, aci, soft = THEMES[v["theme"]]
        lg = logo(dict(slug=v["slug"], name=v["name"]), pre, "lgi") or ""
        lg_html = lg.replace('<span class="lgi">', '').replace('</span>', '') if lg else esc(v["name"][:1])
        rows = "".join(
            f'<tr class="{"mx" if pay >= S["cap"] else ""}"><th>{m}M USDT traded</th><td>{pay:,} USDT{" · max" if pay >= S["cap"] else ""}</td></tr>'
            for m, pay in tiers(v))
        href, lab = _cta(v, tg_dm)
        reg = f"{tg_dm}?text=XMAS%20{v['name']}%20UID%3A%20"
        cards.append(f"""<article class="xc" style="--bg:{bg};--card:{card};--ac:{ac};--aci:{aci};--soft:{soft}">
  <div class="hd"><span class="lg">{lg_html}</span><span class="nm">{esc(v['name'])}</span><span class="tag">{'Top rate' if v['per'] == best else 'Holiday bonus'}</span></div>
  <p class="big">${v['per']}<small>for every 1M USDT of futures volume,<br>up to {S['cap']:,} USDT</small></p>
  <p class="ln">{esc(v['line'])}</p>
  <table>{rows}</table>
  <div class="meta"><span>Starts at {v['min']}M volume</span><span>Max at {cap_at(v)}M</span><span>Plus your usual fee rebate</span></div>
  <div class="acts"><a class="p" href="{esc(href)}" target="_blank" rel="sponsored noopener" data-place="xmas_card_{v['slug']}">{esc(lab)} →</a><a class="s" href="{reg}" target="_blank" rel="noopener">Register UID</a></div>
</article>""")
    names = ", ".join(v["name"] for v in S["venues"][:-1]) + " and " + S["venues"][-1]["name"]
    rules = [
        ("Organiser", f"{config['brand']}. The bonus is paid by {config['brand']} from our partner commission. It is not run, endorsed or funded by {names}."),
        ("Event period", S["period"] + "."),
        ("Who can join", f"Anyone 18 or over with a {names} account opened through a Perpline sign-up link, new or existing. "
         "Residents of the Republic of Korea, the United States and any place where that exchange does not serve users cannot take part."),
        ("How to join", f"Send <b>{S['tg_word']}</b>, the exchange name and your UID to <a href=\"{tg_dm}\" target=\"_blank\" rel=\"noopener\">@{esc(config['telegram_dm'])}</a> on Telegram before the event ends. "
         "If you already sent us your UID for rebates, just send XMAS and the exchange name. Volume from the whole event period counts once you are registered."),
        ("Volume", "USDT-margined perpetual futures volume traded during the event period, as shown in the exchange's partner report to Perpline. "
         "Only full millions count (12.7M counts as 12M). Each exchange has its own starting point, shown on its card."),
        ("Volume bonus", f"The USDT amount shown on each exchange's card for every full 1,000,000 USDT, up to {S['cap']:,} USDT per person on each exchange. "
         "It is paid on top of your normal weekly fee rebate."),
        (f"{club['volume']}M Club", f"Accounts opened through Perpline during the event period that reach {club['volume']},000,000 USDT of futures volume within {club['days']} days of opening receive "
         f"{club['usdt']:,} USDT or a {club['gift']} (13-inch, current base model), winner's choice, once per person on each exchange. "
         f"This is on top of the volume bonus. We ship the {club['gift']} only to countries we can deliver to; otherwise the prize is {club['usdt']:,} USDT."),
        ("Payout", f"Volume bonuses are paid in USDT {S['payout']}, to your exchange UID or a wallet you give us. {club['volume']}M Club prizes are sent within 14 days after the volume is confirmed."),
        ("Fair play", "Wash trading, trading against your own or linked accounts, multiple accounts, or hedged positions opened only to build volume cancel the bonus. "
         "We may ask for proof, and our check of the partner report is final."),
        ("Taxes", "You are responsible for any tax on what you receive in your own country."),
        ("Changes", "If an exchange changes its partner terms we may change or end the event for that exchange. We will post it on this page first, and volume traded before the change keeps the rules that applied when it was traded."),
        ("Risk", "Leveraged futures can lose all of your margin quickly. A bonus is never a reason to trade more than you would anyway."),
    ]
    rules_html = "".join(f"<li><b>{esc(k)}.</b> {v}</li>" for k, v in rules)
    body = f"""<!--BODY-->{header(pre)}<main class="xm">
<section class="xm-hero"><div class="xm-snow"></div>{TREE}<div class="wrap">
  <span class="kick"><i></i>{esc(S['kicker'])} · {esc(S['period_short'])}</span>
  <h1>Trade through the holidays. <em>Get paid twice.</em></h1>
  <p class="lede">Four exchanges, one month. On top of your usual fee rebate, Perpline pays up to ${best} for every million USDT you trade on {names}, up to {S['cap']:,} USDT each.</p>
  <div class="facts"><span><b>4</b>exchanges</span><span><b>${best}</b>per 1M, top rate</span><span><b>{S['cap']:,}</b>USDT max each</span><span><b>{club['gift']}</b>for the {club['volume']}M Club</span></div>
  <div class="cta"><a class="gbtn" href="#venues-xm">Pick an exchange</a><a class="gbtn ln" href="#club">The {club['volume']}M Club</a></div>
</div></section>
<section class="xm-sec" id="venues-xm"><div class="wrap">
  <span class="label">Volume bonus</span>
  <h2>Every million you trade pays.</h2>
  <p class="sub">Each exchange has its own rate and starting point. Trade on one or all four; each one has its own {S['cap']:,} USDT limit.</p>
  <div class="xm-grid">{''.join(cards)}</div>
</div></section>
<section class="xm-sec xm-club" id="club"><div class="wrap in">
  <div>
    <span class="label">New accounts only</span>
    <p class="num">{club['volume']}<span>M</span></p>
    <h2 style="margin-top:18px">The {club['volume']}M Club.</h2>
    <p class="sub" style="margin-bottom:0">Open a new account through Perpline on any of the four exchanges during the event. Reach {club['volume']}M USDT of futures volume within {club['days']} days and choose your prize.</p>
  </div>
  <div>
    <div class="or"><div class="pz"><small>Option one</small><b>{club['usdt']:,} USDT</b><small>sent to your UID or wallet</small></div><span class="orx">or</span><div class="pz"><small>Option two</small><b>{club['gift']}</b><small>13-inch, shipped to you</small></div></div>
    <ul><li>Once per person on each exchange</li><li>On top of the volume bonus and your fee rebate</li><li>Register your UID with XMAS so we can track it</li></ul>
  </div>
</div></section>
<section class="xm-sec"><div class="wrap">
  <span class="label">How it works</span>
  <h2>Three steps.</h2>
  <div class="xm-steps">
    <div><b>01</b><h3>Open an account</h3><p>Use the button on the exchange's card. Already signed up through Perpline? Skip this.</p></div>
    <div><b>02</b><h3>Send XMAS and your UID</h3><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{esc(config['telegram_dm'])}</a> on Telegram with XMAS, the exchange and your UID.</p></div>
    <div><b>03</b><h3>Trade and get paid</h3><p>Bonuses are paid in USDT {S['payout']}. Your weekly rebate keeps coming as usual.</p></div>
  </div>
</div></section>
<section class="xm-sec xm-rules" id="rules" style="border-top:1px solid var(--hair)"><div class="wrap">
  <h2>Event rules</h2>
  <ol>{rules_html}</ol>
  <p class="fine">We run one trading event a month. Join <a href="{config['telegram_group_url']}" target="_blank" rel="noopener">{esc(config['telegram_group_name'])}</a> on Telegram to hear about the next one first. Event ID {S['id']}.</p>
</div></section>
</main>{footer(pre)}{fab}<script>{common_js}btcPill();</script>"""
    title = f"{S['name']}: up to {S['cap']:,} USDT per exchange | {config['brand']}"
    desc = f"Christmas trading event on Perpline: up to ${best} per 1M USDT of futures volume on {names}, up to {S['cap']:,} USDT each, plus 1,000 USDT or a MacBook Air for the 300M Club."
    return head(title, desc, pre + S["path"]) + f"<style>{CSS}</style>" + body


def season_js(config, tg_dm, logo_src):
    """Self-contained banner + top bar + popup. Runs only on English Perpline pages, only between start and end."""
    S = SEASON
    data = dict(id=S["id"], start=S.get("show_from", S["start"]), end=S["end"], url=config["domain"] + "/" + S["path"], cap=S["cap"],
                short=S["period_short"], club=S["club"],
                v=[dict(n=v["name"], p=v["per"], m=v["min"], c=THEMES[v["theme"]][2], bg=THEMES[v["theme"]][0], img=logo_src(v)) for v in S["venues"]])
    return "/* Perpline monthly event — banner, top bar, popup. Generated by src/season_event.py; edit there. */\n(function(){var D=" + json.dumps(data, separators=(",", ":")) + ";" + r"""
if(window.__plSeasonRun)return;window.__plSeasonRun=1;
var now=Date.now(),pv=/[?&]season_preview=1/.test(location.search);
if(!pv&&(now<Date.parse(D.start)||now>Date.parse(D.end)))return;
if(/^ko/i.test(document.documentElement.lang)||/\/ko(\/|$)/.test(location.pathname))return;
window.__plSeason=1;
var onPage=location.pathname.indexOf('/xmas')>-1;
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
+'.pls-bn .vs{display:grid;grid-template-columns:1fr 1fr;gap:10px;position:relative}.pls-v{border-radius:10px;padding:14px 14px 12px;color:#fff;display:flex;flex-direction:column;gap:4px}.pls-v .t{display:flex;align-items:center;gap:8px;font-size:11.5px;letter-spacing:.18em;text-transform:uppercase}.pls-v img{width:22px;height:22px;border-radius:6px;object-fit:cover}.pls-v b{font-family:"DM Serif Display",Georgia,serif;font-weight:400;font-size:30px;line-height:1}.pls-v small{font-size:11.5px;opacity:.8}'
+'@media(max-width:760px){.pls-bn .in{grid-template-columns:1fr}}'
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
 var bar=h('<div class="pls pls-bar" role="region" aria-label="Holiday event"><div class="in"><span>&#10022; Holiday Volume Event · '+D.short+': up to <b>$'+best+' per 1M USDT</b> traded on 4 exchanges, max '+D.cap.toLocaleString('en-US')+' USDT each</span><a class="go" href="'+U+'" data-place="xmas_bar">See the event</a></div><button type="button" aria-label="Close">&times;</button></div>');
 var hd=document.querySelector('header.top');if(hd&&hd.parentNode)hd.parentNode.insertBefore(bar,hd.nextSibling);else document.body.insertBefore(bar,document.body.firstChild);
 bar.querySelector('button').onclick=function(){bar.remove();ls('pls_bar_'+D.id,new Date().toDateString());};
}
// 2) banner above the exchange list (home) / end of main (exchange + guide pages)
if(!onPage){
 var vs=D.v.map(function(x){return '<div class="pls-v" style="background:'+x.bg+'"><span class="t">'+(x.img?'<img src="'+x.img+'" alt="">':'')+x.n+'</span><b style="color:'+x.c+'">$'+x.p+'</b><small>per 1M USDT · from '+x.m+'M</small></div>';}).join('');
 var bn=h('<div class="pls pls-bn"><div class="in"><div><span class="k">Christmas on Perpline · '+D.short+'</span><h3>Trade through the holidays. <em>Get paid twice.</em></h3><p>Your usual fee rebate, plus a USDT bonus for every million you trade, up to '+D.cap.toLocaleString('en-US')+' USDT per exchange. New accounts that reach '+D.club.volume+'M choose '+D.club.usdt.toLocaleString('en-US')+' USDT or a '+D.club.gift+'.</p><a class="cta" href="'+U+'" data-place="xmas_banner">Join the event &rarr;</a></div><div class="vs">'+vs+'</div></div></div>');
 var ven=document.getElementById('venues');
 if(ven)ven.parentNode.insertBefore(bn,ven);else{var m=document.querySelector('main');if(m&&/\/(exchanges|guides|tools)\//.test(location.pathname))m.appendChild(bn);}
}
// 3) popup — once every 2 days, not on the event page itself
var K='pls_pop_'+D.id,last=+ls(K)||0,force=/[?&]showpop=1/.test(location.search);
var clean=document.documentElement.classList.contains('adclean')||/[?&]nopop=1/.test(location.search)||navigator.webdriver;
if(onPage||(!force&&(clean||now-last<1728e5)))return;
setTimeout(function(){
 var gb=document.getElementById('gBar');if(!force&&gb&&!gb.hidden)return;
 ls(K,String(Date.now()));
 var li=D.v.map(function(x){return '<li><i style="background:'+x.c+';box-shadow:0 0 0 3px '+x.bg+'"></i><span>'+x.n+'</span><b>$'+x.p+' / 1M</b></li>';}).join('');
 var ov=h('<div class="pls pls-ov" role="dialog" aria-modal="true" aria-label="Holiday Volume Event"><div class="pls-pop"><button class="x" type="button" data-x="1" aria-label="Close">&times;</button><div class="top"><div class="tx"><span class="k">Christmas on Perpline</span><h4>Get paid <em>twice</em> this holiday.</h4><p>Fee rebate + up to '+D.cap.toLocaleString('en-US')+' USDT bonus per exchange · '+D.short+'</p></div></div><div class="bd"><ul>'+li+'</ul><div class="club"><b>'+D.club.volume+'M</b><span>New accounts that reach '+D.club.volume+'M USDT: '+D.club.usdt.toLocaleString('en-US')+' USDT or a '+D.club.gift+'</span></div><a class="go" href="'+U+'" data-place="xmas_pop">Join the event &rarr;</a><div class="ft"><button type="button" data-x="1">Not now</button><span>Not for KR / US residents</span></div></div></div></div>');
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
