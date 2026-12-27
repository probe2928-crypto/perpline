"""Perpline January Cup Series — 6 trading cups on 6 exchanges (/cups/ hub, /cup/ Binance, /cup/<slug>/ others).
세준 2026-12-23 15:02: "다른 거래소도 이렇게 5개 정도, 배너·팝업도, 마케팅/상품전략/운영팀 회의해서 고도화."
회의 결론 (ops/perpline/CUPS.md):
 - 상품전략: 거래소마다 형식을 다르게 (팀·솔로·2인·주간 히트·신규 전용·스쿼드) → 서로 잡아먹지 않고 사람마다 맞는 대회가 있게.
 - 모든 상금은 '상품가치 ≤ 1M당 50 USDT' 기준으로 최소 거래량을 걸어서, 기준 못 넘으면 지급 안 함 = 수수료로 자체 충당.
 - 운영: 등록은 전부 텔레그램 @btcbullit1, 코드 CUP-<거래소>. 검증은 각 거래소 파트너 리포트의 선물 거래량만 사용.
 - 마케팅: /cups/ 허브 + 대회별 색깔 다른 페이지 + 홈 배너 + 팝업(크리스마스와 번갈아) + 상단 바 순환.
"""
import json
from season_event import icon

MONTH = "January 2027"
START, END = "2027-01-01T00:00:00Z", "2027-01-31T23:59:59Z"
PERIOD = "1 January 2027, 00:00 UTC to 31 January 2027, 23:59 UTC"
REG = "now until 20 January 2027, 23:59 UTC"
PAYOUT = "by 14 February 2027"

# place, usdt, gift, icon, gift USDT value, minimum volume (M)
CUPS = [
    dict(slug="binance", path="cup/", ex="Binance", code="CUP", fmt="team", team=(2, 5), tag="Team Cup",
         title=("Perpline", "Trading Cup."), card="The flagship. Teams of 2 to 5 race for the title.",
         ref="https://www.binance.com/register?ref=15579951", refnote="ref 15579951", rebate=50,
         a="#F0B90B", a2="#FFE27A", a3="#B88A06", ink="#08080A", b2="#7A4BFF", b3="#FF6A3D",
         places=[("1st", 10000, None, "trophy", 0, 200), ("2nd", 3000, "MacBook Air", "laptop", 1100, 80), ("3rd", 1500, "iPad Air", "tablet", 600, 40),
                 ("4th", 0, "iPhone Pro", "phone", 1100, 22), ("5th", 0, "iPhone Pro", "phone", 1100, 22)] + [(f"{n}th", 0, "AirPods Pro", "buds", 250, 5) for n in range(6, 11)],
         mvp=dict(usdt=200, gift="Apple Watch SE", icon="watch", value=250, min=10)),
    dict(slug="okx", path="cup/okx/", ex="OKX", code="CUP-OKX", fmt="solo", tag="Solo Sprint",
         title=("OKX", "Solo Sprint."), card="Just you. Ten traders, one leaderboard.",
         ref="https://www.okx.com/join/96335797", refnote="invite code 96335797", rebate=40,
         a="#E6E9EF", a2="#FFFFFF", a3="#8E96A3", ink="#0A0B0D", b2="#3B82F6", b3="#9CA3AF",
         places=[("1st", 3000, None, "trophy", 0, 60), ("2nd", 1500, None, "usdt", 0, 30), ("3rd", 500, "iPad Air", "tablet", 600, 22),
                 ("4th", 0, "Apple Watch SE", "watch", 250, 5), ("5th", 0, "Apple Watch SE", "watch", 250, 5)] + [(f"{n}th", 100, None, "usdt", 0, 2) for n in range(6, 11)]),
    dict(slug="bitget", path="cup/bitget/", ex="Bitget", code="CUP-BITGET", fmt="duo", team=(2, 2), tag="Duo Cup",
         title=("Bitget", "Duo Cup."), card="Bring one friend. Pairs only.",
         ref="https://partner.bitget.com/bg/1VTF34", refnote="referral code AU19EC", rebate=40,
         a="#22D3E6", a2="#A5F3FC", a3="#0E7490", ink="#04141A", b2="#2563EB", b3="#14B8A6",
         places=[("1st", 4000, None, "trophy", 0, 80), ("2nd", 2000, None, "usdt", 0, 40), ("3rd", 0, "MacBook Air", "laptop", 1100, 22)]
                + [(f"{n}th", 0, "AirPods Pro", "buds", 250, 5) for n in range(4, 7)]),
    dict(slug="gate", path="cup/gate/", ex="Gate", code="CUP-GATE", fmt="heats", tag="Weekly Heats",
         title=("Gate", "Weekly Heats."), card="Four short races. Miss one, win the next.",
         ref="https://www.gate.com/share/vfffufhw", refnote="the Perpline Gate link", rebate=50,
         a="#6B8CFF", a2="#C7D2FE", a3="#3346B8", ink="#FFFFFF", b2="#22D3EE", b3="#A855F7",
         heats=[("Heat 1", "1–7 Jan"), ("Heat 2", "8–14 Jan"), ("Heat 3", "15–21 Jan"), ("Heat 4", "22–31 Jan")],
         places=[("1st", 1000, None, "trophy", 0, 20), ("2nd", 500, None, "usdt", 0, 10), ("3rd", 0, "AirPods Pro", "buds", 250, 5)],
         grand=dict(usdt=1000, min=60)),
    dict(slug="bitunix", path="cup/bitunix/", ex="Bitunix", code="CUP-BITUNIX", fmt="milestones", tag="Newcomer Cup",
         title=("Bitunix", "Newcomer Cup."), card="New accounts only. Hit a target, claim a prize.",
         ref="https://www.bitunix.com/register?vipCode=Lbya", refnote="vip code Lbya", rebate=55,
         a="#A3E635", a2="#D9F99D", a3="#4D7C0F", ink="#0B1203", b2="#10B981", b3="#FACC15",
         steps=[(3, 100, None, "usdt", 0, 20), (10, 250, "AirPods Pro", "buds", 250, 10), (30, 400, "iPhone Pro", "phone", 1100, 3), (60, 1500, "MacBook Air", "laptop", 1100, 2)]),
    dict(slug="blofin", path="cup/blofin/", ex="BloFin", code="CUP-BLOFIN", fmt="team", team=(3, 5), tag="Squad Cup",
         title=("BloFin", "Squad Cup."), card="Squads of 3 to 5. Bigger team, bigger push.",
         ref="https://blofin.com/register?breferral_code=9mqzvd", refnote="referral code 9mqzvd", rebate=55,
         a="#FF8A1F", a2="#FFD0A1", a3="#B4530A", ink="#140700", b2="#EF4444", b3="#F59E0B",
         places=[("1st", 5000, None, "trophy", 0, 100), ("2nd", 1500, "iPad Air", "tablet", 600, 42), ("3rd", 1000, "AirPods Pro", "buds", 250, 25)]
                + [(f"{n}th", 0, "Apple Watch SE", "watch", 250, 5) for n in range(4, 9)]),
]


def pool(c):
    if c["fmt"] == "milestones":
        return sum((u + g) * n for _, u, _, _, g, n in c["steps"])
    p = sum(u + g for _, u, _, _, g, _ in c["places"])
    if c["fmt"] == "heats":
        p = p * len(c["heats"]) + c["grand"]["usdt"]
    if c.get("mvp"):
        p += c["mvp"]["usdt"] + c["mvp"]["value"]
    return p


def top(c):
    if c["fmt"] == "milestones":
        m, u, g, _, gv, _ = c["steps"][-1]
        return u + gv, m, (f"{u:,} USDT + {g}" if g else f"{u:,} USDT")
    pl = c["places"][0]
    return pl[1] + pl[4], pl[5], prize_txt(pl[1], pl[2])


def prize_txt(u, g):
    if u and g:
        return f"{u:,} USDT + {g}"
    return f"{u:,} USDT" if u else g


def series_total():
    return sum(pool(c) for c in CUPS)


def unit(c):
    return {"team": "team", "duo": "pair", "solo": "trader", "heats": "trader", "milestones": "trader"}[c["fmt"]]


CSS = open(__file__.replace("cups.py", "cups_base.css")).read() + r"""
@property --ang{syntax:'<angle>';inherits:false;initial-value:0deg}
@keyframes ang{to{--ang:360deg}}
.tile:after,.sc:after,.heat:after,.mile:after,.cs .wrap>div:after{content:"";position:absolute;inset:0;border-radius:inherit;padding:1px;pointer-events:none;background:conic-gradient(from var(--ang),transparent 0 55%,var(--c,var(--a)) 72%,var(--a2) 78%,transparent 92%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;animation:ang 5s linear infinite;opacity:0;transition:opacity .5s}
.tile:hover:after,.sc:hover:after,.heat:hover:after,.mile:hover:after,.tile.big:after,.sc.me:after,.cs .wrap>div:hover:after{opacity:1}
.cs .wrap>div{position:relative}
.cstage .gl{position:absolute;inset:-18%;z-index:2;-webkit-mask-image:radial-gradient(closest-side,#000 72%,transparent 100%);mask-image:radial-gradient(closest-side,#000 72%,transparent 100%)}
.cstage .gl canvas{width:100%!important;height:100%!important;display:block}
.cstage.gl-on .trophy,.cstage.gl-on .orbit,.cstage.gl-on .glow{display:none}
.cstage.gl-on .ring{opacity:.55}
.hubstage{max-width:640px}
.live{display:inline-flex;align-items:center;gap:8px;margin-left:12px;padding:5px 10px;border-radius:99px;background:color-mix(in srgb,var(--a) 14%,transparent);color:var(--a);font-size:10.5px;letter-spacing:.2em}
.live:before{content:"";width:7px;height:7px;border-radius:50%;background:var(--a);box-shadow:0 0 0 0 var(--a);animation:ping 1.6s infinite}
@keyframes ping{0%{box-shadow:0 0 0 0 color-mix(in srgb,var(--a) 70%,transparent)}100%{box-shadow:0 0 0 10px transparent}}
.ch h1 .ln:first-child span{background:linear-gradient(180deg,#fff 30%,#bdb6a3);-webkit-background-clip:text;background-clip:text;color:transparent}
.ch .spot{z-index:0;position:absolute;inset:0;pointer-events:none;background:radial-gradient(600px circle at var(--sx,70%) var(--sy,30%),color-mix(in srgb,var(--a) 12%,transparent),transparent 60%);transition:background .2s}
@media (prefers-reduced-motion:reduce){.tile:after,.sc:after,.heat:after,.mile:after{animation:none}}

.heats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:44px}
@media (max-width:1000px){.heats{grid-template-columns:1fr 1fr}}@media (max-width:600px){.heats{grid-template-columns:1fr}}
.heat{position:relative;border-radius:24px;padding:24px;background:#121115;border:1px solid var(--ln);overflow:hidden}
.heat .hd{display:flex;justify-content:space-between;align-items:baseline}
.heat .hd b{font-family:var(--display);font-weight:400;font-size:34px;color:#fff}
.heat .hd small{font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--a)}
.heat .st{font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--so);margin-top:4px}
.heat .st.live{color:var(--a)}.heat .st.live:before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--a);margin-right:8px;animation:pulse 1.4s infinite}
.heat ol{list-style:none;margin:18px 0 0;padding:0;display:grid;gap:10px}
.heat li{display:flex;justify-content:space-between;gap:10px;padding:10px 12px;border-radius:12px;background:rgba(255,255,255,.04);font-size:14px}
.heat li span{color:var(--so)}.heat li b{color:#fff;font-weight:500;text-align:right}
.heat li em{display:block;font-style:normal;font-size:11.5px;color:var(--so);text-align:right}
.heat .tl{height:4px;border-radius:99px;background:rgba(255,255,255,.08);margin-top:18px;overflow:hidden}.heat .tl i{display:block;height:100%;width:var(--p,0%);background:var(--a)}
.grand{margin-top:14px;border-radius:24px;padding:26px 30px;display:flex;flex-wrap:wrap;gap:20px;align-items:center;justify-content:space-between;background:radial-gradient(120% 140% at 100% 0%,color-mix(in srgb,var(--a) 30%,transparent),transparent 60%),#121115;border:1px solid color-mix(in srgb,var(--a) 35%,transparent)}
.grand b{font-family:var(--display);font-weight:400;font-size:clamp(28px,3.4vw,44px);color:#fff}
.grand small{display:block;font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:var(--a);margin-bottom:6px}
.grand p{margin:0;color:var(--so);max-width:46ch}
.miles{position:relative;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:50px}
.miles:before{content:"";position:absolute;left:0;right:0;top:34px;height:2px;background:rgba(255,255,255,.08)}
.miles:after{content:"";position:absolute;left:0;top:34px;height:2px;width:0;background:linear-gradient(90deg,var(--a3),var(--a2));box-shadow:0 0 18px var(--a);transition:width 2.2s cubic-bezier(.16,1,.3,1) .3s}
.miles.in:after{width:100%}
@media (max-width:900px){.miles{grid-template-columns:1fr 1fr}.miles:before,.miles:after{display:none}}@media (max-width:560px){.miles{grid-template-columns:1fr}}
.mile{position:relative;z-index:1;border-radius:24px;padding:22px;background:#121115;border:1px solid var(--ln);display:flex;flex-direction:column;gap:10px}
.mile .dot{width:68px;height:68px;margin-top:-56px;border-radius:50%;display:grid;place-items:center;background:#08080A;border:2px solid var(--a);color:var(--a);font-family:var(--display);font-size:22px;box-shadow:0 0 0 8px #08080A,0 0 30px color-mix(in srgb,var(--a) 50%,transparent)}
.mile b{font-family:var(--display);font-weight:400;font-size:clamp(24px,2.4vw,30px);line-height:1.1;color:#fff}
.mile small{font-size:13px;color:var(--so)}
.mile .seat{display:flex;gap:4px;flex-wrap:wrap;margin-top:auto}.mile .seat i{width:9px;height:9px;border-radius:3px;background:color-mix(in srgb,var(--a) 70%,transparent)}
.mile .seat-l{font-size:11.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--a)}
.series{padding-block:clamp(56px,7vw,96px);border-top:1px solid var(--ln)}
.series .g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:26px}
@media (max-width:900px){.series .g{grid-template-columns:1fr 1fr}}@media (max-width:560px){.series .g{grid-template-columns:1fr}}
.sc{position:relative;display:flex;flex-direction:column;gap:8px;padding:22px;border-radius:20px;background:#121115;border:1px solid var(--ln);text-decoration:none;overflow:hidden;transition:transform .4s cubic-bezier(.16,1,.3,1),border-color .4s}
.sc:before{content:"";position:absolute;right:-60px;top:-60px;width:180px;height:180px;border-radius:50%;background:radial-gradient(circle,var(--c),transparent 65%);opacity:.35;transition:opacity .4s,transform .6s}
.sc:hover{transform:translateY(-4px);border-color:color-mix(in srgb,var(--c) 55%,transparent)}.sc:hover:before{opacity:.6;transform:scale(1.2)}
.sc .t{display:flex;align-items:center;gap:10px;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--c)}
.sc .t img{width:24px;height:24px;border-radius:7px}
.sc b{font-family:var(--display);font-weight:400;font-size:28px;line-height:1.05;color:#fff}
.sc small{color:var(--so);font-size:13.5px}
.sc .p{margin-top:auto;padding-top:10px;display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid var(--ln)}
.sc .p span{font-size:11.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--so)}.sc .p em{font-style:normal;font-family:var(--display);font-size:24px;color:var(--c)}
.sc.me{outline:1px solid color-mix(in srgb,var(--c) 60%,transparent)}
.hubg .sc{padding:28px;min-height:300px}.hubg .sc b{font-size:clamp(32px,3vw,42px)}
.hubg .sc .big{font-family:var(--display);font-size:clamp(40px,4vw,56px);color:var(--c);line-height:1}
"""

JS = open(__file__.replace("cups.py", "cups_base.js")).read()

TROPHY = ('<svg class="trophy" viewBox="0 0 200 220" aria-hidden="true" fill="none">'
          '<defs><linearGradient id="tg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:var(--a2)"/><stop offset=".45" style="stop-color:var(--a)"/><stop offset="1" style="stop-color:var(--a3)"/></linearGradient>'
          '<linearGradient id="tg2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
          '<path d="M55 20h90v50c0 30-20 52-45 52S55 100 55 70z" fill="url(#tg)"/>'
          '<path d="M72 26h10v44c0 14 6 26 14 32-16-4-24-18-24-32z" fill="url(#tg2)"/>'
          '<path d="M55 34H30c0 28 12 44 30 48M145 34h25c0 28-12 44-30 48" stroke="url(#tg)" stroke-width="9" stroke-linecap="round"/>'
          '<rect x="90" y="120" width="20" height="38" fill="url(#tg)"/><rect x="62" y="156" width="76" height="16" rx="3" fill="url(#tg)"/>'
          '<rect x="50" y="172" width="100" height="28" rx="5" fill="#141318" stroke="url(#tg)" stroke-width="3"/>'
          '<text x="100" y="191" text-anchor="middle" font-family="Georgia,serif" font-size="11" letter-spacing="3" style="fill:var(--a)">2027</text>'
          '<path d="M100 42l7 14 15 2-11 11 3 15-14-7-14 7 3-15-11-11 15-2z" fill="#08080A" opacity=".45"/></svg>')


def theme(c):
    return f"--a:{c['a']};--a2:{c['a2']};--a3:{c['a3']};--ink:{c['ink']};--b2:{c['b2']};--b3:{c['b3']}"


def _need(m, top_min, label):
    return f'<div class="need"><div class="lb">{label}<em>{m}M USDT</em></div><div class="tr"><i style="--w:{max(4, m / top_min * 100):.0f}%"></i></div></div>'


def _race_prizes(c, esc):
    places = c["places"]
    top_min = places[0][5]
    who = {"team": "Team volume needed", "duo": "Pair volume needed", "solo": "Your volume needed"}[c["fmt"]]
    p1 = places[0]
    t = [f'<div class="tile big rv"><div class="pl"><span>1st</span>{icon("trophy")}</div><small>Champion {unit(c)} · {"all in USDT" if not p1[2] else ""}</small><b>{esc(prize_txt(p1[1], p1[2]))}</b>{_need(p1[5], top_min, who)}<small>Reach {p1[5]}M USDT of futures volume and finish first.</small></div>']
    # group identical consecutive places
    groups, i = [], 1
    while i < len(places):
        j = i
        while j + 1 < len(places) and places[j + 1][1:] == places[i][1:]:
            j += 1
        groups.append((i, j))
        i = j + 1
    for k, (i, j) in enumerate(groups):
        pl, u, g, ic, gv, m = places[i]
        lbl = pl if i == j else f"{i + 1}–{j + 1}"
        sub = (f'<small>or {gv:,} USDT{" each" if i != j else ""}</small>' if g and not u else (f'<small>each</small>' if i != j else ''))
        t.append(f'<div class="tile rv" style="--i:{k + 1}"><div class="pl"><span>{lbl}</span>{icon(ic)}</div><b>{esc(prize_txt(u, g)).replace(" + ", "<br>+ ")}</b>{sub}{_need(m, top_min, who)}</div>')
    if c.get("mvp"):
        mv = c["mvp"]
        t.append(f'<div class="tile wide rv"><div class="pl"><span>MVP</span>{icon(mv["icon"])}</div><small>The single trader with the most volume on any team</small><b>{mv["gift"]} + {mv["usdt"]} USDT</b>{_need(mv["min"], top_min, "Personal volume needed")}</div>')
    t.append(f'<div class="tile wide rv"><div class="pl"><span>+{c["rebate"]}%</span>{icon("usdt")}</div><small>Every trader, every week, win or not</small><b>Your fee rebate keeps running</b><small>Perpline sends {c["rebate"]}% of your {c["ex"]} trading fees back in USDT every week during the Cup.</small></div>')
    rows = "".join(f'<div class="r"><span>{pl}</span><div class="bar"><i style="--w:{max(2.5, m / top_min * 100):.1f}%;--d:{i}"></i><b>{esc(prize_txt(u, g))}</b></div><em>{m}M</em></div>' for i, (pl, u, g, ic, gv, m) in enumerate(places))
    return f'<div class="bento">{"".join(t)}</div><div class="lad rv"><h4>The volume ladder</h4><p>Minimum futures volume for each place. Rank first but fall short of {top_min}M, and you take the highest prize whose target you did reach.</p>{rows}</div>'


def _heats_prizes(c, esc):
    hs = []
    for k, (name, dates) in enumerate(c["heats"]):
        li = "".join(f'<li><span>{pl}</span><div><b>{esc(prize_txt(u, g))}</b><em>min {m}M{" · or " + format(gv, ",") + " USDT" if g else ""}</em></div></li>' for pl, u, g, ic, gv, m in c["places"])
        hs.append(f'<div class="heat rv" style="--i:{k}" data-heat="{k}"><div class="hd"><b>{name}</b><small>{dates}</small></div><div class="st">Upcoming</div><ol>{li}</ol><div class="tl"><i></i></div></div>')
    g = c["grand"]
    return (f'<div class="heats">{"".join(hs)}</div>'
            f'<div class="grand rv"><div><small>Grand champion</small><b>+{g["usdt"]:,} USDT</b></div><p>The trader with the most volume across all four heats, at least {g["min"]}M in total, wins on top of any heat prizes.</p></div>'
            f'<div class="tile wide rv" style="margin-top:14px"><div class="pl"><span>+{c["rebate"]}%</span>{icon("usdt")}</div><b>Your fee rebate keeps running</b><small>Perpline sends {c["rebate"]}% of your {c["ex"]} trading fees back in USDT every week.</small></div>')


def _miles_prizes(c, esc):
    ms = []
    for k, (m, u, g, ic, gv, n) in enumerate(c["steps"]):
        seats = "".join("<i></i>" for _ in range(min(n, 20)))
        ms.append(f'<div class="mile rv" style="--i:{k}"><span class="dot">{m}M</span><b>{esc(prize_txt(u, g))}</b><small>{"or " + format(u + gv, ",") + " USDT in total" if g else "paid in USDT"}</small><span class="seat-l">First {n} traders</span><div class="seat">{seats}</div></div>')
    return (f'<div class="miles">{"".join(ms)}</div>'
            f'<div class="lad rv"><h4>How the steps work</h4><p>You receive the highest step you reach while places on it are left. If that step is full, you get the next step down that still has a place. Places go in the order traders reach the volume, as shown in the partner report. Only accounts opened through Perpline from 23 December 2026 to 31 January 2027 can take part.</p></div>')


def _rules(c, config, tg_dm, esc):
    ex, fmt = c["ex"], c["fmt"]
    r = [("Who runs this", f"{config['brand']}. All prizes are paid by {config['brand']} from our partner commission. The Cup is not organised, sponsored or endorsed by {ex}."),
         ("Cup period", f"{PERIOD}. Registration is open {REG}. Volume from the whole Cup period counts for entries registered in time."),
         ("Who can join", f"Anyone 18 or over whose {ex} account was opened through Perpline ({c['refnote']}) and who lives where {ex} serves users. Residents of the Republic of Korea, the United States, Hong Kong, the United Kingdom, the EU/EEA and Singapore cannot take part, and nor can residents of any sanctioned country or of any place where {ex} does not serve users or restricts affiliate promotion.")]
    if fmt in ("team", "duo"):
        lo, hi = c["team"]
        size = f"exactly {lo} members" if lo == hi else f"{lo} to {hi} members"
        r.append(("Teams", f"{size}. One person, one account, one team. The captain registers the team on Telegram with the team name and every member's UID. Nobody can move between teams after registration closes."))
        r.append(("Who counts in a team", f"A member counts only after trading at least 1M USDT, and a team needs at least {lo} counting members to place. Ties go to the team that reached the volume first."))
    if fmt in ("team", "duo", "solo"):
        line = "; ".join(f"{pl}: {prize_txt(u, g)} (minimum {m}M)" for pl, u, g, ic, gv, m in c["places"])
        r.append(("Ranking and minimum volume", f"Ranked by total USDT-margined futures volume on {ex} during the Cup period, as shown in {ex}'s partner report to Perpline. {line}. "
                  "An entry receives the prize for its rank only if it reached that place's minimum; otherwise it receives the highest remaining prize whose minimum it did reach. Prizes nobody qualifies for are not awarded."))
    if fmt == "heats":
        hs = ", ".join(f"{n} ({d})" for n, d in c["heats"])
        line = "; ".join(f"{pl}: {prize_txt(u, g)} (minimum {m}M in that heat)" for pl, u, g, ic, gv, m in c["places"])
        r.append(("Heats", f"Four separate races: {hs}, all in UTC. Each heat ranks traders by their own futures volume inside that heat. {line}. A trader can win in more than one heat. Grand champion: most volume across all four heats, at least {c['grand']['min']}M, +{c['grand']['usdt']:,} USDT."))
    if fmt == "milestones":
        line = "; ".join(f"{m}M: {prize_txt(u, g)} for the first {n} traders" for m, u, g, ic, gv, n in c["steps"])
        r.append(("Steps", f"{line}. Each trader receives one step only, the highest they reach while places on it remain; if it is full, the next step down that has a place. Only accounts opened through Perpline from 23 December 2026 to 31 January 2027 qualify."))
    if c.get("mvp"):
        mv = c["mvp"]
        r.append(("Cup MVP", f"The single member, on any team, with the most futures volume, provided it is at least {mv['min']}M USDT: an {mv['gift']} and {mv['usdt']} USDT."))
    r += [("Prizes and payout", f"USDT {PAYOUT}, to {ex} UIDs or wallets you give us. Every gift can be taken as its listed USDT value instead. Gifts ship within 30 days after the Cup to countries we can deliver to; otherwise we pay the USDT value. Team prizes go to the captain or are split as the captain tells us in writing."),
          ("One cup per exchange", "You can enter cups on different exchanges at the same time, each with the account you opened through Perpline on that exchange."),
          ("Fair play", "Wash trading, trading between your own or linked accounts, several accounts per person, or offsetting positions opened only to build volume remove the entry. We may ask for proof, and our check of the partner report is final."),
          ("Taxes", "Winners are responsible for any tax on prizes in their own country."),
          ("Changes", f"If {ex} changes its partner terms we may change or end the Cup; any change is posted on this page first. A change never reduces a prize that an entry had already qualified for before the change was posted."),
          ("Risk", "Leveraged futures can lose all of your margin quickly. Never trade more than you can afford to lose to chase a prize.")]
    return "".join(f"<details><summary>{esc(k)}</summary><p>{v}</p></details>" for k, v in r)


def _series(c, pre, logo):
    cards = []
    for o in CUPS:
        lg = logo(dict(slug=o["slug"], name=o["ex"]), pre, "x") or ""
        img = lg.replace('<span class="x">', '').replace('</span>', '')
        tv, tm, tt = top(o)
        cards.append(f'<a class="sc{" me" if o is c else ""}" href="{pre}{o["path"]}" style="--c:{o["a"]}"><span class="t">{img}{o["ex"]} · {o["tag"]}</span><b>{o["title"][1].rstrip(".")}</b><small>{o["card"]}</small><span class="p"><span>Top prize</span><em>{tt}</em></span></a>')
    return "".join(cards)


def build_cup(c, head, header, footer, esc, common_js, config, tg_dm, fab, logo):
    pre = config["domain"] + "/"
    P = pool(c)
    tv, tmin, tt = top(c)
    fmt = c["fmt"]
    team_word = {"team": f"Build a team of {c.get('team', (0, 0))[0]} to {c.get('team', (0, 0))[1]} traders", "duo": "Pair up with one other trader", "solo": "Trade on your own",
                 "heats": "Race in four weekly heats", "milestones": "Open a new account through Perpline"}[fmt]
    if fmt == "heats":
        lede = f"{team_word} on {c['ex']} futures. Each heat pays its own top three, up to {c['places'][0][1]:,} USDT a week, and the biggest trader of the month adds {c['grand']['usdt']:,} USDT. {P:,} USDT in all."
        champ = f'<b>{c["places"][0][1]:,} USDT</b><small>every week · {c["places"][0][5]}M to win a heat</small>'
    elif fmt == "milestones":
        lede = f"{team_word} on {c['ex']} and trade futures in January. Hit 3M, 10M, 30M or 60M and claim a prize while places last, up to {tt}. Up to {P:,} USDT in all."
        champ = f'<b>{esc(tt)}</b><small>top step · {tmin}M · first {c["steps"][-1][5]}</small>'
    else:
        lede = f"{team_word} on {c['ex']} futures through January. Hit {tmin}M USDT and finish first for {tt}. {len(c['places'])} places{' and one MVP' if c.get('mvp') else ''} share {P:,} USDT in cash and gifts."
        champ = f'<b>{esc(tt)}</b><small>to the champion {unit(c)} · {tmin}M to win</small>'
    if fmt == "heats":
        prizes = _heats_prizes(c, esc)
        h2 = "Four races. <em>Four chances.</em>"
    elif fmt == "milestones":
        prizes = _miles_prizes(c, esc)
        h2 = "Hit a target. <em>Claim a prize.</em>"
    else:
        prizes = _race_prizes(c, esc)
        h2 = "Cash at the top. <em>Gifts all the way down.</em>"
    n_prizes = {"heats": len(c.get("heats", [])) * 3 + 1, "milestones": sum(s[5] for s in c.get("steps", []))}.get(fmt, len(c.get("places", [])) + (1 if c.get("mvp") else 0))
    stats = [(tv if fmt != "milestones" else c["steps"][-1][1] + c["steps"][-1][4], "", "USDT top prize"), (tmin, "<em>M</em>", "volume for the top prize"), (P, "", "USDT prize pool"), (n_prizes, "", "prizes to win")]
    stats_html = "".join(f'<div class="rv" style="--i:{i}"><b data-count="{v}" data-suf="{esc(s)}">{v:,}{s}</b><small>{l}</small></div>' for i, (v, s, l) in enumerate(stats))
    mq_items = [tt, f"{tmin}M to win" if fmt != "milestones" else "New accounts only", c["tag"], f"{P:,} USDT pool", "MacBook Air", "iPad Air", "iPhone Pro", "AirPods Pro", MONTH]
    mq = "".join(f"<span>{esc(x)}</span>" for x in mq_items) * 2
    reg_fields = {"team": "Team name: \nCaptain UID: \nMember UIDs: ", "duo": "Pair name: \nUID 1: \nUID 2: ", "solo": "UID: ", "heats": "UID: ", "milestones": "UID: "}[fmt]
    tmpl = f"{c['code']}\n{reg_fields}\n(account opened through the Perpline {c['ex']} link)"
    from urllib.parse import quote
    msg_url = tg_dm + "?text=" + quote(f"{c['code']}\n{reg_fields}")
    who_reg = "The captain sends" if fmt in ("team", "duo") else "Send"
    steps = [("Open " + c["ex"] + " through Perpline", f'Sign up with <a href="{c["ref"]}" target="_blank" rel="sponsored noopener">our {c["ex"]} link</a>{" (every member)" if fmt in ("team", "duo") else ""}. Accounts opened another way can\'t count.'),
             ({"team": "Build your team", "duo": "Find your partner", "solo": "Pick your pace", "heats": "Pick your heats", "milestones": "Choose a target"}[fmt],
              {"team": f"{c['team'][0]} to {c['team'][1]} traders. Pick a captain and a name." if fmt == "team" else "",
               "duo": "Exactly two traders. Pick a pair name.", "solo": "No team needed. Your own volume is your score.",
               "heats": "Every heat is a fresh race. Join one, two or all four.", "milestones": "3M, 10M, 30M or 60M. Places on each step are limited."}[fmt]),
             ("Register on Telegram", f'{who_reg} {c["code"]} and the UID{"s" if fmt in ("team", "duo") else ""} to <a href="{tg_dm}" target="_blank" rel="noopener">@{esc(config["telegram_dm"])}</a> by 20 January.'),
             ("Trade in January", f"Futures volume from 1 to 31 January counts. Results and payouts {PAYOUT}.")]
    steps_html = "".join(f'<div class="rv" style="--i:{i}"><b>0{i + 1}</b><h3>{h}</h3><p>{p}</p></div>' for i, (h, p) in enumerate(steps))
    good = [f"Ranking uses {c['ex']} futures volume from the partner report, so nobody sends screenshots.",
            f"Your {c['rebate']}% fee rebate keeps coming every week during the Cup.",
            "You can enter cups on other exchanges at the same time.",
            "Not open to residents of Korea, the US, Hong Kong, the UK, the EU/EEA, Singapore or sanctioned countries."]
    data = dict(start=START, end=END, dot=c["a"], heats=[["2027-01-01", "2027-01-08"], ["2027-01-08", "2027-01-15"], ["2027-01-15", "2027-01-22"], ["2027-01-22", "2027-02-01"]] if fmt == "heats" else None)
    body = f"""<!--BODY-->{header(pre)}<main class="cu" style="{theme(c)}">
<section class="ch"><span class="spot"></span><span class="blob b1"></span><span class="blob b2"></span><span class="blob b3"></span><div class="grid"></div><canvas aria-hidden="true"></canvas><div class="wrap">
 <div>
  <span class="k fi"><i></i>{MONTH} · {c['ex']} Futures · {c['tag']}<span class="live">Registration open</span></span>
  <h1><span class="ln"><span>{esc(c['title'][0])}</span></span><span class="ln"><span>{esc(c['title'][1])}</span></span></h1>
  <div class="champ fi">{icon('trophy')}<div>{champ}</div></div>
  <p class="lede fi">{lede}</p>
  <div class="crow fi"><div><div class="cd-l" id="cdL">Cup starts in</div><div class="cd" id="cd"></div></div>
  <div style="display:flex;gap:12px;flex-wrap:wrap"><a class="yb" href="{c['ref']}" target="_blank" rel="sponsored noopener" data-place="cup_{c['slug']}_hero">Open {c['ex']} account →</a><a class="yb ln" href="#join">How to enter</a></div></div>
 </div>
 <div class="cstage fi" aria-hidden="true" style="animation-delay:.3s"><span class="glow"></span><span class="ring"></span><span class="ring r2"></span>{TROPHY}<div class="orbit"><i>T</i><i>T</i><i>T</i></div><div class="gl" data-mode="single" data-accent="{c['a']}"></div></div>
</div></section>
<div class="cmq" aria-hidden="true"><div class="t">{mq}</div></div>
<div class="cmq mq2" aria-hidden="true"><div class="t">{mq}</div></div>
<section class="cs"><div class="wrap">{stats_html}</div></section>
<section class="cp"><div class="wrap">
  <span class="k rv"><i></i>Prizes</span>
  <h2 class="rv">{h2}</h2>
  <p class="sub rv">Every prize has its own volume target. Every gift can be taken as USDT instead.</p>
  {prizes}
</div></section>
<section class="cf" id="join"><div class="wrap">
  <span class="k rv"><i></i>How to enter</span><h2 class="rv">Four steps to the Cup.</h2>
  <div class="g">{steps_html}</div>
  <div class="acts rv"><a class="yb" href="{c['ref']}" target="_blank" rel="sponsored noopener" data-place="cup_{c['slug']}_steps">Open {c['ex']} account →</a><a class="yb ln" href="{msg_url}" target="_blank" rel="noopener">Register on Telegram</a></div>
</div></section>
<section class="ct"><div class="wrap cin">
  <div class="rv"><span class="k"><i></i>Registration message</span><h2>Copy, fill in, send.</h2>
    <p class="sub">Send this to <a href="{tg_dm}" target="_blank" rel="noopener">@{esc(config['telegram_dm'])}</a>. We reply to confirm your entry, usually within a day.</p>
    <div class="msg" id="tmpl">{esc(tmpl)}</div>
    <div style="margin-top:16px"><button type="button" id="cpy" class="yb ln">Copy message</button></div></div>
  <div class="card rv" style="--i:1"><h4>Good to know</h4><ul>{''.join(f'<li>{esc(x)}</li>' for x in good)}</ul></div>
</div></section>
<section class="series"><div class="wrap">
  <span class="k rv"><i></i>{MONTH} Cup Series</span><h2 class="rv">Six cups. <em>Pick your race.</em></h2>
  <div class="g">{_series(c, pre, logo)}</div>
  <p class="sub" style="margin-top:20px"><a href="{pre}cups/" style="text-decoration:underline;text-underline-offset:3px">See the whole series →</a></p>
</div></section>
<section class="cr" id="rules"><div class="wrap">
  <span class="k"><i></i>The fine print</span><h2>Cup rules</h2>
  {_rules(c, config, tg_dm, esc)}
  <p class="fine">Cup ID cup-2027-01-{c['slug']}. Join <a href="{config['telegram_group_url']}" target="_blank" rel="noopener">{esc(config['telegram_group_name'])}</a> on Telegram for standings updates.</p>
</div></section>
</main>{footer(pre)}{fab}<script>{common_js}btcPill();</script><script src="{pre}assets/cups/three.min.js" defer></script><script src="{pre}assets/cups/room-env.js" defer></script><script src="{pre}assets/cups/cups3d.js?v=3" defer></script><script>window.__CUP={json.dumps(data)};{JS}</script>"""
    title = f"{c['ex']} {c['tag']}: {tt} top prize, {MONTH} | {config['brand']}"
    desc = f"{MONTH} {c['tag'].lower()} on {c['ex']} Futures by Perpline: {P:,} USDT in prizes, top prize {tt}. Sign up through Perpline and register on Telegram."
    return head(title, desc, pre + c["path"]) + f"<style>{CSS}</style>" + body


def build_hub(head, header, footer, esc, common_js, config, tg_dm, fab, logo):
    pre = config["domain"] + "/"
    T = series_total()
    cards = []
    for i, o in enumerate(CUPS):
        lg = logo(dict(slug=o["slug"], name=o["ex"]), pre, "x") or ""
        img = lg.replace('<span class="x">', '').replace('</span>', '')
        tv, tm, tt = top(o)
        cards.append(f'<a class="sc rv" href="{pre}{o["path"]}" style="--c:{o["a"]};--i:{i}"><span class="t">{img}{o["ex"]} · {o["tag"]}</span><b>{o["title"][1].rstrip(".")}</b><small>{o["card"]}</small><span class="big">{tt}</span><small>top prize · {tm}M · pool {pool(o):,} USDT</small><span class="p"><span>Enter the cup</span><em>→</em></span></a>')
    data = dict(start=START, end=END, dot="#F0B90B")
    y = CUPS[0]
    body = f"""<!--BODY-->{header(pre)}<main class="cu" style="{theme(y)};--b2:#22D3E6;--b3:#FF8A1F">
<section class="ch"><span class="spot"></span><span class="blob b1"></span><span class="blob b2"></span><span class="blob b3"></span><div class="grid"></div><canvas aria-hidden="true"></canvas><div class="wrap">
 <div>
  <span class="k fi"><i></i>{MONTH} · 6 exchanges · 6 formats<span class="live">Registration open</span></span>
  <h1><span class="ln"><span>The Cup</span></span><span class="ln"><span>Series.</span></span></h1>
  <div class="champ fi">{icon('trophy')}<div><b>{T:,} USDT</b><small>in cash and gifts across six cups</small></div></div>
  <p class="lede fi">One month, six trading cups: a team cup on Binance, a solo sprint on OKX, a duo cup on Bitget, weekly heats on Gate, a newcomer cup on Bitunix and a squad cup on BloFin. Enter one or all six.</p>
  <div class="crow fi"><div><div class="cd-l" id="cdL">Cups start in</div><div class="cd" id="cd"></div></div>
  <div style="display:flex;gap:12px;flex-wrap:wrap"><a class="yb" href="#cups">Pick your cup ↓</a><a class="yb ln" href="{tg_dm}" target="_blank" rel="noopener">Ask on Telegram</a></div></div>
 </div>
 <div class="cstage hubstage fi" aria-hidden="true" style="animation-delay:.3s"><span class="glow"></span><span class="ring"></span><span class="ring r2"></span>{TROPHY}<div class="orbit"><i>T</i><i>T</i><i>T</i></div><div class="gl" data-mode="ring" data-accent="#F0B90B" data-colors="{','.join(o['a'] for o in CUPS)}"></div></div>
</div></section>
<div class="cmq" aria-hidden="true"><div class="t">{''.join(f'<span>{o["ex"]} {o["tag"]}</span>' for o in CUPS) * 2}</div></div>
<section class="series" id="cups" style="border-top:0"><div class="wrap">
  <span class="k rv"><i></i>Six cups</span><h2 class="rv">Pick your race.</h2>
  <p class="sub rv">Every cup has its own format, prizes and volume targets. Prizes are only paid when the target is reached, and your weekly fee rebate keeps running in every cup.</p>
  <div class="g hubg">{''.join(cards)}</div>
</div></section>
<section class="cf"><div class="wrap">
  <span class="k rv"><i></i>Same for every cup</span><h2 class="rv">How it works.</h2>
  <div class="g">
   <div class="rv"><b>01</b><h3>Sign up through Perpline</h3><p>Use the Perpline link for that exchange. Accounts opened another way can't count.</p></div>
   <div class="rv" style="--i:1"><b>02</b><h3>Register on Telegram</h3><p>Send the cup code and your UID to <a href="{tg_dm}" target="_blank" rel="noopener">@{esc(config['telegram_dm'])}</a> by 20 January.</p></div>
   <div class="rv" style="--i:2"><b>03</b><h3>Trade in January</h3><p>Futures volume from 1 to 31 January, taken from each exchange's partner report.</p></div>
   <div class="rv" style="--i:3"><b>04</b><h3>Get paid</h3><p>USDT {PAYOUT}; gifts ship within 30 days. Winners are responsible for any tax on prizes in their own country. Each cup page has the full rules.</p></div>
  </div>
</div></section>
</main>{footer(pre)}{fab}<script>{common_js}btcPill();</script><script src="{pre}assets/cups/three.min.js" defer></script><script src="{pre}assets/cups/room-env.js" defer></script><script src="{pre}assets/cups/cups3d.js?v=3" defer></script><script>window.__CUP={json.dumps(data)};{JS}</script>"""
    title = f"{MONTH} Cup Series: six trading cups, {T:,} USDT in prizes | {config['brand']}"
    desc = f"Six January trading cups on Binance, OKX, Bitget, Gate, Bitunix and BloFin: {T:,} USDT in cash and gifts. Sign up through Perpline and register on Telegram."
    return head(title, desc, pre + "cups/") + f"<style>{CSS}</style>" + body
