#!/usr/bin/env python3
"""Perpline static site builder.
Edit CONFIG / VENUES below, then run:  python3 build.py
Output goes to ../site/  (upload that folder to Cloudflare Pages).
"""
import json, urllib.parse, html, os, pathlib, datetime, re

OUT = pathlib.Path(__file__).resolve().parent.parent  # repo root = site

# ============ CONFIG ============
CONFIG = {
    "domain": "https://perpline.tech",  # custom domain (Porkbun, 2026-11-05)
    "brand": "Perpline",
    "telegram_dm": "btcbullit1",                # 1:1 support
    "telegram_group_url": "https://t.me/perpline",   # public channel @perpline (11/30, replaces empty private group)
    "telegram_group_name": "Perpline Channel",
    "track_base": "",                          # your Worker URL, e.g. https://perpline-api.xxx.workers.dev  (empty = direct links)
    "form_endpoint": "",                       # same Worker URL (CS form posts here). Empty = opens Telegram
    "fees_checked": "Oct–Nov 2026",
    # 2026-11-24 재확인: OKX 0.02/0.05(공식 11/20)·Bitget 0.02/0.06(공식 11/23)·Gate 0.02/0.05(gate.com 가이드 10/16 갱신)·
    # BingX 0.02/0.05(공식 수수료표)·Bitunix 0.02/0.06(CryptoDaily 2026-06)·Deepcoin 0.04/0.06(CoinGecko) = 기존 값과 같음.
    # BTCC: 2026-11-29 공식 VIP표 확인 → VIP0 0.03/0.055로 수정(11/30). 못 한 것:
    # OrangeX·BloFin(한국에서 공식 페이지 451 차단) → 기존 값 유지, 파트너 매니저 확인 필요.
    # 2026-12-12 Deepcoin 공식 도움말 'USDT contract trading fee calculation'(2026-09-03 갱신): taker 0.06%·maker 0.02%
    #   → CoinGecko 기준 0.04/0.06을 0.02/0.06으로 수정(서이오). 레퍼럴 링크·페이백 55% 그대로.
    "bm_conversion_id": "6ae072e08c8ba13fe33ec70b",  # Bitmedia conversion "Exchange sign-up click" (empty = off)
    "bm_event": "signupclick",
    "edition": "Édition No. 01 · Octobre 2026",
}

# rebate = % of the trading fees the user paid that Perpline returns
# code = referral code shown on the page (None = applied through the link only)
VENUES = [
    dict(slug="binance",  name="Binance",  maker=0.02, taker=0.05, rebate=50, code=None,
         ref="https://www.binance.com/register?ref=15579951",
         note="Regular-user rate. The largest crypto futures market by volume.",
         about="Binance runs the largest crypto futures market by trading volume, with USDT-margined and coin-margined perpetuals in one account. A regular user pays 0.02% maker and 0.05% taker (10% less when fees are paid in BNB), and our 50% rebate brings the taker fee you actually pay down to 0.025%. Binance is not available in every country, so check that it serves your region before you sign up."),
    dict(slug="btcc",     name="BTCC",     maker=0.03, taker=0.055, rebate=60, code="DDHOR6",
         ref="https://partner.btcc.com/kr/c/DDHOR6",
         note="VIP 0 rate (0.05% taker from 200 USDT). Running since 2011.",
         about="BTCC has been operating since 2011, which makes it one of the oldest names in crypto trading. A new account pays 0.055% taker (0.05% once you hold 200 USDT), and our 60% rebate brings that down to 0.022%, the lowest net taker cost on our list."),
    dict(slug="okx",      name="OKX",      maker=0.02, taker=0.05, rebate=40, code="96335797",
         ref="https://www.okx.com/join/96335797",
         note="Lv.1 rate. Deep BTC liquidity and a full options venue.",
         about="OKX is one of the largest derivatives venues by volume, with perpetuals, dated futures and options in one account. The rate shown is its Lv.1 (entry) fee tier."),
    dict(slug="gate",     name="Gate",     maker=0.02, taker=0.05, rebate=50, code=None,
         ref="https://www.gate.com/share/vfffufhw",
         note="VIP0 rate. One of the widest altcoin futures lists.",
         about="Gate has operated since 2013 and lists one of the widest ranges of altcoin perpetuals. The rate shown is its VIP0 (entry) tier for USDT-margined perpetuals."),
    dict(slug="bingx",    name="BingX",    maker=0.02, taker=0.05, rebate=45, code="8PFSGN",
         ref="https://bingx.com/invite/8PFSGN/",
         note="Copy trading built in alongside standard perps.",
         about="BingX combines standard USDT-margined perpetuals with built-in copy trading, so you can follow other traders' positions from the same account."),
    dict(slug="orangex",  name="OrangeX",  maker=0.02, taker=0.05, rebate=50, code="4htatgs2",
         ref="https://www.orangex.com/register?i=4htatgs2",
         note="Standard 0.02% / 0.05% perpetual rate.",
         about="OrangeX charges the common 0.02% maker / 0.05% taker rate on perpetuals. With our rebate, the taker fee you actually pay drops below most of the market."),
    dict(slug="bitget",   name="Bitget",   maker=0.02, taker=0.06, rebate=40, code="AU19EC",
         ref="https://www.bitget.com/expressly?vipCode=AU19EC&languageType=0",
         note="Fee depends on account level; BGB holders get discounts.",
         about="Bitget is known for copy trading and a large futures market. Fees fall with account level, and holding its BGB token unlocks further discounts."),
    dict(slug="bitunix",  name="Bitunix",  maker=0.02, taker=0.06, rebate=55, code="Lbya",
         ref="https://www.bitunix.com/register?vipCode=Lbya",
         note="Standard 0.02% / 0.06% perpetual rate.",
         about="Bitunix charges 0.02% maker and 0.06% taker on perpetuals. A 55% rebate brings the taker fee you actually pay to 0.027%, cheaper than every listed headline rate."),
    dict(slug="blofin",   name="BloFin",   maker=0.02, taker=0.06, rebate=55, code="9mqzvd",
         ref="https://blofin.com/register?breferral_code=9mqzvd",
         note="Standard 0.02% / 0.06% perpetual rate.",
         about="BloFin charges 0.02% maker and 0.06% taker on perpetuals. With a 55% rebate, your effective taker fee falls to 0.027%."),
    dict(slug="deepcoin", name="Deepcoin", maker=0.02, taker=0.06, rebate=55, code=None,
         ref="https://s.deepcoin.com/jdhaafj",
         note="Standard 0.02% / 0.06% perpetual rate.",
         about="Deepcoin charges 0.02% maker and 0.06% taker on USDT perpetuals. With a 55% rebate, your effective taker fee falls to 0.027%."),
    dict(slug="biconomy", name="Biconomy", maker=None, taker=None, rebate=60, code="W999H2024",
         ref="https://www.biconomy.com/sign-up?r_user_id=W999H2024",
         note="Lists crypto, gold and stock perpetuals.",
         about="Biconomy lists perpetuals on crypto as well as gold and US stock tickers. We could not verify its current published futures fee, so check the fee page after you sign up."),
    dict(slug="crypfine", name="Crypfine", maker=None, taker=None, rebate=60, code="NDVTRSK",
         ref="https://www.crypfine.com/auth/NDVTRSK",
         note="Check the fee schedule on the site.",
         about="Crypfine is the newest venue on our list. We could not verify its current published futures fee, so check the fee schedule on the site before trading."),
]
# 세준 지시(2026-10-29): 레퍼럴 코드는 화면·피드 어디에도 노출하지 않는다. 가입 링크(ref)에 이미 들어 있어 링크로만 가입시킨다.
SHOW_CODES = False
if not SHOW_CODES:
    for _v in VENUES: _v["code"] = None
DEX = []  # same shape; add perp DEX venues here

# Each exchange page gets its own "edition" tone and layout variant
TONES = [
    ("Bleu Klein", "#1F2FA0", "#8C97FF"),
    ("Bordeaux",   "#6B1D2E", "#E08A9B"),
    ("Vert anglais","#1E4A38", "#7FC7A6"),
    ("Noir",       "#111111", "#EDEAE4"),
    ("Ocre",       "#7A5418", "#E2B66A"),
    ("Ardoise",    "#2F3D4C", "#9DB2C8"),
]

# ============ helpers ============
def esc(s): return html.escape(str(s), quote=True)
def pct(v): return "—" if v is None else (f"{v:.3f}".rstrip("0").rstrip(".") + "%")
def net(v, r): return None if v is None else round(v * (1 - r / 100), 4)
LOGO_DIR = OUT / "assets" / "logos"
# official exchange logos (CoinGecko exchange images). A file in assets/logos/<slug>.svg|png|webp overrides these.
LOGOS = {
    "btcc": "https://coin-images.coingecko.com/markets/images/12/large/BTCC-LogoOnly_200x200.png?1722494798",
    "okx": "https://coin-images.coingecko.com/markets/images/96/large/WeChat_Image_20220117220452.png?1706864283",
    "gate": "https://coin-images.coingecko.com/markets/images/60/large/Frame_1.png?1747795534",
    "bingx": "https://coin-images.coingecko.com/markets/images/812/large/YtFwQwJr_400x400.jpg?1706864837",
    "orangex": "https://coin-images.coingecko.com/markets/images/1272/large/Subtract.png?1706865272",
    "bitget": "https://coin-images.coingecko.com/markets/images/540/large/2023-07-25_21.47.43.jpg?1706864507",
    "bitunix": "https://coin-images.coingecko.com/markets/images/1185/large/APP_icon_1024.png?1706865197",
    "blofin": "https://coin-images.coingecko.com/markets/images/1645/large/blofin_logo.jpeg?1718852326",
    "deepcoin": "https://coin-images.coingecko.com/markets/images/1005/large/deepcoin.jpeg?1706864992",
    "biconomy": "https://coin-images.coingecko.com/markets/images/633/large/logo_B._200x200.png?1723787144"
}
def logo(v, prefix, cls):
    src = None
    for ext in ("svg", "png", "webp"):
        if (LOGO_DIR / f"{v['slug']}.{ext}").exists():
            src = f"{prefix}assets/logos/{v['slug']}.{ext}"; break
    src = src or LOGOS.get(v["slug"])
    if not src: return ""
    return f'<span class="{cls}"><img src="{esc(src)}" alt="{esc(v["name"])} logo" loading="{'lazy' if cls=='vlogo' else 'eager'}" referrerpolicy="no-referrer" data-n="{esc(v['name'][:1])}" onerror="this.parentNode.textContent=this.dataset.n"></span>'

def link(v, src):
    if CONFIG["track_base"]:
        return f'{CONFIG["track_base"].rstrip("/")}/go/{v["slug"]}?src={src}'
    return v["ref"]
TG_DM = f'https://t.me/{CONFIG["telegram_dm"]}'
TG_GROUP = CONFIG["telegram_group_url"]

def ranked(lst):
    known = sorted([v for v in lst if v["taker"] is not None], key=lambda v: (v["taker"], v["maker"]))
    return known + [v for v in lst if v["taker"] is None]

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=Jost:wght@300;400;500;600&display=swap"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Tenor+Sans&display=swap">'

CSS = r"""
/* Layout: a maison advertising page. Centered spaced wordmark, Didone display set very large, airy columns, hairline rules, one tone color per page. */
:root{
  --paper:#FBF4EC; --ink:#111111; --muted:#655D55; --hair:#E4D5C4; --wash:#F3E6D8;
  --tone:#1F2FA0; --tone-ink:#FFFFFF; --up:#1E6B47; --down:#9B2335;
  /* pastel section tints (light theme only) */
  --t1:#F8E4D6; --t2:#ECE8F8; --t3:#E2F0E8; --t4:#FAF0D4; --t5:#E2ECF7; --t6:#F6E2E8;
  --display:"DM Serif Display","Didot","Bodoni 72",Georgia,serif;
  --sans:"Jost","Futura","Century Gothic",system-ui,sans-serif;
}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){
  --paper:#0D0D0E; --ink:#F1EEE8; --muted:#9A958E; --hair:#2A2A2C; --wash:#161617;
  --tone:var(--tone-d,#8C97FF); --tone-ink:#0D0D0E; --up:#6CC79C; --down:#E58A99; --t1:var(--paper);--t2:var(--wash);--t3:var(--paper);--t4:var(--wash);--t5:var(--paper);--t6:var(--wash); color-scheme:dark}}
:root[data-theme="dark"]{
  --paper:#0D0D0E; --ink:#F1EEE8; --muted:#9A958E; --hair:#2A2A2C; --wash:#161617;
  --tone:var(--tone-d,#8C97FF); --tone-ink:#0D0D0E; --up:#6CC79C; --down:#E58A99; --t1:var(--paper);--t2:var(--wash);--t3:var(--paper);--t4:var(--wash);--t5:var(--paper);--t6:var(--wash); color-scheme:dark}
*{box-sizing:border-box}
[hidden]{display:none!important}
img{max-width:100%}
:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:17px;line-height:1.6;font-weight:400;-webkit-font-smoothing:antialiased}
.wrap{max-width:1180px;margin:0 auto;padding-left:max(20px,env(safe-area-inset-left,0px));padding-right:max(20px,env(safe-area-inset-right,0px))}
a{color:inherit}
a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible,summary:focus-visible{outline:1px solid var(--ink);outline-offset:3px}
p{margin:0}
h1,h2,h3{margin:0;font-family:var(--display);font-weight:400;text-wrap:balance;line-height:1.02;letter-spacing:-.01em}
h1{font-size:clamp(44px,8.2vw,112px)}
h2{font-size:clamp(34px,5vw,64px)}
h3{font-size:24px}
em{font-style:italic}
.label{font-family:var(--sans);font-size:11.5px;font-weight:500;letter-spacing:.22em;text-transform:uppercase;color:var(--muted)}
.num{font-variant-numeric:tabular-nums lining-nums}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.fine{font-size:13px;color:var(--muted);line-height:1.6}
.rule{height:1px;background:var(--hair);border:0;margin:0}

/* header */
header.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:20;background:var(--paper);border-bottom:1px solid var(--hair)}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:21;background:var(--paper)}
.top .wrap{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:16px;padding-block:18px}
.wordmark{font-family:var(--sans);font-weight:500;font-size:15px;letter-spacing:.42em;text-transform:uppercase;text-decoration:none;padding-left:.42em;white-space:nowrap}
.top nav{display:flex;gap:26px}
.top nav a,.top .right a{font-size:12px;letter-spacing:.18em;text-transform:uppercase;text-decoration:none;color:var(--muted)}
.top nav a:hover,.top .right a:hover{color:var(--ink)}
.top .right{display:flex;justify-content:flex-end;gap:18px;align-items:center}
.btc{font-size:12px;letter-spacing:.12em;color:var(--muted);white-space:nowrap}
.btc b{color:var(--ink);font-weight:500}
.langsw{font-size:11.5px!important;letter-spacing:.14em!important;color:var(--ink)!important;border:1px solid var(--ink);padding:5px 10px;text-transform:none!important}
.menu-btn{display:none;font:inherit;font-size:11.5px;letter-spacing:.2em;text-transform:uppercase;padding:9px 12px;border:1px solid var(--ink);background:transparent;color:var(--ink);cursor:pointer}
.menu-panel{border-top:1px solid var(--hair);background:var(--paper)}
.top .menu-panel .wrap{display:flex;flex-direction:column;align-items:stretch;padding-block:8px 20px}
.menu-panel a{font-family:var(--display);font-size:28px;line-height:1.2;padding-block:12px;border-bottom:1px solid var(--hair);text-decoration:none}
.menu-panel a:last-child{border-bottom:0}
@media (max-width:820px){.menu-btn{display:inline-block}.top .right{gap:12px}.btc{font-size:11px;letter-spacing:.06em}}
@media (max-width:820px){.top nav{display:none}.top .wrap{grid-template-columns:auto 1fr}.wordmark{justify-self:start;padding-left:0}.top .right a.hide-sm{display:none}}

/* buttons */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;font-family:var(--sans);font-size:12.5px;font-weight:500;letter-spacing:.2em;text-transform:uppercase;padding:15px 26px;text-decoration:none;border:1px solid var(--ink);background:var(--ink);color:var(--paper);cursor:pointer;white-space:nowrap;transition:background .2s,color .2s}
.btn:hover{background:transparent;color:var(--ink)}
.btn.line{background:transparent;color:var(--ink)}
.btn.line:hover{background:var(--ink);color:var(--paper)}
.btn.tone{background:var(--tone);border-color:var(--tone);color:var(--tone-ink)}
.btn.tone:hover{background:transparent;color:var(--tone)}
.btn.sm{padding:11px 18px;font-size:11.5px}
.textlink{font-size:12px;letter-spacing:.18em;text-transform:uppercase;text-decoration:none;border-bottom:1px solid currentColor;padding-bottom:2px}
@media (prefers-reduced-motion:reduce){.btn{transition:none}}

/* hero */
.hero{padding-block:clamp(56px,9vw,120px) clamp(40px,6vw,80px);display:flex;flex-direction:column;gap:28px}
.hero.center{align-items:center;text-align:center}
.hero h1 em{color:var(--tone)}
.lede{font-size:clamp(17px,1.6vw,20px);font-weight:300;max-width:46ch;color:var(--ink)}
.hero.center .lede{margin-inline:auto}
.cta{display:flex;gap:14px;flex-wrap:wrap}
.hero.center .cta{justify-content:center}
.figures{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);margin-top:12px}
.figures div{padding:22px 8px;display:flex;flex-direction:column;gap:6px;align-items:center;text-align:center}
.figures div + div{border-left:1px solid var(--hair)}
.figures b{font-family:var(--display);font-weight:400;font-size:clamp(30px,4vw,46px);line-height:1}
@media (max-width:560px){.figures b{font-size:26px}.figures .label{font-size:10px;letter-spacing:.14em}}

/* sections */
section.chapter{padding-block:clamp(64px,9vw,120px);border-top:1px solid var(--hair)}
section.chapter{background:var(--t1)}
section.chapter:nth-of-type(6n+2){background:var(--t2)}
section.chapter:nth-of-type(6n+3){background:var(--t3)}
section.chapter:nth-of-type(6n+4){background:var(--t4)}
section.chapter:nth-of-type(6n+5){background:var(--t5)}
section.chapter:nth-of-type(6n){background:var(--t6)}
.chap-head{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px 56px;align-items:end;margin-bottom:48px}
.chap-head p{color:var(--muted);font-weight:300;max-width:52ch}
@media (max-width:820px){.chap-head{grid-template-columns:1fr}}
.chap-head .label{display:block;margin-bottom:16px}

/* tabs */
.tabs{display:flex;gap:36px;margin-bottom:28px;border-bottom:1px solid var(--hair)}
.tab{font:inherit;font-size:12.5px;letter-spacing:.22em;text-transform:uppercase;padding:0 0 14px;border:0;border-bottom:1px solid transparent;margin-bottom:-1px;background:none;color:var(--muted);cursor:pointer}
.tab[aria-selected="true"]{color:var(--ink);border-bottom-color:var(--ink)}
.tab .c{font-family:var(--display);font-style:italic;letter-spacing:0;text-transform:none;font-size:15px;margin-left:6px}
.tab-desc{font-weight:300;color:var(--muted);margin-bottom:22px;max-width:70ch}

/* venue list */
.vlist{list-style:none;margin:0;padding:0;border-top:1px solid var(--ink)}
.vrow{display:grid;grid-template-columns:56px minmax(0,1.5fr) 80px 80px 96px 110px 132px;gap:18px;align-items:center;padding-block:24px;border-bottom:1px solid var(--hair)}
.vrow .btn{justify-self:end}
.vrow-ax{background:color-mix(in srgb,var(--tone) 8%,transparent);border-left:3px solid var(--tone);padding-left:12px}.vrow-ax .vno{font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--tone)}.vrow-ax .vreb{color:var(--tone)}
@media (min-width:901px){.vrow .vfees{display:contents}}/* maker·taker·you-pay each take their own column so values line up under the header */
.vhead{padding-block:0 12px;border-bottom:0}
.vhead span{font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted)}
.vno{font-family:var(--display);font-style:italic;font-size:18px;color:var(--muted)}
.vname{display:flex;flex-direction:column;gap:4px;min-width:0}
.vname a.nm{font-family:var(--display);font-size:clamp(26px,2.6vw,34px);line-height:1.05;text-decoration:none;display:inline-flex;align-items:center;gap:14px}
.vlogo{flex:none;width:40px;height:40px;background:#FFFFFF;border:1px solid var(--hair);border-radius:50%;overflow:hidden;display:block}
.vlogo img{width:100%;height:100%;object-fit:cover;display:block}
.xlogo{display:block;width:88px;height:88px;background:#FFFFFF;border-radius:50%;margin-top:22px;overflow:hidden;box-shadow:0 0 0 1px var(--hair)}
.xhero.v1 .xlogo{margin-inline:auto}
.xlogo img{width:100%;height:100%;object-fit:cover;display:block}
.vname a.nm:hover{color:var(--tone)}
.vname .vnote{font-size:13.5px;color:var(--muted);font-weight:300}
.vfee{font-size:15px}
.vfee.na{color:var(--muted);font-size:13px}
.vreb{font-family:var(--display);font-size:30px;line-height:1;color:var(--tone)}
.vreb small{font-family:var(--sans);font-size:10px;letter-spacing:.18em;text-transform:uppercase;display:block;color:var(--muted);margin-top:6px}
.vnet{font-size:15px;font-weight:500}
.k{display:none}
.lowest{font-size:10px;letter-spacing:.18em;text-transform:uppercase;color:var(--tone);margin-top:2px}
@media (max-width:900px){
  .vhead{display:none}
  .vrow{grid-template-columns:52px 1fr auto;grid-template-areas:"n m r" "n f f" "n g g" "n b b";gap:10px 14px;padding-block:22px}
  .vno{grid-area:n;align-self:start;padding-top:8px;font-size:15px}
  .vname{grid-area:m}
  .vreb{grid-area:r;text-align:right}
  .vfees{grid-area:f;display:flex;gap:22px;flex-wrap:wrap}
  .vfees.netc{grid-area:g}
  .vrow .btn{grid-area:b;justify-self:start}
  .k{display:inline;font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);margin-right:6px}
}
@media (min-width:901px){.vfees{display:contents}}
.empty{border-top:1px solid var(--ink);padding:64px 0;text-align:center;display:flex;flex-direction:column;gap:16px;align-items:center}
.empty p{color:var(--muted);max-width:50ch;font-weight:300}

/* rebate chapter */
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;border-top:1px solid var(--ink)}
.steps li{list-style:none;padding:28px 28px 32px 0;display:flex;flex-direction:column;gap:12px}
.steps li + li{padding-left:28px;border-left:1px solid var(--hair)}
.steps .n{font-family:var(--display);font-style:italic;font-size:44px;line-height:1;color:var(--tone)}
.steps p{color:var(--muted);font-weight:300}
@media (max-width:820px){.steps{grid-template-columns:1fr}.steps li + li{padding-left:0;border-left:0;border-top:1px solid var(--hair)}}
.terms{margin-top:48px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0 56px}
.terms div{display:flex;justify-content:space-between;gap:16px;padding-block:14px;border-bottom:1px solid var(--hair);font-size:15px}
.terms div span:first-child{color:var(--muted)}
.terms div span:last-child{text-align:right}
@media (max-width:820px){.terms{grid-template-columns:1fr}}

/* calculator */
.calc{display:grid;grid-template-columns:340px minmax(0,1fr);gap:56px;align-items:start}
@media (max-width:860px){.calc{grid-template-columns:1fr;gap:36px}}
.controls{display:flex;flex-direction:column;gap:24px}
.field{display:flex;flex-direction:column;gap:8px}
.field input[type=number]{font-family:var(--display);font-size:30px;padding:6px 0 8px;border:0;border-bottom:1px solid var(--ink);background:transparent;color:var(--ink);width:100%;border-radius:0}
.field .hint{font-size:13px;color:var(--muted);font-weight:300}
.seg{display:flex;border:1px solid var(--ink)}
.seg button{flex:1;font:inherit;font-size:11.5px;letter-spacing:.18em;text-transform:uppercase;padding:12px 8px;border:0;background:transparent;color:var(--ink);cursor:pointer}
.seg button[aria-pressed="true"]{background:var(--ink);color:var(--paper)}
.check{display:flex;gap:10px;align-items:center;font-size:14px}
.check input{width:18px;height:18px;accent-color:var(--tone)}
.bars{display:flex;flex-direction:column}
.bar{display:grid;grid-template-columns:110px minmax(0,1fr) 110px;gap:16px;align-items:center;padding-block:11px;border-bottom:1px solid var(--hair)}
.bar .n{font-family:var(--display);font-size:20px}
.bar .track{height:2px;background:var(--hair);position:relative}
.bar .fill{position:absolute;inset:0 auto 0 0;background:var(--ink);transition:width .3s}
.bar .fill.reb{background:var(--tone)}
.bar .v{text-align:right;font-variant-numeric:tabular-nums;font-size:15px}
@media (max-width:520px){.bar{grid-template-columns:84px minmax(0,1fr) 88px;gap:10px}.bar .n{font-size:17px}}
@media (prefers-reduced-motion:reduce){.bar .fill{transition:none}}

/* market */
.market{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:56px;align-items:center;margin-bottom:72px}
@media (max-width:860px){.market{grid-template-columns:1fr;gap:32px}}
.price{font-family:var(--display);font-size:clamp(60px,9vw,128px);line-height:.9;letter-spacing:-.02em;font-variant-numeric:lining-nums tabular-nums}
.price small{font-size:.32em;color:var(--muted);vertical-align:.95em;margin-right:6px}
.stats{display:flex;flex-wrap:wrap;gap:14px 36px;margin-top:22px}
.stat{display:flex;flex-direction:column;gap:4px}
.stat b{font-weight:500;font-variant-numeric:tabular-nums}
.chg.up{color:var(--up)} .chg.down{color:var(--down)}
.ladder svg{width:100%;height:auto;display:block}
.note-grid{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:56px}
@media (max-width:860px){.note-grid{grid-template-columns:1fr}}
.prose{display:flex;flex-direction:column;gap:18px;max-width:64ch}
.prose p{font-size:18px;font-weight:300}
.prose p:first-child::first-letter{font-family:var(--display);float:left;font-size:4.2em;line-height:.82;padding:6px 10px 0 0;color:var(--tone)}
.facts{border-top:1px solid var(--ink)}
.fact{display:flex;justify-content:space-between;gap:16px;padding-block:13px;border-bottom:1px solid var(--hair);font-size:15px}
.fact span:first-child{color:var(--muted)}
.fact span:last-child{font-variant-numeric:tabular-nums;font-weight:500;text-align:right}
.neg{color:var(--down)} .pos{color:var(--up)}
.scen{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin-top:56px;border-top:1px solid var(--ink)}
.scen article{padding:26px 26px 0 0;display:flex;flex-direction:column;gap:10px}
.scen article + article{padding-left:26px;border-left:1px solid var(--hair)}
.scen p{color:var(--muted);font-weight:300;font-size:15.5px}
.scen p strong{color:var(--ink);font-weight:500}
@media (max-width:760px){.scen{grid-template-columns:1fr}.scen article + article{padding-left:0;border-left:0;border-top:1px solid var(--hair);padding-top:26px}.scen article{padding-bottom:26px}}

/* community */
.duo{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0;border-top:1px solid var(--ink)}
.duo > div{padding:36px 40px 0 0;display:flex;flex-direction:column;gap:18px}
.duo > div + div{padding-left:40px;border-left:1px solid var(--hair)}
@media (max-width:820px){.duo{grid-template-columns:1fr}.duo > div + div{padding-left:0;border-left:0;border-top:1px solid var(--hair);margin-top:36px}}
.handle{font-family:var(--display);font-size:clamp(28px,3.4vw,42px);line-height:1.05}
.duo p{color:var(--muted);font-weight:300}
.row{display:flex;gap:12px;flex-wrap:wrap}
form.cs{display:flex;flex-direction:column;gap:18px}
form.cs label{display:flex;flex-direction:column;gap:8px}
form.cs input,form.cs select,form.cs textarea{font:inherit;font-size:16px;padding:10px 0;border:0;border-bottom:1px solid var(--hair);background:transparent;color:var(--ink);border-radius:0;width:100%}
form.cs select{padding-right:8px}
form.cs input:focus,form.cs textarea:focus,form.cs select:focus{border-bottom-color:var(--ink);outline:none}
form.cs textarea{min-height:110px;resize:vertical}
.ok{color:var(--up);font-size:14px} .err{color:var(--down);font-size:14px}

/* faq */
.faq{border-top:1px solid var(--ink);max-width:860px}
/* related guides (exchange pages) */
.rguide{list-style:none;margin:0;padding:0;border-top:1px solid var(--ink);max-width:860px}
.rguide li{border-bottom:1px solid var(--hair)}
.rguide a{display:flex;align-items:baseline;justify-content:space-between;gap:18px;padding:18px 0;text-decoration:none}
.rguide b{font-family:var(--display);font-weight:400;font-size:clamp(22px,2.2vw,28px);line-height:1.15}
.rguide span{font-size:11.5px;letter-spacing:.22em;text-transform:uppercase;color:var(--muted);white-space:nowrap}
.rguide a:hover b{text-decoration:underline;text-underline-offset:4px;text-decoration-thickness:1px}
details{border-bottom:1px solid var(--hair);padding-block:22px}
summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:20px;font-family:var(--display);font-size:clamp(20px,2.2vw,26px);line-height:1.25}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";font-family:var(--sans);font-weight:300;color:var(--muted)}
details[open] summary::after{content:"–"}
details p{margin-top:12px;color:var(--muted);font-weight:300;max-width:66ch}

/* footer */
footer{border-top:1px solid var(--ink);padding-block:64px 80px}
.foot{display:grid;grid-template-columns:1.2fr 1fr 1fr;gap:40px}
@media (max-width:860px){.foot{grid-template-columns:1fr}}
.foot .wordmark{display:inline-block;margin-bottom:14px}
.foot p{font-size:13px;color:var(--muted);font-weight:300}
.foot h4{margin:0 0 10px;font-size:11px;letter-spacing:.22em;text-transform:uppercase;font-weight:500}
.foot .restrict h4{color:var(--down)}
.foot ul{list-style:none;margin:0;padding:0;columns:2;font-size:14px}
.foot li{padding-block:3px}
.foot li a{text-decoration:none;color:var(--muted)}
.foot li a:hover{color:var(--ink)}


/* ---- stage (hero carousel) ---- */
.stage{position:relative;overflow:hidden;border-bottom:1px solid var(--hair);touch-action:pan-y}
.stage-track{display:flex;transition:transform 1.25s cubic-bezier(.77,0,.18,1);will-change:transform}
.slide{position:relative;flex:0 0 100%;min-width:0;min-height:clamp(540px,76vh,780px);display:flex;align-items:center;overflow:hidden}
.slide .fx{position:absolute;inset:0;width:100%;height:100%;display:block}
.slide-in{position:relative;z-index:1;display:flex;flex-direction:column;align-items:flex-start;gap:22px;padding-block:72px 128px;width:100%}
.slide h1,.slide h2{font-size:clamp(46px,7.6vw,108px);line-height:.98}
.slide .lede{max-width:44ch}
.slide.on .slide-in > *{animation:slideRise 1.1s cubic-bezier(.2,.7,.1,1) both}
.slide.on .slide-in > *:nth-child(2){animation-delay:.08s}
.slide.on .slide-in > *:nth-child(3){animation-delay:.16s}
.slide.on .slide-in > *:nth-child(4){animation-delay:.24s}
@keyframes slideRise{from{transform:translateX(48px)}to{transform:none}}
.s-silk{background:var(--t1);color:var(--ink)}
.s-silk h1 em{color:var(--tone)}
.s-gold{background:#0B0B0C;color:#F1EEE8}
.s-gold .label{color:#C9A45C}
.s-gold h2 em{color:#C9A45C}
.mega{font-family:var(--display);font-size:clamp(120px,21vw,290px);line-height:.78;color:#C9A45C;margin:0}
.mega i{font-size:.45em}
.btn.inv-gold{background:#C9A45C;border-color:#C9A45C;color:#0B0B0C}
.btn.inv-gold:hover{background:transparent;color:#C9A45C}
.s-tone{background:var(--tone);color:var(--tone-ink)}
.s-tone .label,.s-tone .lede{color:var(--tone-ink);opacity:.85}
.btn.inv{background:var(--tone-ink);border-color:var(--tone-ink);color:var(--tone)}
.btn.inv:hover{background:transparent;color:var(--tone-ink)}
.s-chart{background:var(--t3);color:var(--ink)}
.s-chart h2 em{color:var(--tone)}
.stage-ui{position:absolute;left:0;right:0;bottom:28px;z-index:2;display:flex;justify-content:space-between;align-items:center;gap:16px;color:var(--ink)}
.stage[data-ui="light"] .stage-ui{color:#F1EEE8}
.stage-dots{display:flex;gap:10px}
.stage-dots button{width:56px;height:36px;background:none;border:0;padding:0;cursor:pointer;color:inherit}
.stage-dots span{display:block;height:2px;background:currentColor;opacity:.35;position:relative;overflow:hidden}
.stage-dots button[aria-selected="true"] span{opacity:1;background:transparent;box-shadow:inset 0 0 0 1px currentColor}
.stage-dots span::after{content:"";position:absolute;inset:0;background:currentColor;transform:scaleX(0);transform-origin:left}
.stage-dots button[aria-selected="true"] span::after{transform:scaleX(1)}
.stage-dots button.run span::after{animation:prog 7s linear forwards}
@keyframes prog{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.stage-arrows{display:flex;gap:6px}
.stage-arrows button{font:inherit;font-size:15px;width:44px;height:44px;border:1px solid currentColor;background:transparent;color:inherit;cursor:pointer;border-radius:50%}
.stage-arrows button:hover{background:var(--ink);border-color:var(--ink);color:var(--paper)}
.stage[data-ui="light"] .stage-arrows button:hover{background:#F1EEE8;border-color:#F1EEE8;color:#0B0B0C}
@media (max-width:700px){.slide{min-height:560px}.slide-in{padding-block:56px 112px}.stage-dots button{width:34px}.stage-arrows button{width:38px;height:38px}}

/* ---- marquees ---- */
.mq{overflow:hidden;border-bottom:1px solid var(--hair);padding-block:22px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 7%,#000 93%,transparent);mask-image:linear-gradient(90deg,transparent,#000 7%,#000 93%,transparent)}
.mq-track{display:flex;width:max-content;animation:mq 70s linear infinite}
.mq:hover .mq-track{animation-play-state:paused}
@keyframes mq{to{transform:translateX(-50%)}}
.mq-item{display:inline-flex;align-items:center;gap:12px;padding-right:64px;text-decoration:none;white-space:nowrap}
.mq-logo{width:30px;height:30px;border-radius:50%;overflow:hidden;background:#fff;display:block;flex:none}
.mq-logo img{width:100%;height:100%;object-fit:cover;display:block}
.mq-name{font-family:var(--display);font-size:26px}
.mq-pct{font-family:var(--display);font-style:italic;font-size:22px;color:var(--tone)}
.mq-item:hover .mq-name{color:var(--tone)}
.mq-text{padding-block:26px;background:var(--ink);color:var(--paper);border-bottom:0}
.mq-text .mq-track{animation-duration:55s;animation-direction:reverse}
.mq-text span{font-family:var(--display);font-style:italic;font-size:clamp(26px,3vw,40px);padding-right:28px;white-space:nowrap}
.mq-text i{font-style:normal;opacity:.5;padding-right:28px;font-size:26px}
.xhero{position:relative;overflow:hidden}
.xhero > .fx{position:absolute;inset:0;width:100%;height:100%;display:block;pointer-events:none}
.xhero > .wrap{position:relative;z-index:1}
@media (prefers-reduced-motion:reduce){
  .stage-track{transition:none}.slide.on .slide-in > *{animation:none}
  .mq-track{animation:none}.mq{overflow-x:auto}
  .stage-dots button.run span::after{animation:none}
}

/* floating support */
.fab{position:fixed;right:calc(18px + env(safe-area-inset-right,0px));bottom:calc(18px + env(safe-area-inset-bottom,0px));z-index:30;display:flex;flex-direction:column;align-items:flex-end;gap:10px}
.fab-btn{font:inherit;font-size:11.5px;letter-spacing:.2em;text-transform:uppercase;padding:14px 20px;border:1px solid var(--ink);background:var(--ink);color:var(--paper);cursor:pointer;display:inline-flex;align-items:center;gap:10px}
.fab-btn svg{flex:none}
@media (max-width:700px){.fab-btn{padding:0;width:50px;height:50px;border-radius:50%;justify-content:center}.fab-btn .fab-t{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}}
.fab.compact .fab-btn{padding:0;width:50px;height:50px;border-radius:50%;justify-content:center}.fab.compact .fab-btn .fab-t{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.fab-panel{width:min(330px,calc(100vw - 36px));background:var(--paper);border:1px solid var(--ink);padding:22px;display:flex;flex-direction:column;gap:2px}
.fab-panel h3{font-size:24px;margin-bottom:10px}
.fab-panel .opt{font:inherit;text-align:left;display:flex;flex-direction:column;gap:2px;padding:14px 0;border:0;border-top:1px solid var(--hair);background:none;color:var(--ink);text-decoration:none;cursor:pointer}
.fab-panel .opt b{font-weight:500}
.fab-panel .opt span{font-size:13px;color:var(--muted);font-weight:300}
"""

def head(title, desc, canonical, extra_ld="", tone=None):
    tone_css = ""
    if tone:
        tone_css = f'<style>:root{{--tone:{tone[1]};--tone-d:{tone[2]}}}</style>'
    return f"""<title>{esc(title)}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(canonical)}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='32' fill='%231F2FA0'/%3E%3Ctext x='33' y='46' font-family='Georgia,serif' font-style='italic' font-size='40' text-anchor='middle' fill='%23F4F1EA'%3EP%3C/text%3E%3C/svg%3E">
<link rel="apple-touch-icon" href="{CONFIG['domain']}/assets/icon.png">
<meta property="og:image" content="{CONFIG['domain']}/assets/og.png"><meta name="twitter:image" content="{CONFIG['domain']}/assets/og.png">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{esc(canonical)}"><meta name="twitter:card" content="summary_large_image">
{FONTS}
<style>{CSS}</style>
{tone_css}
{extra_ld}"""

def header(prefix):
    return f"""<header class="top">
  <div class="wrap">
    <nav aria-label="Sections">
      <a href="{prefix}index.html#venues">Exchanges</a>
      <a href="{prefix}index.html#rebate">Rebate</a>
      <a href="{prefix}index.html#note">Market</a>
      <a href="{prefix}returns.html">Returns</a>
      <a href="{prefix}projects.html">Projects</a>
      <!--ax--><a href="{prefix}alphax.html" style="white-space:nowrap">0% Fees</a><!--/ax-->
    </nav>
    <a class="wordmark" href="{prefix}index.html">{CONFIG['brand']}</a>
    <div class="right">
      <a class="hide-sm" href="{TG_GROUP}" target="_blank" rel="noopener">Community</a>
      <a class="langsw" id="langSw" href="#" hidden>한국어</a>
      <span class="btc">BTC <b id="pillPrice" class="num">$64,380</b></span>
      <span class="auth-slot" data-auth-slot hidden></span>
      <button type="button" class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="menuPanel">Menu</button>
    </div>
  </div>
  <div class="menu-panel" id="menuPanel" role="navigation" aria-label="Menu" hidden>
    <div class="wrap">
      <a href="{prefix}index.html#venues">Exchanges</a>
      <a href="{prefix}index.html#rebate">Rebate</a>
      <a href="{prefix}index.html#fees">Fee calculator</a>
      <a href="{prefix}index.html#note">Market</a>
      <a href="{prefix}index.html#faq">Questions</a>
      <a href="{prefix}returns.html">Returns heatmap</a>
      <a href="{prefix}projects.html">Projects</a>
      <!--ax--><a href="{prefix}alphax.html">0% fees · AlphaX</a><!--/ax-->
      <a href="{TG_GROUP}" target="_blank" rel="noopener">Community</a>
      <a href="{TG_DM}" target="_blank" rel="noopener">Support on Telegram</a>
    </div>
  </div>
</header>"""

from promo_alphax import promo_strip as _promo_strip  # noqa: E402
from guides import LINKS as _GUIDE_LINKS  # noqa: E402  (src/ is on sys.path when run as a script)

def footer(prefix):
    items = "".join(f'<li><a href="{prefix}exchanges/{v["slug"]}.html">{esc(v["name"])} referral code</a></li>' for v in ranked(VENUES))
    return f"""<footer>
  <div class="wrap foot">
    <div>
      <a class="wordmark" href="{prefix}index.html">{CONFIG['brand']}</a>
      <p>Fee-first guides to crypto perpetual futures venues, with up to 60% of your trading fees returned.</p>
      <p style="margin-top:14px">Support: <a href="{TG_DM}" target="_blank" rel="noopener">@{CONFIG['telegram_dm']}</a> on Telegram · Community: <a href="{TG_GROUP}" target="_blank" rel="noopener">{CONFIG['telegram_group_name']}</a> on Telegram</p>
    </div>
    <div>
      <h4>Exchange guides</h4>
      <ul>{items}</ul>
      <h4 style="margin-top:22px">Fee guides</h4>
      <ul>{"".join(f'<li><a href="{CONFIG['domain']}/guides/{s}.html">{esc(t)}</a></li>' for s, t in _GUIDE_LINKS)}</ul>
    </div>
    <div>
      <div class="restrict"><h4>Restricted jurisdictions</h4>
      <p>Not directed at residents of the Republic of Korea, the United States, or any jurisdiction where the listed exchanges are not licensed or registered to serve local users. If you live in one of these places, do not use the links on this site.</p></div>
      <h4 style="margin-top:22px">Risk &amp; disclosure</h4>
      <p>Leveraged derivatives carry a high risk of losing all of your margin. Nothing here is financial advice. Links are referral links; we earn a commission and share part of it with you as a fee rebate. Rebates are paid by {CONFIG['brand']}, not by the exchanges. © 2026 {CONFIG['brand']}.</p>
      <h4 style="margin-top:22px">Privacy</h4>
      <p>We count visits with Google Analytics 4 (pages viewed, device type, approximate region). Advertising features and Google signals are off, and in the EEA, UK and Switzerland it runs without cookies. Opt out with your browser settings or the <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">Google Analytics opt-out add-on</a>. Sign-up links may also record a click for our ad network. <a href="{prefix}privacy.html">Privacy notice</a> · <a href="{prefix}terms.html">Terms</a> · <a href="{prefix}partners.html">Partner program</a></p>
    </div>
  </div>
  <div class="wrap"><p class="seren-line" style="margin:40px 0 0;font:12px/1.6 'Tenor Sans',sans-serif;color:var(--muted)"><span style="letter-spacing:.2em">SEREN</span> <span style="color:#8C8478">/</span> PERPLINE</p></div>
</footer>"""

FAB = f"""<div class="fab">
  <div class="fab-panel" id="fabPanel" hidden role="dialog" aria-labelledby="fabH">
    <h3 id="fabH">How can we help?</h3>
    <a class="opt" href="{TG_DM}" target="_blank" rel="noopener"><b>Chat on Telegram</b><span>Claim a rebate or ask about sign-up</span></a>
    <a class="opt" href="{TG_GROUP}" target="_blank" rel="noopener"><b>Join the community</b><span>Market notes and new listings</span></a>
    <button type="button" class="opt" id="fabForm"><b>Send a support request</b><span>We reply on Telegram</span></button>
  </div>
  <button type="button" class="fab-btn" id="fabBtn" aria-expanded="false" aria-controls="fabPanel"><svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg><span class="fab-t">Support</span></button>
</div>"""

FX_JS = r"""
/* ---- motion scenes (canvas) ---- */
const FX=(function(){
  const reduce=matchMedia("(prefers-reduced-motion: reduce)").matches;
  const items=[]; let cols={}, frame=0;
  function rgb(c){ c=(c||"#000").trim(); if(c.startsWith("#")){ if(c.length===4) c="#"+[...c.slice(1)].map(x=>x+x).join(""); return [1,3,5].map(i=>parseInt(c.slice(i,i+2),16)); } const m=c.match(/\d+(\.\d+)?/g); return m?m.slice(0,3).map(Number):[0,0,0]; }
  function readCols(){ const cs=getComputedStyle(document.documentElement); ["--tone","--tone-ink","--ink","--paper","--muted","--hair"].forEach(k=>cols[k]=rgb(cs.getPropertyValue(k))); }
  const A=(k,a)=>{ const c=cols[k]||k; return `rgba(${c[0]},${c[1]},${c[2]},${a})`; };
  function rnd(seed){ return ()=>{ seed=(seed*16807)%2147483647; return (seed-1)/2147483646; }; }
  const SCENES={
    silk(s,t){ const {ctx,w,h}=s, col=s.col||"--tone"; ctx.clearRect(0,0,w,h); const N=28; ctx.lineWidth=1;
      for(let i=0;i<N;i++){ const k=i/(N-1); ctx.strokeStyle=A(col,0.05+0.30*Math.sin(Math.PI*k)); ctx.beginPath();
        for(let x=-20;x<=w+20;x+=10){ const y=h*0.58+Math.sin(x*0.0030+t*0.22+k*2.4)*h*0.15+Math.sin(x*0.0012-t*0.15+k*5.1)*h*0.11+(k-0.5)*h*0.42*Math.cos(t*0.05+x*0.0007);
          x===-20?ctx.moveTo(x,y):ctx.lineTo(x,y); } ctx.stroke(); } },
    orbit(s,t){ const {ctx,w,h}=s; ctx.clearRect(0,0,w,h); const cx=w>760?w*0.74:w*0.62, cy=h*0.48, R=Math.min(w,h)*0.46;
      for(let r=0;r<9;r++){ const rad=R*(0.25+r*0.095); ctx.strokeStyle=`rgba(201,164,92,${0.06+r*0.012})`; ctx.lineWidth=1; ctx.beginPath(); ctx.ellipse(cx,cy,rad,rad*0.92,0,0,Math.PI*2); ctx.stroke();
        const n=6+r*3, dir=r%2?1:-1; for(let j=0;j<n;j++){ const a=j/n*Math.PI*2+t*0.09*dir*(1+r*0.08); const px=cx+Math.cos(a)*rad, py=cy+Math.sin(a)*rad*0.92;
          ctx.fillStyle=`rgba(201,164,92,${0.25+0.55*((Math.sin(a*3+t)+1)/2)})`; ctx.beginPath(); ctx.arc(px,py,1.2+((j+r)%3)*0.7,0,Math.PI*2); ctx.fill(); } } },
    drift(s,t){ const {ctx,w,h}=s; ctx.clearRect(0,0,w,h); const imgs=s.imgs||[]; ctx.strokeStyle=A("--tone-ink",0.10); ctx.lineWidth=1;
      for(let x=(t*14)%120-120;x<w;x+=120){ ctx.beginPath(); ctx.moveTo(x,0); ctx.lineTo(x,h); ctx.stroke(); }
      if(!imgs.length) return; const rows=3;
      for(let r=0;r<rows;r++){ const size=[64,84,56][r], gap=size*2.6, speed=[18,11,26][r], y=h*(0.24+r*0.26), off=(t*speed+r*90)%(gap*imgs.length);
        for(let k=0;k<imgs.length+3;k++){ const im=imgs[(k+r*3)%imgs.length]; let x=w-((k*gap+off)%(gap*(imgs.length+1)))+gap; if(x<-size||x>w+size) continue; if(!im.complete||!im.naturalWidth) continue;
          ctx.save(); ctx.globalAlpha=0.55; ctx.beginPath(); ctx.arc(x,y,size/2,0,Math.PI*2); ctx.clip(); ctx.fillStyle="#fff"; ctx.fillRect(x-size/2,y-size/2,size,size); ctx.drawImage(im,x-size/2,y-size/2,size,size); ctx.restore(); } } },
    chart(s,t){ const {ctx,w,h}=s; ctx.clearRect(0,0,w,h); if(!s.pts){ const r=rnd(7); let v=0.5; s.pts=[]; for(let i=0;i<220;i++){ v+= (r()-0.48)*0.045; v=Math.max(0.12,Math.min(0.88,v)); s.pts.push(v);} }
      ctx.strokeStyle=A("--hair",1); ctx.lineWidth=1; for(let g=1;g<6;g++){ const y=h*g/6; ctx.beginPath(); ctx.moveTo(0,y); ctx.lineTo(w,y); ctx.stroke(); }
      const cyc=14, p=Math.min(1,((t%cyc)/cyc)*1.25), n=Math.max(2,Math.floor(s.pts.length*p)); const narrow=w<760, X=i=>w*(narrow?0.02:0.46)+(w*(narrow?0.96:0.52))*i/(s.pts.length-1), Y=v=>h*(0.52+0.36*(1-v)); if(narrow) ctx.globalAlpha=0.4;
      const grad=ctx.createLinearGradient(0,h*0.5,0,h); grad.addColorStop(0,A("--tone",0.22)); grad.addColorStop(1,A("--tone",0));
      ctx.beginPath(); ctx.moveTo(X(0),Y(s.pts[0])); for(let i=1;i<n;i++) ctx.lineTo(X(i),Y(s.pts[i])); ctx.lineTo(X(n-1),h); ctx.lineTo(X(0),h); ctx.closePath(); ctx.fillStyle=grad; ctx.fill();
      ctx.beginPath(); ctx.moveTo(X(0),Y(s.pts[0])); for(let i=1;i<n;i++) ctx.lineTo(X(i),Y(s.pts[i])); ctx.strokeStyle=A("--tone",0.9); ctx.lineWidth=1.6; ctx.stroke();
      const hx=X(n-1), hy=Y(s.pts[n-1]); ctx.fillStyle=A("--tone",1); ctx.beginPath(); ctx.arc(hx,hy,4,0,Math.PI*2); ctx.fill(); ctx.strokeStyle=A("--tone",0.25); ctx.beginPath(); ctx.arc(hx,hy,10+4*Math.sin(t*3),0,Math.PI*2); ctx.stroke(); ctx.globalAlpha=1; }
  };
  function add(cv){
    const fx=cv.dataset.fx; if(!SCENES[fx]) return; const ctx=cv.getContext("2d"); if(!ctx) return;
    const s={cv,ctx,fx,w:1,h:1,vis:true,col:cv.dataset.col?("--"+cv.dataset.col):null};
    if(cv.dataset.logos){ try{ s.imgs=JSON.parse(cv.dataset.logos).map(u=>{ const im=new Image(); im.referrerPolicy="no-referrer"; im.src=u; return im; }); }catch(e){ s.imgs=[]; } }
    const size=()=>{ const r=cv.getBoundingClientRect(), d=Math.min(2,window.devicePixelRatio||1); s.w=r.width||cv.parentNode.clientWidth; s.h=r.height||cv.parentNode.clientHeight; cv.width=Math.max(1,s.w*d); cv.height=Math.max(1,s.h*d); ctx.setTransform(d,0,0,d,0,0); };
    size(); addEventListener("resize",size);
    if("IntersectionObserver" in window){ new IntersectionObserver(es=>es.forEach(e=>s.vis=e.isIntersecting),{threshold:0}).observe(cv); }
    items.push(s);
  }
  function loop(ts){ const t=ts/1000; if(frame++%90===0) readCols(); items.forEach(s=>{ if(s.vis) SCENES[s.fx](s,t); }); requestAnimationFrame(loop); }
  function init(){ readCols(); document.querySelectorAll("canvas.fx").forEach(add);
    if(reduce){ items.forEach(s=>SCENES[s.fx](s,9)); setTimeout(()=>{ readCols(); items.forEach(s=>SCENES[s.fx](s,9)); },1200); } else requestAnimationFrame(loop);
    try{ matchMedia("(prefers-color-scheme: dark)").addEventListener("change",readCols); new MutationObserver(readCols).observe(document.documentElement,{attributes:true,attributeFilter:["data-theme"]}); }catch(e){} }
  return {init,reduce};
})();
FX.init();
"""

COMMON_JS = r"""
const $ = id => document.getElementById(id);
(function(){ try{ const sw=$("langSw"); if(!sw||!window.LANG_ALT) return;
  if(window.LANG==="ko") localStorage.setItem("perpline_owner","1");
  if(window.LANG==="ko"||localStorage.getItem("perpline_owner")==="1"){ sw.href=window.LANG_ALT; sw.textContent=window.LANG==="ko"?"EN":"한국어"; sw.hidden=false; }
}catch(e){} })();
const fmt = n => n.toLocaleString("en-US",{maximumFractionDigits:0});
(function(){ const b=$("menuBtn"), p=$("menuPanel"); if(!b||!p) return;
  const set=o=>{ p.hidden=!o; b.setAttribute("aria-expanded",String(o)); b.textContent=o?(window.LANG==="ko"?"닫기":"Close"):(window.LANG==="ko"?"메뉴":"Menu"); };
  b.addEventListener("click",()=>set(p.hidden)); p.querySelectorAll("a").forEach(a=>a.addEventListener("click",()=>set(false)));
  addEventListener("resize",()=>{ if(innerWidth>820) set(false); }); if(window.LANG==="ko") b.textContent="메뉴";
})();
function fab(open){ $("fabPanel").hidden=!open; $("fabBtn").setAttribute("aria-expanded",open); }
$("fabBtn").addEventListener("click",()=>fab($("fabPanel").hidden));
document.addEventListener("keydown",e=>{ if(e.key==="Escape") fab(false); });
const fabForm=$("fabForm");
if(fabForm) fabForm.addEventListener("click",()=>{ fab(false); const f=$("community"); if(f){ f.scrollIntoView({behavior:"smooth"}); setTimeout(()=>$("csTg")&&$("csTg").focus(),400);} else { location.href=(window.HOME||"index.html")+"#community"; } });
async function btcPill(){
  try{
    const r = await fetch("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd",{cache:"no-store"});
    if(!r.ok) throw 0; const j = await r.json();
    $("pillPrice").textContent = "$"+fmt(j.bitcoin.usd);
  }catch(e){}
}
"""

# ============ INDEX ============
MQ_WORDS = ["Paid every Monday", "In USDT", "No password", "No API keys", "Up to 60% back", "Eleven exchanges", "Ranked by fee"]

def marquee(rows, prefix):
    items = "".join(
        f'<a class="mq-item" href="{prefix}exchanges/{v["slug"]}.html">{logo(v, prefix, "mq-logo")}<span class="mq-name">{esc(v["name"])}</span><span class="mq-pct">{v["rebate"]}%</span></a>'
        for v in rows)
    items = f'<!--ax--><a class="mq-item" href="https://www.alphax.com/partner/7lxP6X" target="_blank" rel="sponsored nofollow noopener">{logo(dict(slug="alphax", name="AlphaX"), prefix, "mq-logo")}<span class="mq-name">AlphaX</span><span class="mq-pct">0% fee</span></a><!--/ax-->' + items
    dup = items.replace('<a ', '<a tabindex="-1" aria-hidden="true" ')
    return f'<div class="mq mq-logos" aria-label="Exchanges and rebates"><div class="mq-track">{items}{dup}</div></div>'

def venue_rows(lst, ol_id, src='home'):
    rows = ranked(lst)
    min_t = min([v["taker"] for v in rows if v["taker"] is not None], default=None)
    out = []
    for i, v in enumerate(rows):
        n_t = net(v["taker"], v["rebate"])
        fee_m = f'<span class="vfee num"><span class="k">Maker</span>{pct(v["maker"])}</span>' if v["maker"] is not None else '<span class="vfee na"><span class="k">Maker</span>Check site</span>'
        fee_t = f'<span class="vfee num"><span class="k">Taker</span>{pct(v["taker"])}</span>' if v["taker"] is not None else '<span class="vfee na"><span class="k">Taker</span>Check site</span>'
        net_s = f'<span class="vnet num"><span class="k">You pay</span>{pct(n_t)}</span>' if n_t is not None else '<span class="vfee na"><span class="k">You pay</span>—</span>'
        low = '<span class="lowest">Lowest headline taker</span>' if v["taker"] is not None and v["taker"] == min_t else ""
        out.append(f"""<li class="vrow">
  <span class="vno">No.&nbsp;{i+1:02d}</span>
  <span class="vname"><a class="nm" href="exchanges/{v['slug']}.html">{logo(v,'','vlogo')}{esc(v['name'])}</a><span class="vnote">{esc(v['note'])}</span>{low}</span>
  <span class="vfees">{fee_m}{fee_t}</span>
  <span class="vreb">{v['rebate']}%<small>Rebate</small></span>
  <span class="vfees netc">{net_s}</span>
  <a class="btn sm" href="{esc(link(v,src))}" target="_blank" rel="sponsored nofollow noopener" aria-label="Sign up for {esc(v['name'])}">Sign up</a>
</li>""")
    if lst is VENUES:
        ax = dict(slug="alphax", name="AlphaX")
        out.insert(0, f"""<!--ax--><li class="vrow vrow-ax">
  <span class="vno">Pick</span>
  <span class="vname"><a class="nm" href="alphax.html">{logo(ax,'','vlogo')}AlphaX</a><span class="vnote">Zero trading fees on crypto perps, spot and TradFi perps.</span><span class="lowest">0% maker · 0% taker</span></span>
  <span class="vfees"><span class="vfee num"><span class="k">Maker</span>0%</span><span class="vfee num"><span class="k">Taker</span>0%</span></span>
  <span class="vreb">0%<small>Fees</small></span>
  <span class="vfees netc"><span class="vnet num"><span class="k">You pay</span>0%</span></span>
  <a class="btn sm" href="https://www.alphax.com/partner/7lxP6X" target="_blank" rel="sponsored nofollow noopener" aria-label="Sign up for AlphaX">Sign up</a>
</li><!--/ax-->""")
    return "\n".join(out)


LP_JS = r"""(function(){
  var vol=500000, sel=document.getElementById("bx");
  function money(x){return x>=100?Math.round(x).toLocaleString("en-US"):x.toFixed(2);}
  function run(){
    var p=sel.value.split("|"), fee=parseFloat(p[0]), reb=parseFloat(p[1]);
    var m=vol*(fee/100)*(reb/100);
    document.getElementById("bAmt").textContent=money(m);
    document.getElementById("bYr").innerHTML="That is <b>$"+money(m*12)+"</b> a year, on <b>$"+vol.toLocaleString("en-US")+"</b> of monthly volume at a "+fee+"% taker fee.";
  }
  document.querySelectorAll(".chips button").forEach(function(b){b.addEventListener("click",function(){
    document.querySelectorAll(".chips button").forEach(function(x){x.setAttribute("aria-pressed","false");});
    b.setAttribute("aria-pressed","true"); vol=parseFloat(b.dataset.v); run();});});
  sel.addEventListener("change",run); run();
  var cards=document.querySelectorAll(".pick");
  if("IntersectionObserver" in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target);}});},{threshold:.35});cards.forEach(function(c){io.observe(c);});}
  else cards.forEach(function(c){c.classList.add("in");});
})();"""

def build_landing():
    rk = ranked(VENUES)
    lo, hi = min(v["rebate"] for v in VENUES), max(v["rebate"] for v in VENUES)
    nets = [net(v["taker"], v["rebate"]) for v in VENUES if v["taker"] is not None]
    lpcss = """
.notice{background:var(--ink);color:var(--paper);font-size:12.5px;letter-spacing:.06em;text-align:center;padding-block:10px}
.notice b{font-weight:500}
.lp-hero{position:relative;overflow:hidden;border-bottom:1px solid var(--hair);background:var(--t1)}
.lp-hero > .fx{position:absolute;inset:0;width:100%;height:100%;display:block;pointer-events:none}
.lp-hero .wrap{position:relative;z-index:1;padding-block:clamp(56px,9vw,112px) clamp(48px,7vw,88px);display:flex;flex-direction:column;gap:24px;align-items:flex-start}
.lp-hero h1{font-size:clamp(46px,7.4vw,104px)}
.lp-hero h1 em{color:var(--tone)}
.lp-points{display:flex;flex-wrap:wrap;gap:10px 28px;font-size:14px;color:var(--muted)}
.lp-points span::before{content:"— ";color:var(--tone)}
.lp-cta{align-items:center;gap:14px 26px}
.lp-cta .lp-alt{font-size:14px;color:var(--ink);text-decoration:underline;text-underline-offset:4px;text-decoration-thickness:1px}
.lp-next{margin:-10px 0 0;font-size:13px;color:var(--muted)}
.lp-ex{margin:-12px 0 0;font-size:14px;color:var(--muted);max-width:40em;border-left:2px solid var(--tone);padding:2px 0 2px 12px}
.lp-ex b{color:var(--ink);font-weight:500}
@media (max-width:640px){
.notice{font-size:11px;letter-spacing:.03em;padding-block:6px;line-height:1.45}
.lp-hero .wrap{padding-block:28px 32px;gap:18px}
.lp-hero h1{font-size:38px}
.lp-hero .lede{font-size:15px}
.lp-cta{width:100%;flex-direction:column;align-items:stretch}
.lp-cta .btn{width:100%;min-height:56px;justify-content:center;text-align:center;font-size:15px;letter-spacing:.02em;text-transform:none}
.lp-cta .lp-alt{align-self:center}
.lp-next{margin-top:-6px;font-size:12px;text-align:center;align-self:stretch}
.lp-ex{margin-top:-4px;font-size:13px;line-height:1.5}
.lp-points{display:none}
.lp-hero > .fx{opacity:.4}
}
/* podium: three picks, maison campaign cards */
.podium{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid var(--ink)}
.pick{position:relative;display:flex;flex-direction:column;gap:18px;padding:34px 32px 32px;border-bottom:1px solid var(--hair)}
.pick + .pick{border-left:1px solid var(--hair)}
.pick .rk{display:flex;justify-content:space-between;align-items:baseline;font-size:11.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted)}
.pick .rk i{font-family:var(--display);font-size:22px;letter-spacing:0;text-transform:none;color:var(--tone)}
.pick .who{display:flex;align-items:center;gap:14px}
.pick .who .plogo{width:52px;height:52px;border-radius:50%;background:#fff;box-shadow:0 0 0 1px var(--hair);object-fit:contain;padding:7px;flex:none}
.pick .who b{font-family:var(--display);font-weight:400;font-size:30px;line-height:1}
.pick .big{font-family:var(--display);font-size:clamp(84px,9vw,128px);line-height:.82;letter-spacing:-.03em;color:var(--tone);font-variant-numeric:lining-nums}
.pick .big small{font-size:.3em;letter-spacing:0;margin-left:6px;color:var(--ink);font-style:italic}
.pick .rule{height:1px;background:var(--hair);transform-origin:left;transform:scaleX(0);transition:transform 1.1s cubic-bezier(.2,.7,.1,1) .15s}
.pick.in .rule{transform:scaleX(1)}
.pick dl{display:grid;grid-template-columns:auto 1fr;gap:8px 18px;font-size:14px;margin:0}
.pick dt{color:var(--muted);font-size:11.5px;letter-spacing:.16em;text-transform:uppercase;padding-top:2px}
.pick dd{margin:0;font-variant-numeric:tabular-nums;text-align:right}
.pick .why{font-size:14px;color:var(--muted);font-weight:300;min-height:3em}
.pick .btn{justify-content:center;width:100%;margin-top:auto}
.pick .guide{font-size:13px;color:var(--muted);text-align:center}
.pick .guide:hover{color:var(--tone)}
@media (max-width:900px){.podium{grid-template-columns:1fr}.pick + .pick{border-left:0}.pick{padding:26px 0 28px;gap:14px}
 .pick .big{font-size:80px}.pick .why{min-height:0}}
/* "what you'd get back" */
.back{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:64px;align-items:end}
@media (max-width:900px){.back{grid-template-columns:1fr;gap:36px}}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips button{font:inherit;font-size:12px;letter-spacing:.14em;text-transform:uppercase;padding:11px 16px;min-height:44px;border:1px solid var(--ink);background:transparent;color:var(--ink);cursor:pointer;font-variant-numeric:tabular-nums}
.chips button[aria-pressed="true"]{background:var(--ink);color:var(--paper)}
.back select{font:inherit;font-family:var(--display);font-size:26px;padding:6px 28px 8px 0;border:0;border-bottom:1px solid var(--ink);background:transparent;color:var(--ink);border-radius:0;width:100%;appearance:none;-webkit-appearance:none;
 background-image:linear-gradient(45deg,transparent 50%,currentColor 50%),linear-gradient(135deg,currentColor 50%,transparent 50%);background-position:calc(100% - 12px) 55%,calc(100% - 6px) 55%;background-size:6px 6px;background-repeat:no-repeat}
.back select option{font-family:var(--sans);font-size:16px;color:#111;background:#fff}
.payout{border-top:1px solid var(--ink);padding-top:22px;display:flex;flex-direction:column;gap:10px}
.payout .amt{font-family:var(--display);font-size:clamp(76px,11vw,156px);line-height:.85;letter-spacing:-.03em;font-variant-numeric:lining-nums tabular-nums;color:var(--tone)}
.payout .amt sup{font-size:.36em;vertical-align:.95em;margin-right:4px;color:var(--ink)}
.payout .per{font-size:14px;letter-spacing:.16em;text-transform:uppercase}
.payout .yr{font-size:15px;color:var(--muted)}
.payout .yr b{color:var(--ink);font-weight:500;font-variant-numeric:tabular-nums}
@media (prefers-reduced-motion:reduce){.pick .rule{transition:none;transform:none}}
/* [그로스 2026-11] 3-step strip right under the hero: the claim step is visible before the first sign-up button */
.lp-how{border-bottom:1px solid var(--hair);background:var(--t2)}
.lp-how ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
.lp-how li{display:flex;gap:14px;align-items:baseline;padding:22px 24px 22px 0;font-size:15px;line-height:1.45;color:var(--muted)}
.lp-how li + li{padding-left:24px;border-left:1px solid var(--hair)}
.lp-how li b{color:var(--ink);font-weight:500}
.lp-how i{font-family:var(--display);font-size:30px;line-height:1;color:var(--tone);flex:none}
@media (max-width:820px){.lp-how ol{grid-template-columns:1fr}.lp-how li{padding:14px 0}.lp-how li + li{padding-left:0;border-left:0;border-top:1px solid var(--hair)}}
"""
    faqs = [
        ("How much do I get back?", f"Between {lo}% and {hi}% of the futures trading fees you pay, depending on the exchange. Each rate is shown in the list above."),
        ("When and how am I paid?", "Every Monday (UTC), in USDT, to your exchange UID or wallet. Minimum payout is 10 USDT; smaller amounts roll over."),
        ("Do you need my password or API key?", "No. Only the exchange name and your account UID. Never share your password, 2FA codes or API keys with anyone."),
        ("I already have an account. Does it count?", "Usually not. Exchanges attach a referral only when the account is created, so the rebate needs a new account opened through our link."),
        ("How do I claim my rebate after signing up?", f"Send the exchange name and your account UID to @{CONFIG['telegram_dm']} on Telegram. We confirm within 24 hours. There is nothing else to fill in."),
        ("Where do I find my UID?", "In the exchange app, open your profile (the avatar at the top of the home screen). The UID is the account number shown under your name. Copy it and paste it into the Telegram chat."),
        ("Does signing up through Perpline change my trading fees?", f"No. You pay the exchange's standard fee for your account. The rebate is paid by {CONFIG['brand']} out of the referral commission the exchange pays us."),
        ("Which exchange should I pick?", f"If you mostly use market orders, compare the \"You pay\" column: the taker fee left after your rebate. The lowest on our list is {pct(min(nets))}. Pick an exchange where you do not already have an account, since only new accounts count."),
    ]
    order = {v["slug"]: i for i, v in enumerate(rk)}
    # [그로스 2026-11-03 실험] hero 아래 구체 금액 예시 — rk[0] 표준 taker 수수료 × 리베이트 비율로 계산(지어낸 숫자 아님)
    ex_fee = 100_000 * rk[0]["taker"] / 100
    ex_back = ex_fee * rk[0]["rebate"] / 100
    picks = sorted([v for v in VENUES if v["taker"] is not None], key=lambda v: (-v["rebate"], v["taker"], order[v["slug"]]))[:3]
    why = {0: "Highest rebate and lowest headline taker fee on our list.", 1: "Among the highest rebates, at a standard taker fee.", 2: "Same rebate tier, a strong alternative to compare."}
    picks_html = "".join(f"""<article class="pick">
          <div class="rk"><span>No.</span><i>{["I","II","III"][i]}</i></div>
          <div class="who">{logo(v,'','plogo')}<b>{esc(v['name'])}</b></div>
          <div class="big num">{v['rebate']}%<small>back</small></div>
          <div class="rule"></div>
          <dl><dt>Taker fee</dt><dd>{pct(v['taker'])}</dd><dt>You pay</dt><dd>{pct(net(v['taker'], v['rebate']))}</dd>{f"<dt>Code</dt><dd>{esc(v['code'])}</dd>" if v.get('code') else ""}</dl>
          <p class="why">{why[i]}</p>
          <a class="btn{' tone' if i == 0 else ''}" href="{esc(link(v,'lp-pick'))}" target="_blank" rel="sponsored nofollow noopener">Open a {esc(v['name'])} account</a>
          <a class="guide" href="exchanges/{v['slug']}.html">Read the {esc(v['name'])} guide →</a>
        </article>""" for i, v in enumerate(picks))
    vols = [(100_000, "$100K"), (500_000, "$500K"), (1_000_000, "$1M"), (5_000_000, "$5M")]
    chips_html = "".join(f'<button type="button" data-v="{n}" aria-pressed="{"true" if n == 500_000 else "false"}">{lbl}</button>' for n, lbl in vols)
    opts_html = "".join(f'<option value="{v["taker"]}|{v["rebate"]}">{esc(v["name"])} · {v["rebate"]}% back</option>' for v in picks + [x for x in rk if x not in picks and x["taker"] is not None])
    page = f"""{head(f"Up to {hi}% Back on Crypto Futures Fees | {CONFIG['brand']}",
        f"Sign up to one of {len(VENUES)} futures exchanges through Perpline and get {lo}–{hi}% of your trading fees back in USDT every Monday.",
        CONFIG['domain'] + "/start.html")}
<style>{lpcss}</style>
<!--BODY-->
<div class="notice" role="note"><div class="wrap"><b>Not available to residents of the United States or South Korea.</b> 18+ · Leveraged trading can lose you all of your margin.</div></div>
{header('')}
{_promo_strip(CONFIG['domain'], 'lp-promo-strip')}
<main id="top">
  <section class="lp-hero" aria-labelledby="h1">
    <canvas class="fx" data-fx="silk" aria-hidden="true"></canvas>
    <div class="wrap">
      <span class="label">La remise · {CONFIG['brand']}</span>
      <h1 id="h1">Get up to {hi}% of your<br>futures fees <em>back.</em></h1>
      <p class="lede">Open a futures account through {CONFIG['brand']}, trade as usual, and we send part of every fee you pay back to you in USDT, every Monday.</p>
      <div class="cta lp-cta" data-place="hero"><a class="btn tone" href="{esc(link(rk[0],'lp-hero'))}" target="_blank" rel="sponsored nofollow noopener">Open {esc(rk[0]['name'])} · get {rk[0]['rebate']}% back</a><a class="lp-alt" href="#picks">Compare all {len(VENUES)} exchanges</a></div>
      <p class="lp-next">Then send your UID to @{CONFIG['telegram_dm']} on Telegram. Paid every Monday in USDT.</p>
      <p class="lp-ex" data-place="hero-example">Example: $100,000 traded in a month on {esc(rk[0]['name'])} is ${ex_fee:,.0f} in taker fees, so <b>${ex_back:,.0f} comes back to you</b>. No password or API key needed.</p>
      <div class="lp-points"><span>{len(VENUES)} exchanges</span><span>{lo}–{hi}% back</span><span>Paid weekly in USDT</span><span>No password, no API keys</span></div>
    </div>
  </section>
  {marquee(rk, "")}
  <section class="lp-how" aria-label="How the rebate works" data-place="how-strip">
    <div class="wrap"><ol>
      <li><i>1</i><span><b>Open an account</b> through a Sign up button on this page.</span></li>
      <li><i>2</i><span><b>Send your UID</b> to <a href="{TG_DM}" target="_blank" rel="noopener">@{CONFIG['telegram_dm']}</a> on Telegram.</span></li>
      <li><i>3</i><span><b>Get paid every Monday</b> in USDT, {lo}–{hi}% of your fees.</span></li>
    </ol></div>
  </section>
  <section class="chapter" id="picks" aria-labelledby="pickH" style="border-top:0">
    <div class="wrap">
      <div class="chap-head">
        <div><span class="label">I · Le podium</span><h2 id="pickH">Three to start with</h2></div>
        <p>The highest rebates on our list, with the lowest fee left to pay. Sign up through the button, then send us your UID.</p>
      </div>
      <div class="podium">{picks_html}</div>
    </div>
  </section>
  <section class="chapter" id="back" aria-labelledby="backH">
    <div class="wrap">
      <div class="chap-head">
        <div><span class="label">II · Ce qui revient</span><h2 id="backH">What comes back to you</h2></div>
        <p>Choose how much you trade in a month. We work out the rebate from the exchange's standard taker fee.</p>
      </div>
      <div class="back">
        <div class="controls">
          <div class="field"><span class="label" id="volL">Monthly trading volume</span>
            <div class="chips" role="group" aria-labelledby="volL">{chips_html}</div></div>
          <div class="field"><label class="label" for="bx">Exchange</label><select id="bx">{opts_html}</select></div>
        </div>
        <div class="payout" aria-live="polite">
          <span class="per" id="bPer">Back to you every month</span>
          <span class="amt"><sup>$</sup><span id="bAmt">0</span></span>
          <span class="yr" id="bYr"></span>
          <p class="fine">Volume is the total size of all positions you open and close, leverage included. Assumes market orders at the standard rate; limit orders and VIP tiers pay less, so the rebate is smaller too.</p>
        </div>
      </div>
    </div>
  </section>
  <section class="chapter" id="venues" aria-labelledby="venH">
    <div class="wrap">
      <div class="chap-head">
        <div><span class="label">III · La sélection</span><h2 id="venH">All {len(VENUES)} exchanges</h2></div>
        <p>Ranked by taker fee, the rate most market orders pay. "You pay" is the taker fee after your rebate. Lowest after rebate: {pct(min(nets))}.</p>
      </div>
      <div class="vrow vhead" aria-hidden="true"><span>No.</span><span>Exchange</span><span>Maker</span><span>Taker</span><span>Rebate</span><span>You pay</span><span></span></div>
      <ol class="vlist">{venue_rows(VENUES, 'cex', 'lp')}</ol>
      <p class="fine" style="margin-top:20px">Standard (non-VIP) USDT-margined perpetual fees, checked {CONFIG['fees_checked']}. Your live account rate applies.</p>
    </div>
  </section>
  <section class="chapter" id="how" aria-labelledby="howH">
    <div class="wrap">
      <div class="chap-head"><div><span class="label">IV · La remise</span><h2 id="howH">Three steps to your rebate</h2></div>
      <p>Exchanges pay us a commission on referred traders' fees. We pass {lo}–{hi}% of your fees back to you.</p></div>
      <ol class="steps">
        <li><span class="n">1</span><h3>Sign up through our link</h3><p>Open a new account with the Sign up button above. The rebate only works for accounts created through our link.</p></li>
        <li><span class="n">2</span><h3>Send us your UID</h3><p>Send the exchange name and your account UID to <a href="{TG_DM}" target="_blank" rel="noopener">@{CONFIG['telegram_dm']}</a> on Telegram. We confirm within 24 hours.</p></li>
        <li><span class="n">3</span><h3>Get paid every Monday</h3><p>Trade as usual. Each Monday we send last week's rebate in USDT to your exchange UID or wallet.</p></li>
      </ol>
      <div class="cta" style="margin-top:40px"><a class="btn" href="#venues">Choose an exchange</a><a class="btn line" href="{TG_DM}" target="_blank" rel="noopener">Ask on Telegram</a></div>
    </div>
  </section>
  <section class="chapter" id="faq" aria-labelledby="faqH">
    <div class="wrap">
      <div class="chap-head"><div><span class="label">V · Questions</span><h2 id="faqH">Before you sign up</h2></div></div>
      <div class="faq">{''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in faqs)}</div>
      <p class="fine" style="margin-top:28px"><a href="index.html">See the full site, fee calculator and market notes →</a></p>
    </div>
  </section>
</main>
{footer('')}
{FAB}
<script>
window.LANG="en"; window.LANG_ALT="";
{COMMON_JS}
{FX_JS}
btcPill();
{LP_JS}
</script>
"""
    return page

def build_index():
    rk = ranked(VENUES)
    max_reb = max(v["rebate"] for v in VENUES)
    nets = [net(v["taker"], v["rebate"]) for v in VENUES if v["taker"] is not None]
    js_venues = json.dumps([{k: v[k] for k in ("name","maker","taker","rebate")} for v in rk])
    ld = {"@context":"https://schema.org","@type":"WebSite","name":CONFIG["brand"],"url":CONFIG["domain"]}
    dex_block = (f"""<div class="vrow vhead" aria-hidden="true"><span>No.</span><span>Protocol</span><span>Maker</span><span>Taker</span><span>Rebate</span><span>You pay</span><span></span></div>
        <ol class="vlist">{venue_rows(DEX,'dex')}</ol>""" if DEX else f"""<div class="empty">
          <span class="label">Bientôt</span>
          <h3>Perp DEX listings are on the way</h3>
          <p>On-chain perpetual exchanges with the same fee-first ranking and rebate. Join the community to hear when they go live.</p>
          <a class="btn line sm" href="{TG_GROUP}" target="_blank" rel="noopener">Join the community</a>
        </div>""")
    marquee_logos = marquee(rk, "")
    logo_urls = esc(json.dumps([LOGOS[v["slug"]] for v in rk if v["slug"] in LOGOS]))
    page = f"""{head(f"{CONFIG['brand']} — Crypto Futures Referral Codes & Up to {max_reb}% Fee Rebate",
        f"Compare {len(VENUES)} crypto futures exchanges by fee, sign up with our referral links, and get {min(v['rebate'] for v in VENUES)}–{max_reb}% of your trading fees back in USDT every week.",
        CONFIG['domain'] + "/", f'<script type="application/ld+json">{json.dumps(ld)}</script>')}
<!--BODY-->
{header('')}
<!--ax-->{_promo_strip(CONFIG['domain'], 'home-promo-strip')}<!--/ax-->
<main id="top">
  <section class="stage" id="stage" aria-roledescription="carousel" aria-label="Perpline highlights">
    <div class="stage-track" id="stageTrack">
      <article class="slide s-silk" aria-roledescription="slide" aria-label="1 of 4">
        <canvas class="fx" data-fx="silk" aria-hidden="true"></canvas>
        <div class="slide-in wrap">
          <span class="label">{CONFIG['edition']}</span>
          <h1 id="h1">Your trading fees,<br><em>returned.</em></h1>
          <p class="lede">Sign up to a futures exchange through {CONFIG['brand']} and we send {min(v['rebate'] for v in VENUES)}–{max_reb}% of the fees you pay back to you, in USDT, every week.</p>
          <div class="cta" data-place="home-hero"><a class="btn" href="{esc(link(rk[0],'home-hero'))}" target="_blank" rel="sponsored nofollow noopener">Open {esc(rk[0]['name'])} · {rk[0]['rebate']}% back</a><a class="btn line" href="#venues">Compare all {len(VENUES)} exchanges</a></div>
        </div>
      </article>
      <article class="slide s-gold" aria-roledescription="slide" aria-label="2 of 4">
        <canvas class="fx" data-fx="orbit" aria-hidden="true"></canvas>
        <div class="slide-in wrap">
          <span class="label">La remise</span>
          <p class="mega num">{max_reb}<i>%</i></p>
          <h2>of your futures fees,<br><em>back every Monday.</em></h2>
          <div class="cta"><a class="btn inv-gold" href="#rebate">How the rebate works</a></div>
        </div>
      </article>
      <article class="slide s-tone" aria-roledescription="slide" aria-label="3 of 4">
        <canvas class="fx" data-fx="drift" data-logos='{logo_urls}' aria-hidden="true"></canvas>
        <div class="slide-in wrap">
          <span class="label">La sélection</span>
          <h2>Eleven exchanges,<br><em>ranked by what they cost.</em></h2>
          <p class="lede">Taker fees from 0.05%, down to 0.022% after our rebate.</p>
          <div class="cta"><a class="btn inv" href="#venues">See the ranking</a></div>
        </div>
      </article>
      <article class="slide s-chart" aria-roledescription="slide" aria-label="4 of 4">
        <canvas class="fx" data-fx="chart" aria-hidden="true"></canvas>
        <div class="slide-in wrap">
          <span class="label">Le marché</span>
          <h2>Bitcoin, read<br><em>three times a week.</em></h2>
          <p class="lede">BTC <b class="num" id="stageBtc">$64,380</b> · desk notes every Monday, Wednesday and Friday.</p>
          <div class="cta"><a class="btn" href="#note">Read the note</a></div>
        </div>
      </article>
    </div>
    <div class="stage-ui wrap">
      <div class="stage-dots" role="tablist" aria-label="Choose slide">
        <button type="button" role="tab" aria-label="Slide 1"><span></span></button>
        <button type="button" role="tab" aria-label="Slide 2"><span></span></button>
        <button type="button" role="tab" aria-label="Slide 3"><span></span></button>
        <button type="button" role="tab" aria-label="Slide 4"><span></span></button>
      </div>
      <div class="stage-arrows">
        <button type="button" id="stagePrev" aria-label="Previous slide">←</button>
        <button type="button" id="stagePause" aria-label="Pause slideshow">❙❙</button>
        <button type="button" id="stageNext" aria-label="Next slide">→</button>
      </div>
    </div>
  </section>
  {marquee_logos}
  <div class="wrap">
    <div class="figures">
      <div><b class="num">{len(VENUES)+len(DEX)}</b><span class="label">Venues</span></div>
      <div><b class="num">{max_reb}%</b><span class="label">Top rebate</span></div>
      <div><b class="num">{pct(min(nets))}</b><span class="label">Lowest taker after rebate</span></div>
    </div>
  </div>

  <!--ax--><a class="ax-band" href="https://www.alphax.com/partner/7lxP6X" target="_blank" rel="sponsored nofollow noopener" aria-label="Sign up on AlphaX: 0% maker and 0% taker fees, referral applied through this link">
    <span class="label">Spotlight</span>
    <b><em>0%</em> maker · <em>0%</em> taker</b>
    <span class="ax-band-t">Sign up on AlphaX →</span>
  </a>
  <style>.ax-band{{display:flex;flex-wrap:wrap;align-items:baseline;gap:10px 28px;padding:22px clamp(20px,5vw,72px);background:var(--ink);color:var(--paper);text-decoration:none;border-top:1px solid var(--ink)}}
.ax-band .label{{color:var(--paper);opacity:.7}}.ax-band b{{font-family:var(--display);font-weight:400;font-size:clamp(28px,3.4vw,44px);line-height:1}}
.ax-band em{{font-style:italic;color:var(--tone-d,#8C97FF)}}.ax-band-t{{font-size:13px;letter-spacing:.18em;text-transform:uppercase}}
.ax-band:hover .ax-band-t{{text-decoration:underline}}</style><!--/ax-->

  <section class="chapter" id="venues" aria-labelledby="venH" style="border-top:0">
    <div class="wrap">
      <div class="chap-head">
        <div><span class="label">I · La sélection</span><h2 id="venH">The exchanges</h2></div>
        <p>Ranked by headline taker fee, the rate most market orders pay. "You pay" is the taker fee after your {CONFIG['brand']} rebate. Open a name for the full guide and referral code.</p>
      </div>
      <div class="tabs" role="tablist" aria-label="Venue type">
        <button class="tab" role="tab" id="tab-cex" aria-controls="panel-cex" aria-selected="true">Exchanges <span class="c">{len(VENUES)}</span></button>
        <button class="tab" role="tab" id="tab-dex" aria-controls="panel-dex" aria-selected="false" tabindex="-1">Perp DEX <span class="c">{len(DEX)}</span></button>
      </div>
      <div role="tabpanel" id="panel-cex" aria-labelledby="tab-cex">
        <p class="tab-desc">Centralized exchanges. You register with email, verify identity where required, and the exchange holds your funds.</p>
        <p class="fine" data-place="venues-trust" style="margin:-6px 0 14px">Fees checked {CONFIG['fees_checked']} · Rebate paid every Monday in USDT · No password or API keys needed.</p>
        <div class="vrow vhead" aria-hidden="true"><span>No.</span><span>Exchange</span><span>Maker</span><span>Taker</span><span>Rebate</span><span>You pay</span><span></span></div>
        <ol class="vlist">{venue_rows(VENUES,'cex')}</ol>
      </div>
      <div role="tabpanel" id="panel-dex" aria-labelledby="tab-dex" hidden>
        <p class="tab-desc">On-chain perpetual exchanges. You trade from your own wallet and keep custody of your funds.</p>
        {dex_block}
      </div>
      <p class="fine" style="margin-top:20px">Standard (non-VIP) USDT-margined perpetual fees as listed by each exchange or TradersUnion, checked {CONFIG['fees_checked']}. Your live account rate applies. "Check site" means we could not verify the current rate.</p>
    </div>
  </section>

  <div class="mq mq-text" aria-hidden="true"><div class="mq-track">{"".join(f'<span>{w}</span><i>·</i>' for w in MQ_WORDS*2)}</div></div>
  <section class="chapter" id="rebate" aria-labelledby="rebH" style="border-top:0">
    <div class="wrap">
      <div class="chap-head">
        <div><span class="label">II · La remise</span><h2 id="rebH">How the rebate works</h2></div>
        <p>Exchanges pay us a commission on the fees our referred traders pay. We pass {min(v['rebate'] for v in VENUES)}–{max_reb}% of your fees back to you. We never ask for your password, API keys or funds.</p>
      </div>
      <ol class="steps">
        <li><span class="n">1</span><h3>Sign up through our link</h3><p>Register a new account using the Sign up button or referral code on this site. The rebate only works for accounts created through our link.</p></li>
        <li><span class="n">2</span><h3>Send us your UID</h3><p>Send the exchange name and your account UID to <a href="{TG_DM}" target="_blank" rel="noopener">@{CONFIG['telegram_dm']}</a> on Telegram. We confirm the link within 24 hours.</p></li>
        <li><span class="n">3</span><h3>Get paid every Monday</h3><p>Trade as usual. Every Monday we send your rebate for the previous week in USDT to your exchange UID or wallet.</p></li>
      </ol>
      <div class="terms">
        <div><span>Rebate rate</span><span>{min(v['rebate'] for v in VENUES)}–{max_reb}% of trading fees, by exchange</span></div>
        <div><span>Paid in</span><span>USDT</span></div>
        <div><span>Schedule</span><span>Weekly, every Monday (UTC)</span></div>
        <div><span>Minimum payout</span><span>10 USDT; smaller amounts roll over</span></div>
        <div><span>Covers</span><span>Futures trading fees on accounts linked to us</span></div>
        <div><span>Not covered</span><span>Wash trading, self-referral, fee-free promotions</span></div>
      </div>
      <p class="fine" style="margin-top:20px">Rebates are calculated from the commission reports each exchange gives us and are paid by {CONFIG['brand']}, not by the exchange. Rates can change with 7 days' notice in our Telegram community.</p>
    </div>
  </section>

  <section class="chapter" id="fees" aria-labelledby="feeH">
    <div class="wrap">
      <div class="chap-head">
        <div><span class="label">III · Le calcul</span><h2 id="feeH">What a month of trading costs</h2></div>
        <p>Opening and closing a position each pay a fee on the full position size, leverage included. Compare venues before and after your rebate.</p>
      </div>
      <div class="calc">
        <div class="controls">
          <div class="field"><label class="label" for="notional">Position size, USDT</label><input id="notional" type="number" inputmode="decimal" min="0" step="100" value="10000"><span class="hint">Margin × leverage. 1,000 at 10× is 10,000.</span></div>
          <div class="field"><span class="label" id="otLabel">Order type</span>
            <div class="seg" role="group" aria-labelledby="otLabel"><button type="button" id="otTaker" aria-pressed="true">Market order</button><button type="button" id="otMaker" aria-pressed="false">Limit order</button></div></div>
          <div class="field"><label class="label" for="trades">Round trips per month</label><input id="trades" type="number" inputmode="numeric" min="1" step="1" value="20"></div>
          <label class="check" for="withReb"><input type="checkbox" id="withReb" checked> Include {CONFIG['brand']} rebate</label>
        </div>
        <div><div class="bars" id="bars" aria-live="polite"></div><p class="fine" id="calcNote" style="margin-top:16px"></p></div>
      </div>
    </div>
  </section>

  <section class="chapter" id="note" aria-labelledby="noteH">
    <div class="wrap">
      <div class="market">
        <div>
          <span class="label">BTC / USD · <span id="feedLabel">Snapshot · Nov 18, 2026</span></span>
          <div class="price" style="margin-top:14px"><small>$</small><span id="priceVal">64,380</span></div>
          <div class="stats">
            <div class="stat"><span class="label">24h</span><b class="chg" id="chg">—</b></div>
            <div class="stat"><span class="label">24h low</span><b id="lo">—</b></div>
            <div class="stat"><span class="label">24h high</span><b id="hi">—</b></div>
            <div class="stat"><span class="label">Updated</span><b id="upd">Nov 18, 2026</b></div>
          </div>
        </div>
        <div class="ladder" aria-label="Key price levels">
          <span class="label">Levels in play</span>
          <svg id="ladder" viewBox="0 0 420 300" role="img" aria-label="Price ladder showing support and resistance levels" style="margin-top:12px"></svg>
        </div>
      </div>
      <div class="chap-head">
        <div><span class="label">IV · Le marché · Wednesday, Nov 18, 2026</span><h2 id="noteH">Bitcoin steadies near $64K after a $62K weekend low as ETF outflows pause and Nvidia beats.</h2></div>
      </div>
      <div class="note-grid">
        <div class="prose">
          <p>Bitcoin traded near $64,380 on Wednesday, down about 0.4% over 24 hours in a range of $63,284 to $65,365. The weekend low was about $62,100, the lowest since July, and the price has now fallen six weeks in a row, about 17% in November. Ether was near $1,815 on Tuesday, and the Crypto Fear and Greed index read 12, still Extreme Fear.</p>
          <p>The forced selling has cooled. About $2B of positions were liquidated over the weekend, mostly longs, but CoinGlass showed about $273M over 24 hours on Tuesday, and futures open interest rose 3% to $111B. Spot Bitcoin ETFs ended a seven-session outflow run ($1.91B from Nov 5 to 13) with +$7.9M on Monday: BlackRock's IBIT took in $76.5M while GBTC lost $34.6M. Tuesday's flow figure was not available when we wrote this.</p>
          <p>Macro is mixed. Nvidia reported after Tuesday's close: revenue of $115.8B against $109.3B expected and a $130B fourth-quarter guide, with shares up about 4% after hours, though the CEO exit and reports of an SEC probe remain open questions. Markets still price further Fed rate hikes, and Fed minutes are due Wednesday. Glassnode data show realized losses at cycle-low levels, with about 66,000 BTC acquired between $62K and $66K. Leverage cuts both ways, so size positions so one wick can't liquidate you.</p>
        </div>
        <div class="facts" aria-label="Key numbers">
          <div class="fact"><span>BTC price, Nov 18</span><span>~$64,400</span></div>
          <div class="fact"><span>Weekend low</span><span>~$62,100</span></div>
          <div class="fact"><span>Fear and Greed index</span><span>12 (Extreme Fear)</span></div>
          <div class="fact"><span>All-crypto liquidations, weekend</span><span>≈ $2B</span></div>
          <div class="fact"><span>Liquidations, 24h (Tue)</span><span>≈ $273M</span></div>
          <div class="fact"><span>Spot ETF net flow, Nov 16</span><span class="up">+$7.9M</span></div>
          <div class="fact"><span>Spot ETF net flow, Nov 5–13</span><span class="neg">−$1.91B</span></div>
          <div class="fact"><span>Nvidia Q4 revenue guide</span><span>$130B</span></div>
        </div>
      </div>
      <div class="scen">
        <article><span class="label" style="color:var(--up)">If it recovers</span><h3>Back above $65.4K</h3><p>Today's high near $65.4K capped the bounce. A reclaim would ease short-term pressure. The <strong>$68K</strong> area, near the 200-week average, is the next level to watch.</p></article>
        <article><span class="label">If it chops</span><h3>$62K – $65.4K</h3><p>Between the weekend low and today's high. Expect <strong>low conviction</strong> while the market waits for ETF flows and the Fed minutes.</p></article>
        <article><span class="label" style="color:var(--down)">If it loses</span><h3>Close below $62K</h3><p>Under the weekend low, <strong>$60K</strong> comes back into focus and more <strong>long liquidations</strong> are possible. The realized price, the average cost basis of all coins, is about $53.7K.</p></article>
      </div>
      <p class="fine" style="margin-top:28px">Market commentary for information only. Not investment advice. Data: price and 24h range per CoinMarketCap (Nov 18, 2026); weekend low, six-week decline, liquidations, open interest, ETF flows and Fear and Greed index per Farside Investors, SoSoValue, CoinGlass and Alternative.me via ForkLog (Nov 17, 2026); realized losses, cost-basis band and realized price per Glassnode via Crypto Briefing (Nov 17, 2026); Nvidia results per XTB and investingLive (Nov 17, 2026); Ether price per BigGo Finance (Nov 17, 2026); 200-week average per crypto.news.</p>
    </div>
  </section>

  <section class="chapter" id="community" aria-labelledby="comH">
    <div class="wrap">
      <div class="chap-head">
        <div><span class="label">V · La communauté</span><h2 id="comH">Community &amp; support</h2></div>
        <p>Market notes and new listings go to the community first. For rebates and sign-up help, message us directly or send a request.</p>
      </div>
      <div class="duo">
        <div>
          <span class="label">Community</span>
          <span class="handle">{CONFIG['telegram_group_name']}</span>
          <p>Desk notes three times a week, new exchange listings, rebate updates and trader discussion.</p>
          <div class="row"><a class="btn" href="{TG_GROUP}" target="_blank" rel="noopener">Join the community</a></div>
          <span class="label" style="margin-top:18px">Direct support</span>
          <span class="handle">@{CONFIG['telegram_dm']}</span>
          <p>Send your UID to claim a rebate, or ask anything about a listed exchange.</p>
          <div class="row"><a class="btn line" href="{TG_DM}" target="_blank" rel="noopener">Message on Telegram</a></div>
        </div>
        <div>
          <span class="label">Support request</span>
          <form class="cs" id="csForm" novalidate>
            <label for="csTg"><span class="label">Your Telegram username</span><input id="csTg" type="text" autocomplete="off" required placeholder="@username"></label>
            <input id="csHp" type="text" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px">
            <label for="csTopic"><span class="label">Topic</span><select id="csTopic"><option>Claim my rebate</option><option>Sign-up help</option><option>Referral not applied</option><option>Question about an exchange</option><option>Partnership / listing</option><option>Other</option></select></label>
            <label for="csMsg"><span class="label">Message</span><textarea id="csMsg" required placeholder="Exchange, your UID, and what you need."></textarea></label>
            <div><button class="btn" type="submit">Send request</button></div>
            <p id="csStatus" role="status"></p>
          </form>
        </div>
      </div>
    </div>
  </section>

  <section class="chapter" id="faq" aria-labelledby="faqH">
    <div class="wrap">
      <div class="chap-head"><div><span class="label">VI · Questions</span><h2 id="faqH">Before you trade</h2></div></div>
      <div class="faq">
        <details><summary>How much rebate will I get?</summary><p>Between {min(v['rebate'] for v in VENUES)}% and {max_reb}% of the futures trading fees you pay, depending on the exchange. Each exchange's rate is shown in the list and on its guide page.</p></details>
        <details><summary>Do you need my password or API key?</summary><p>No. We only need the exchange name and your account UID to match your trades to our commission report. Never share your password, 2FA codes or API keys with anyone.</p></details>
        <details><summary>I already have an account. Can I still get the rebate?</summary><p>Usually not. Exchanges link a referral only when the account is created. You would need to open a new account through our link.</p></details>
        <details><summary>What is a perpetual future?</summary><p>A contract that tracks an asset's price with no expiry date. You post margin and can go long or short with leverage. A funding payment between longs and shorts, usually every 8 hours, keeps the price close to spot.</p></details>
        <details><summary>How does liquidation work?</summary><p>If losses eat your margin down to the maintenance level, the exchange closes your position. At 10× leverage, a move of roughly 9–10% against you can wipe out isolated margin.</p></details>
        <details><summary>CEX or perp DEX?</summary><p>A centralized exchange is easier to start with and usually has deeper liquidity, but it holds your funds. A perp DEX lets you trade from your own wallet, so you keep custody, but you manage your own keys and pay network fees.</p></details>
        <details><summary>Can I use these exchanges where I live?</summary><p>Maybe not. Each exchange decides who it serves. Check the exchange's terms for your country before registering. This site is not for residents of the jurisdictions listed below.</p></details>
      </div>
    </div>
  </section>
</main>
{footer('')}
{FAB}
<script>
window.LANG="en"; window.LANG_ALT="";
{COMMON_JS}
{FX_JS}
const CONTACT = {{ telegram:"{CONFIG['telegram_dm']}", formEndpoint:"{CONFIG['form_endpoint']}" }};
const VENUES = {js_venues};
const SNAP = {{ price:64380, lo:63284, hi:65365, chg:-0.43, when:"Nov 18, 2026" }};
const LEVELS = [
  {{ p:67992, label:"200-week avg · resistance", kind:"r" }},
  {{ p:65365, label:"24h high · resistance", kind:"r" }},
  {{ p:62100, label:"Weekend low · support", kind:"s" }},
  {{ p:60000, label:"Round-number support", kind:"s" }}
];
"""
    page += CAROUSEL_JS_SRC + INDEX_JS
    return page

CAROUSEL_JS_SRC = r"""
/* ---- stage carousel ---- */
(function(){
  const st=$("stage"); if(!st) return;
  /* while the hero is on screen the support button shrinks to an icon so it never covers the slide arrows */
  const fb=document.querySelector(".fab"); if(fb&&"IntersectionObserver" in window){ new IntersectionObserver(e=>fb.classList.toggle("compact",e[0].intersectionRatio>0.3),{threshold:[0,0.3,0.6,1]}).observe(st); }
  const tr=$("stageTrack"), slides=[...tr.children], dots=[...st.querySelectorAll(".stage-dots button")];
  const UI=["auto","light","light","auto"]; let i=0, timer=null, paused=FX.reduce, hover=false;
  function go(n){
    i=(n+slides.length)%slides.length; tr.style.transform=`translateX(${-100*i}%)`;
    slides.forEach((s,k)=>{ const on=k===i; s.classList.toggle("on",on); s.setAttribute("aria-hidden",String(!on)); s.querySelectorAll("a,button").forEach(a=>a.tabIndex=on?0:-1); });
    dots.forEach((d,k)=>{ d.setAttribute("aria-selected",String(k===i)); d.classList.remove("run"); void d.offsetWidth; if(k===i&&!paused&&!hover) d.classList.add("run"); });
    st.dataset.ui=UI[i]; schedule();
  }
  function schedule(){ clearTimeout(timer); if(!paused&&!hover) timer=setTimeout(()=>go(i+1),7000); }
  dots.forEach((d,k)=>d.addEventListener("click",()=>go(k)));
  $("stagePrev").addEventListener("click",()=>go(i-1));
  $("stageNext").addEventListener("click",()=>go(i+1));
  const pb=$("stagePause");
  function setPaused(p){ paused=p; pb.textContent=p?"▶":"❙❙"; pb.setAttribute("aria-label",p?"Play slideshow":"Pause slideshow"); go(i); }
  pb.addEventListener("click",()=>setPaused(!paused)); if(paused) setPaused(true);
  st.addEventListener("mouseenter",()=>{ hover=true; clearTimeout(timer); dots.forEach(d=>d.classList.remove("run")); });
  st.addEventListener("mouseleave",()=>{ hover=false; go(i); });
  st.addEventListener("keydown",e=>{ if(e.key==="ArrowRight") go(i+1); if(e.key==="ArrowLeft") go(i-1); });
  let x0=null; st.addEventListener("pointerdown",e=>{ x0=e.clientX; });
  st.addEventListener("pointerup",e=>{ if(x0==null) return; const dx=e.clientX-x0; x0=null; if(Math.abs(dx)>50) go(dx<0?i+1:i-1); });
  document.addEventListener("visibilitychange",()=>{ if(document.hidden) clearTimeout(timer); else schedule(); });
  go(0);
})();
"""

INDEX_JS = r"""
/* tabs */
function openTab(k, focus){
  ["cex","dex"].forEach(t=>{ const on=t===k, tab=$("tab-"+t); tab.setAttribute("aria-selected",on); tab.tabIndex=on?0:-1; $("panel-"+t).hidden=!on; if(on&&focus) tab.focus(); });
}
["cex","dex"].forEach(t=>$("tab-"+t).addEventListener("click",()=>openTab(t)));
document.querySelector(".tabs").addEventListener("keydown",e=>{ if(e.key==="ArrowRight"||e.key==="ArrowLeft") openTab($("tab-cex").getAttribute("aria-selected")==="true"?"dex":"cex",true); });
if(location.hash==="#dex") openTab("dex");

/* calculator */
let mode="taker";
function calc(){
  const n=Math.max(0,parseFloat($("notional").value)||0), t=Math.max(1,parseInt($("trades").value)||1), reb=$("withReb").checked;
  const money=x=>"$"+x.toLocaleString("en-US",{minimumFractionDigits:2,maximumFractionDigits:2});
  const data=VENUES.filter(v=>v[mode]!=null).map(v=>{ const g=n*(v[mode]/100)*2*t; return {name:v.name,g,net:reb?g*(1-v.rebate/100):g}; }).sort((a,b)=>a.net-b.net);
  const max=Math.max(...data.map(d=>d.g),0.0001); const box=$("bars"); box.textContent="";
  data.forEach(d=>{
    const row=document.createElement("div"); row.className="bar";
    row.innerHTML='<span class="n"></span><div class="track"><div class="fill"></div><div class="fill reb"></div></div><span class="v"></span>';
    row.querySelector(".n").textContent=d.name;
    const fills=row.querySelectorAll(".fill");
    fills[0].style.width=(d.g/max*100)+"%"; fills[0].style.opacity=reb?.18:1;
    fills[1].style.width=reb?(d.net/max*100)+"%":"0";
    row.querySelector(".v").textContent=money(d.net);
    box.appendChild(row);
  });
  const saved=data.reduce((s,d)=>s+(d.g-d.net),0)/Math.max(data.length,1);
  $("calcNote").textContent = reb
    ? `${t} round trips a month at $${fmt(n)}, after rebate. The faint line is the fee before rebate; on average the rebate saves ${money(saved)} a month. Funding not included.`
    : `${t} round trips a month at $${fmt(n)}, before rebate. Funding not included.`;
}
["notional","trades","withReb"].forEach(id=>$(id).addEventListener("input",calc));
$("otTaker").addEventListener("click",()=>{mode="taker";$("otTaker").setAttribute("aria-pressed","true");$("otMaker").setAttribute("aria-pressed","false");calc();});
$("otMaker").addEventListener("click",()=>{mode="maker";$("otMaker").setAttribute("aria-pressed","true");$("otTaker").setAttribute("aria-pressed","false");calc();});
calc();

/* ladder */
function drawLadder(price){
  const svg=$("ladder"), NS="http://www.w3.org/2000/svg"; svg.textContent="";
  const ps=LEVELS.map(l=>l.p).concat(price), top=Math.max(...ps)+600, bot=Math.min(...ps)-600;
  const y=p=>16+(top-p)/(top-bot)*(300-32), css=getComputedStyle(document.documentElement), c=k=>css.getPropertyValue(k).trim();
  const el=(t,a)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);svg.appendChild(e);return e;};
  const ls=[...LEVELS].sort((a,b)=>b.p-a.p); let lastLab=-99, lastNum=-99;
  ls.forEach(l=>{
    const yy=y(l.p), col=l.kind==="s"?c("--up"):c("--down");
    el("line",{x1:80,x2:420,y1:yy,y2:yy,stroke:col,"stroke-width":1,"stroke-dasharray":"2 5"});
    const pyy=y(price); let ny=Math.max(yy+4,lastNum+15); if(Math.abs(yy-pyy)<18 && yy>=pyy) ny=Math.max(ny,pyy+22); lastNum=ny;
    el("text",{x:0,y:ny,"font-family":"Jost, sans-serif","font-size":12,fill:c("--muted")}).textContent=fmt(l.p);
    let ly=yy-7; if(ly<lastLab+15 || (Math.abs(yy-pyy)<18 && yy>=pyy)) ly=yy+15; lastLab=ly;
    el("text",{x:420,y:ly,"text-anchor":"end","font-family":"Jost, sans-serif","font-size":11,"letter-spacing":"1.5",fill:col}).textContent=l.label.toUpperCase();
  });
  const py=y(price);
  el("line",{x1:80,x2:420,y1:py,y2:py,stroke:c("--ink"),"stroke-width":1.5});
  el("text",{x:0,y:py+6,"font-family":"DM Serif Display, serif","font-size":18,fill:c("--ink")}).textContent=fmt(price);
}
let lastPrice=SNAP.price;
try{ matchMedia("(prefers-color-scheme: dark)").addEventListener("change",()=>drawLadder(lastPrice)); new MutationObserver(()=>drawLadder(lastPrice)).observe(document.documentElement,{attributes:true,attributeFilter:["data-theme"]}); }catch(e){}
function render(d,live){
  lastPrice=d.price; $("priceVal").textContent=fmt(d.price); $("pillPrice").textContent="$"+fmt(d.price); if($("stageBtc")) $("stageBtc").textContent="$"+fmt(d.price);
  $("lo").textContent=d.lo?fmt(d.lo):"—"; $("hi").textContent=d.hi?fmt(d.hi):"—";
  const ch=$("chg"); if(d.chg==null){ch.textContent="—";ch.className="chg";} else {ch.textContent=(d.chg>=0?"+":"")+d.chg.toFixed(2)+"%";ch.className="chg "+(d.chg>=0?"up":"down");}
  $("upd").textContent=d.when; $("feedLabel").textContent=live?"Live":"Snapshot · "+SNAP.when; drawLadder(d.price);
}
render(SNAP,false);
async function pull(){
  try{ const r=await fetch("https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin",{cache:"no-store"}); if(!r.ok) throw 0; const j=(await r.json())[0];
    render({price:j.current_price,lo:j.low_24h,hi:j.high_24h,chg:j.price_change_percentage_24h,when:new Date().toLocaleTimeString("en-US",{hour:"2-digit",minute:"2-digit"})},true);
  }catch(e){}
}
pull(); setInterval(pull,60000);

/* support form -> Telegram (via worker) */
$("csForm").addEventListener("submit",async e=>{
  e.preventDefault();
  const st=$("csStatus"), msg=$("csMsg").value.trim(), tp=$("csTopic").value, hp=$("csHp").value;
  let tg=$("csTg").value.trim().replace(/^https?:\/\/t\.me\//,"");
  if(hp) return;
  if(!/^@?[A-Za-z0-9_]{5,32}$/.test(tg)){ st.className="err"; st.textContent="Enter your Telegram username, like @username, so we can reply."; $("csTg").focus(); return; }
  if(!tg.startsWith("@")) tg="@"+tg;
  if(msg.length<10){ st.className="err"; st.textContent="Add a few more details to your message."; $("csMsg").focus(); return; }
  if(CONTACT.formEndpoint){
    try{
      const r=await fetch(CONTACT.formEndpoint.replace(/\/$/,"")+"/cs",{method:"POST",headers:{"Content-Type":"application/json","Accept":"application/json"},body:JSON.stringify({telegram:tg,topic:tp,message:msg,page:location.href,website:hp})});
      if(!r.ok) throw 0;
      st.className="ok"; st.textContent="Request sent. We'll message "+tg+" on Telegram."; $("csForm").reset(); return;
    }catch(err){ st.className="err"; st.textContent="Couldn't send right now. Message us directly on Telegram @"+CONTACT.telegram+"."; return; }
  }
  st.className=""; st.textContent="Message us directly on Telegram @"+CONTACT.telegram+" and paste your question there.";
  window.open("https://t.me/"+CONTACT.telegram,"_blank","noopener");
});
</script>
"""

# ============ EXCHANGE PAGES ============
def build_exchange(v, idx):
    tone = TONES[idx % len(TONES)]
    _rg = sorted(_GUIDE_LINKS, key=lambda g: 0 if g[0].startswith(v["slug"] + "-") else 1)
    rguide_html = "".join(f'<li><a href="{CONFIG["domain"]}/guides/{gs}.html"><b>{esc(gt)}</b><span>Read guide</span></a></li>' for gs, gt in _rg)
    rguide_html += f'<li><a href="{CONFIG["domain"]}/tools/futures-fee-calculator.html"><b>Futures fee calculator</b><span>Open tool</span></a></li>'  # 2026-11-18 회의: 상세 11쪽 → 계산기 내부 링크
    variant = idx % 3  # 0: tone block, 1: centered type, 2: split
    rk = ranked(VENUES)
    known = [x for x in rk if x["taker"] is not None]
    name, r = v["name"], v["rebate"]
    n_t, n_m = net(v["taker"], r), net(v["maker"], r)
    # monthly example: $10k, 20 round trips, taker
    ex = None
    if v["taker"] is not None:
        gross = 10000 * v["taker"] / 100 * 2 * 20
        ex = (gross, gross * r / 100, gross * (1 - r / 100))
    rank_line = ""
    if v["taker"] is not None:
        pos = [x["slug"] for x in known].index(v["slug"]) + 1
        rest = [x for x in known if x["slug"] != v["slug"]]
        cheaper_after = sum(1 for x in rest if x["taker"] > n_t)
        tail = ("every other venue on our list" if cheaper_after == len(rest)
                else f"{cheaper_after} of the other {len(rest)} venues")
        rank_line = (f"{name}'s headline taker fee ranks No. {pos} of {len(known)} venues with a verified fee. "
                     f"After the {r}% rebate, the {pct(n_t)} you actually pay is below the headline taker fee of {tail}.")
    code_html = (f"""<div class="kv"><span class="label">Referral / invitation code</span>
          <span class="code"><b id="code">{esc(v['code'])}</b><button type="button" class="btn line sm" id="copyCode">Copy</button></span></div>"""
        if v["code"] else
        """<div class="kv"><span class="label">Referral code</span><span class="code"><b style="font-size:20px">Applied automatically</b></span><span class="fine">Use our sign-up link and the referral is attached for you.</span></div>""")
    title = f"{name} Referral Code 2026: {r}% Fee Rebate | {CONFIG['brand']}"
    desc = (f"{name} referral code" + (f" {v['code']}" if v['code'] else "") +
            f" (also called the invitation code): sign up through {CONFIG['brand']} and get {r}% of your {name} futures fees back in USDT every week. Fees, steps and FAQ.")
    canonical = f"{CONFIG['domain']}/exchanges/{v['slug']}.html"
    faqs = [
        (f"What is the {name} referral code?",
         (f"Our {name} referral code is {v['code']}. " if v['code'] else f"Our {name} referral is applied through our sign-up link, so there is no code to type. ") +
         f"Register through our link, then send your UID to @{CONFIG['telegram_dm']} on Telegram to activate the {r}% fee rebate."),
        (f"Is the {name} referral code the same as an invitation code or promo code?",
         (f"Yes. {name} may label the sign-up field as referral code, invitation code or invite code; they all mean the same thing. Enter {v['code']} there, or open our link and it is filled in for you. "
          if v['code'] else
          f"Yes. {name} may call it a referral, invitation or invite code; with our link it is attached automatically, so there is nothing to type. ") +
         f"We do not run separate promo or bonus codes. Any welcome bonus is set by {name} itself; our part is the {r}% weekly fee rebate."),
        (f"How much rebate do I get on {name}?",
         f"{CONFIG['brand']} returns {r}% of the futures trading fees you pay on {name}, paid weekly in USDT." +
         (f" On the standard taker fee of {pct(v['taker'])}, that brings your effective rate to {pct(n_t)}." if n_t is not None else "")),
        (f"What are {name} futures fees?",
         (f"The standard (non-VIP) USDT-margined perpetual fee on {name} is {pct(v['maker'])} maker and {pct(v['taker'])} taker, checked {CONFIG['fees_checked']}. Your live account rate applies."
          if v['taker'] is not None else f"We could not verify {name}'s current published futures fee. Check the fee page on the exchange after signing up.")),
        (f"Can I add a {name} referral code to an existing account?",
         f"Usually not. Exchanges link a referral when the account is created, so the rebate requires a new {name} account opened through our link."),
        ("Is the rebate extra income or a fee refund?",
         f"It is a refund of part of the trading fees you pay, not extra income. A rebate lowers your cost per trade; it does not reduce trading losses and it is not a profit. Leveraged trading can lose all of your margin."),
        ("Do you need my password or API key?",
         "No. We only need the exchange name and your account UID. Never share your password, 2FA codes or API keys with anyone."),
        (f"Is {name} available in my country?",
         f"{name} decides which countries it serves. Check its terms for your country before registering. This site is not for residents of the Republic of Korea or the United States."),
    ]
    ld = [
        {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":1,"name":CONFIG['brand'],"item":CONFIG['domain']+"/"},
            {"@type":"ListItem","position":2,"name":f"{name} referral code","item":canonical}]},
    ]
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld)
    others = [x for x in rk if x["slug"] != v["slug"]][:5]
    others_html = "".join(f"""<a class="other" href="{x['slug']}.html"><span class="on">{esc(x['name'])}</span><span class="label">{x['rebate']}% rebate · taker {pct(x['taker']) if x['taker'] is not None else 'n/a'}</span></a>""" for x in others)
    signup = esc(link(v, v["slug"]))

    # 2026-11-19 그로스 E7: 히어로 CTA 바로 아래 달러 예시 1줄(start.html E1과 같은 방식, 요율은 VENUES에서 자동)
    if v["taker"] is not None:
        _xf = 100_000 * v["taker"] / 100
        _xb = _xf * r / 100
        hero_note = (f'<p class="xnote" data-place="xhero-example">Example: $100,000 traded in a month on {esc(name)} is ${_xf:,.0f} in taker fees, '
                     f'so <b>${_xb:,.0f} comes back to you</b>. No password or API key needed.</p>')
    else:
        hero_note = '<p class="xnote" data-place="xhero-example">Rebate paid every Monday in USDT. No password or API key needed.</p>'
    if variant == 0:
        hero = f"""<section class="xhero v0"><canvas class="fx" data-fx="silk" data-col="tone-ink" aria-hidden="true"></canvas>
      <div class="wrap">
        <span class="label" style="color:inherit;opacity:.8">{CONFIG['brand']} · Édition {tone[0]}</span>
        {logo(v,'../','xlogo')}<h1>{esc(name)}</h1>
        <p class="tag">Referral code &amp; <em>{r}% fee rebate</em></p>
        <div class="cta"><a class="btn inv" href="{signup}" target="_blank" rel="sponsored nofollow noopener">Sign up to {esc(name)}</a><a class="btn inv line" href="#claim">Claim the rebate</a></div>
        {hero_note}
      </div>
    </section>"""
    elif variant == 1:
        hero = f"""<section class="xhero v1"><canvas class="fx" data-fx="silk" aria-hidden="true"></canvas><div class="wrap">
        <span class="label">{CONFIG['brand']} · Édition {tone[0]}</span>
        {logo(v,'../','xlogo')}<h1>{esc(name)}</h1>
        <span class="bar-tone" aria-hidden="true"></span>
        <p class="tag">Referral code &amp; <em>{r}% of your fees, returned</em></p>
        <div class="cta"><a class="btn tone" href="{signup}" target="_blank" rel="sponsored nofollow noopener">Sign up to {esc(name)}</a><a class="btn line" href="#claim">Claim the rebate</a></div>
        {hero_note}
      </div></section>"""
    else:
        hero = f"""<section class="xhero v2"><canvas class="fx" data-fx="silk" aria-hidden="true"></canvas><div class="wrap split">
        <div>
          <span class="label">{CONFIG['brand']} · Édition {tone[0]}</span>
          {logo(v,'../','xlogo')}<h1>{esc(name)}</h1>
          <p class="tag">Referral code &amp; <em>fee rebate</em></p>
          <div class="cta"><a class="btn" href="{signup}" target="_blank" rel="sponsored nofollow noopener">Sign up to {esc(name)}</a><a class="btn line" href="#claim">Claim the rebate</a></div>
          {hero_note}
        </div>
        <div class="bigpct" aria-hidden="true"><span>{r}</span><i>%</i></div>
      </div></section>"""

    xcss = """
/* 2026-11-16 회의(디자인): 로고 이미지가 막히면 onerror가 첫 글자만 넣는데 글자 스타일이 없어 빈 원으로 보였음 → 폴백 글자 */
.xlogo{display:grid;place-items:center;font-family:var(--display);font-style:italic;font-size:46px;line-height:1;color:var(--ink)}
.xhero{padding-block:clamp(64px,10vw,140px)}
.xhero h1{font-size:clamp(64px,13vw,176px);line-height:.92;letter-spacing:-.02em;margin:18px 0 10px}
.xhero .tag{font-family:var(--display);font-size:clamp(22px,2.6vw,32px);font-weight:400}
.xhero .tag em{font-style:italic}
.xhero .cta{margin-top:34px}
.xhero .xnote{margin:18px 0 0;font-size:14px;line-height:1.5;max-width:38em;opacity:.88}
.xhero .xnote b{font-weight:500}
.xhero.v1 .xnote{margin-inline:auto}
.xhero.v0{background:var(--tone);color:var(--tone-ink)}
.xhero.v0 .label{color:var(--tone-ink)}
.btn.inv{background:var(--tone-ink);border-color:var(--tone-ink);color:var(--tone)}
.btn.inv:hover{background:transparent;color:var(--tone-ink)}
.btn.inv.line{background:transparent;color:var(--tone-ink)}
.btn.inv.line:hover{background:var(--tone-ink);color:var(--tone)}
.xhero.v1{text-align:center}
.xhero.v1 .cta{justify-content:center}
.xhero.v1 h1 {color:var(--ink)}
.bar-tone{display:block;width:72px;height:3px;background:var(--tone);margin:30px auto 22px}
.xhero.v1 .tag em,.xhero.v2 .tag em{color:var(--tone)}
.split{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:40px;align-items:center}
@media (max-width:820px){.split{grid-template-columns:1fr}}
.bigpct{font-family:var(--display);color:var(--tone);line-height:.8;text-align:right;white-space:nowrap}
.bigpct span{font-size:clamp(140px,22vw,300px)}
.bigpct i{font-size:clamp(60px,8vw,110px);font-style:italic}
@media (max-width:820px){.bigpct{text-align:left}}
.facts4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid var(--ink);border-bottom:1px solid var(--hair)}
.facts4 .kv{padding:26px 22px 26px 0;display:flex;flex-direction:column;gap:10px;min-width:0}
.facts4 .kv + .kv{padding-left:22px;border-left:1px solid var(--hair)}
.facts4 b{font-family:var(--display);font-weight:400;font-size:clamp(28px,3vw,40px);line-height:1}
.facts4 b.mt{font-size:clamp(24px,2.3vw,32px)}
.facts4 .tone b{color:var(--tone)}
.code{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.code b{letter-spacing:.06em;word-break:break-all}
@media (max-width:900px){.facts4{grid-template-columns:1fr 1fr}.facts4 .kv:nth-child(3){padding-left:0;border-left:0}.facts4 .kv:nth-child(n+3){border-top:1px solid var(--hair)}}
@media (max-width:480px){.facts4{grid-template-columns:1fr}.facts4 .kv + .kv{padding-left:0;border-left:0;border-top:1px solid var(--hair)}}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:56px}
@media (max-width:860px){.two{grid-template-columns:1fr}}
.about p{font-size:19px;font-weight:300;max-width:56ch}
.about p + p{margin-top:16px;color:var(--muted);font-size:16px}
.ledger{border-top:1px solid var(--ink)}
.ledger div{display:flex;justify-content:space-between;gap:16px;padding-block:15px;border-bottom:1px solid var(--hair)}
.ledger div span:first-child{color:var(--muted)}
.ledger div span:last-child{font-variant-numeric:tabular-nums;font-weight:500}
.ledger .tot span:last-child{font-family:var(--display);font-size:28px;font-weight:400;color:var(--tone)}
.olist{list-style:none;margin:0;padding:0;border-top:1px solid var(--ink);counter-reset:s}
.olist li{display:grid;grid-template-columns:64px minmax(0,1fr);gap:16px;padding-block:22px;border-bottom:1px solid var(--hair);counter-increment:s}
.olist li::before{content:counter(s,upper-roman);font-family:var(--display);font-style:italic;font-size:26px;color:var(--tone);line-height:1.1}
.olist b{font-weight:500;display:block;margin-bottom:4px}
.olist p{color:var(--muted);font-weight:300}
.others{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));border-top:1px solid var(--ink)}
.other{padding:22px 18px 22px 0;display:flex;flex-direction:column;gap:6px;text-decoration:none}
.other + .other{padding-left:18px;border-left:1px solid var(--hair)}
.other .on{font-family:var(--display);font-size:26px}
.other:hover .on{color:var(--tone)}
@media (max-width:900px){.others{grid-template-columns:1fr 1fr}.other + .other{padding-left:0;border-left:0}.other{border-bottom:1px solid var(--hair)}}
.crumbs{font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);padding-block:18px}
.crumbs a{text-decoration:none;display:inline-block;padding-block:10px}
"""
    fee_cards = f"""<div class="kv"><span class="label">Maker / taker</span><b class="num mt">{pct(v['maker'])} / {pct(v['taker'])}</b></div>""" if v["taker"] is not None else """<div class="kv"><span class="label">Maker / taker</span><b style="font-size:20px">Check site</b></div>"""
    net_card = f"""<div class="kv tone"><span class="label">Taker you pay</span><b class="num">{pct(n_t)}</b></div>""" if n_t is not None else f"""<div class="kv tone"><span class="label">Paid weekly in</span><b>USDT</b></div>"""
    ledger = (f"""<div class="ledger">
          <div><span>Position size</span><span>$10,000</span></div>
          <div><span>Round trips per month</span><span>20</span></div>
          <div><span>Taker fees paid to {esc(name)}</span><span>${ex[0]:,.2f}</span></div>
          <div><span>{CONFIG['brand']} rebate ({r}%)</span><span class="pos">+${ex[1]:,.2f}</span></div>
          <div class="tot"><span>Net cost per month</span><span>${ex[2]:,.2f}</span></div>
        </div>
        <p class="fine" style="margin-top:14px">Example at the standard taker rate. Funding payments not included.</p>""" if ex else
        f"""<p class="fine">We'll add a worked example once {esc(name)}'s fee is verified. The {r}% rebate applies to whatever futures fee you pay.</p>""")

    page = f"""{head(title, desc, canonical, ld_html, tone)}
<style>{xcss}</style>
<!--BODY-->
{header('../')}
<main>
  <div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="../index.html">{CONFIG['brand']}</a> / <a href="../index.html#venues">Exchanges</a> / {esc(name)}</nav></div>
  {hero}
  {marquee([x for x in rk if x["slug"] != v["slug"]], "../")}
  <div class="wrap" style="margin-top:clamp(40px,6vw,72px)">
    <div class="facts4">
      {code_html}
      <div class="kv tone"><span class="label">Fee rebate</span><b class="num">{r}%</b></div>
      {fee_cards}
      {net_card}
    </div>
  </div>

  <section class="chapter" style="border-top:0">
    <div class="wrap two">
      <div class="about">
        <span class="label">I · L'essentiel</span>
        <h2 style="margin:16px 0 28px">About {esc(name)}</h2>
        <p>{esc(v['about'])}</p>
        {f'<p>{esc(rank_line)}</p>' if rank_line else ''}
      </div>
      <div>
        <span class="label">II · Le calcul</span>
        <h2 style="margin:16px 0 28px">A month on {esc(name)}</h2>
        {ledger}
      </div>
    </div>
  </section>

  <section class="chapter">
    <div class="wrap two">
      <div>
        <span class="label">III · L'inscription</span>
        <h2 style="margin:16px 0 28px">How to sign up</h2>
        <ol class="olist">
          <li><div><b>Open our {esc(name)} link</b><p>Use the Sign up button on this page so the referral is attached to your new account.</p></div></li>
          <li><div><b>Register</b><p>Create the account with your email or phone and set a strong password and 2FA.</p></div></li>
          <li><div><b>Verify if asked</b><p>Complete identity verification if {esc(name)} requires it for your country or for futures access.</p></div></li>
          <li><div><b>Fund and open futures</b><p>Deposit USDT, transfer it to your futures account and start with low leverage.</p></div></li>
        </ol>
        <div class="cta" style="margin-top:28px"><a class="btn" href="{signup}" target="_blank" rel="sponsored nofollow noopener">Sign up to {esc(name)}</a></div>
      </div>
      <div id="claim">
        <span class="label">IV · La remise</span>
        <h2 style="margin:16px 0 28px">Claim your {r}% rebate</h2>
        <ol class="olist">
          <li><div><b>Find your UID</b><p>In {esc(name)}, open your profile. Your UID is the account number shown there.</p></div></li>
          <li><div><b>Send it on Telegram</b><p>Send "{esc(name)} + your UID" to <a href="{TG_DM}" target="_blank" rel="noopener">@{CONFIG['telegram_dm']}</a> on Telegram. We confirm within 24 hours.</p></div></li>
          <li><div><b>Get paid every Monday</b><p>Your rebate for the previous week arrives in USDT. Minimum 10 USDT; smaller amounts roll over.</p></div></li>
        </ol>
        <div class="cta" style="margin-top:28px"><a class="btn line" href="{TG_DM}" target="_blank" rel="noopener">Send my UID</a></div>
      </div>
    </div>
  </section>

  <section class="chapter">
    <div class="wrap">
      <div class="chap-head"><div><span class="label">Further reading</span><h2>Before you pick a fee tier</h2></div><p>Plain-English guides on how futures fees are charged, so the rebate above is easy to check.</p></div>
      <ul class="rguide">{rguide_html}</ul>
    </div>
  </section>

  <section class="chapter">
    <div class="wrap">
      <div class="chap-head"><div><span class="label">V · Questions</span><h2>{esc(name)} referral FAQ</h2></div></div>
      <div class="faq">
        {''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in faqs)}
      </div>
    </div>
  </section>

  <section class="chapter">
    <div class="wrap">
      <div class="chap-head"><div><span class="label">VI · Ailleurs</span><h2>Other exchanges</h2></div><p>Every venue is ranked on the home page by fee, with its rebate.</p></div>
      <div class="others">{others_html}</div>
    </div>
  </section>
</main>
{footer('../')}
{FAB}
<script>
window.HOME="../index.html"; window.LANG="en"; window.LANG_ALT="";
{COMMON_JS}
{FX_JS}
btcPill();
const cc=$("copyCode");
if(cc) cc.addEventListener("click",async()=>{{
  try{{ await navigator.clipboard.writeText($("code").textContent); cc.textContent="Copied"; }}
  catch(e){{ const r=document.createRange(); r.selectNodeContents($("code")); const s=getSelection(); s.removeAllRanges(); s.addRange(r); cc.textContent="Selected"; }}
  setTimeout(()=>cc.textContent="Copy",1600);
}});
</script>
"""
    return page

import sys as _sys
_sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from i18n_ko import translate as _ko

def ko_doc(doc, depth_alt, alt_href, canon):
    doc = re.sub(r'<!--bm-->.*?<!--/bm-->', '', doc, flags=re.S)  # owner-only pages: no ad tracking
    doc = re.sub(r'<!--ga-->.*?<!--/ga-->', '', doc, flags=re.S)  # ...and no visit statistics
    doc = re.sub(r'<!--gr-->.*?<!--/gr-->', '', doc, flags=re.S)  # ...and no growth kit (owner clicks must not count in Savri)
    doc = re.sub(r'<!--ax-->.*?<!--/ax-->', '', doc, flags=re.S)  # AlphaX is not available in South Korea: never on ko/ pages
    d = _ko(doc)
    d = d.replace('<html lang="en">', '<html lang="ko">', 1)
    d = d.replace('<head><meta charset="utf-8">', f'<head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow">', 1)
    d = d.replace("</head>", '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@400;600&family=Noto+Sans+KR:wght@300;400;500&display=swap">'
                  '<style>:root{--display:"DM Serif Display","Noto Serif KR",serif;--sans:"Jost","Noto Sans KR",system-ui,sans-serif}'
                  '.label,.tab,.btn,.top nav a,.top .right a{letter-spacing:.08em}h1,h2,h3,summary{word-break:keep-all}p,li{word-break:keep-all}</style></head>', 1)
    d = d.replace('window.LANG="en";', 'window.LANG="ko";').replace('window.LANG_ALT="ko/index.html"', f'window.LANG_ALT="{alt_href}"')
    d = re.sub(r'window\.LANG_ALT="\.\./ko/exchanges/[a-z0-9]+\.html"', f'window.LANG_ALT="{alt_href}"', d)
    d = d.replace('src="assets/logos/', f'src="{depth_alt}assets/logos/').replace('src="../assets/logos/', f'src="{depth_alt}../assets/logos/')
    d = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{canon}">', d, count=1)
    return d

def bm_tracking():
    """Bitmedia conversion: loads their event manager and records a conversion
    when a visitor clicks any sponsored (exchange sign-up) link."""
    cid = CONFIG.get("bm_conversion_id")
    if not cid: return ""
    return ('<!--bm--><script>(function(e,t,n,r,a,m){a=t.getElementsByTagName(n)[0],(m=t.createElement(n)).async=!0,'
            "m.src='https://static.bitmediacdn.com/bmEventManager.js?v='+r,m.onerror=function(){m.remove()},a.parentNode.insertBefore(m,a)})"
            "(window,document,'script',new Date().getTime());"
            "document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a[rel~=\"sponsored\"]');if(!a)return;"
            f"window.BMDataLayer=window.BMDataLayer||[];window.BMDataLayer.push({{conversionID:'{cid}',eventId:'{CONFIG['bm_event']}',event:'conversion',eventValue:'0'}});}},true);"
            "</script><!--/bm-->")

def growth_kit():
    """[그로스 2026-11] Public English pages only (ko_doc strips <!--gr-->).
    1) Savri measurement: every sponsored (exchange sign-up) click sends `pl_signup_click` + `pl_signup_<slug>`,
       every click on the 1:1 Telegram DM sends `pl_claim_click`. Goals with these event names exist in Savri.
       Uses window.va (loaded by chainbrief/network.js) and falls back to a direct beacon if it is not loaded yet.
    2) "Step 2" bar: after a visitor opens an exchange sign-up link, the Perpline tab shows how to claim the rebate
       (send exchange + UID to the Telegram DM). Remembered for 3 days in localStorage so it is there when they come back.
    3) start.html, phones only: a slim sticky 'Choose an exchange' bar until the exchange picks are on screen.
    Referral links, rates and terms are untouched; the bar only reads the link the visitor already clicked."""
    venues = {}
    for v in VENUES + DEX:
        venues[v["slug"]] = {"n": v["name"], "r": v["rebate"], "h": [v["ref"]] + ([f'{CONFIG["track_base"].rstrip("/")}/go/{v["slug"]}'] if CONFIG["track_base"] else [])}
    data = json.dumps(venues, separators=(",", ":"))
    tg = CONFIG["telegram_dm"]
    return ("<!--gr-->"
      '<style>.gbar{position:fixed;left:calc(12px + env(safe-area-inset-left,0px));right:calc(84px + env(safe-area-inset-right,0px));bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:29;'
      'background:var(--paper);color:var(--ink);border:1px solid var(--ink);box-shadow:0 10px 30px rgba(0,0,0,.12);padding:14px 42px 14px 16px;display:flex;flex-direction:column;gap:8px;max-width:560px}'
      '.gbar .k{display:block;margin:0;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--tone)}'
      '.gbar p{font-size:14.5px;line-height:1.45}.gbar p b{font-weight:500}'
      '.gbar .row{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center}'
      '.gbar .go{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 18px;background:var(--ink);color:var(--paper);text-decoration:none;font-size:12px;letter-spacing:.16em;text-transform:uppercase}'
      '.gbar .lnk{font:inherit;font-size:13px;color:var(--muted);background:none;border:0;padding:6px 0;cursor:pointer;text-decoration:underline;text-underline-offset:3px}'
      '.gbar .x{position:absolute;top:4px;right:6px;font:inherit;font-size:20px;line-height:1;width:36px;height:36px;background:none;border:0;color:var(--muted);cursor:pointer}'
      '.gbar .help{font-size:13px;color:var(--muted)}'
      '.gsticky{position:fixed;left:0;right:0;bottom:0;z-index:28;display:none;align-items:center;gap:12px;justify-content:space-between;'
      'padding:10px calc(80px + env(safe-area-inset-right,0px)) calc(10px + env(safe-area-inset-bottom,0px)) calc(16px + env(safe-area-inset-left,0px));background:var(--paper);border-top:1px solid var(--ink)}'
      '.gsticky span{font-size:13px;letter-spacing:.04em}.gsticky span b{font-weight:500;color:var(--tone)}'
      '.gsticky a{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;background:var(--ink);color:var(--paper);text-decoration:none;font-size:11.5px;letter-spacing:.16em;text-transform:uppercase;white-space:nowrap}'
      '@media (max-width:820px){.gsticky.on{display:flex}}'
      '@media (max-width:420px){.gbar{right:calc(74px + env(safe-area-inset-right,0px))}}</style>'
      '<div class="gbar" id="gBar" hidden role="region" aria-live="polite" aria-label="Claim your rebate">'
      '<button type="button" class="x" id="gX" aria-label="Close">×</button>'
      '<span class="k">Step 2 of 3 · Claim your rebate</span>'
      '<p>Opened <b id="gName">your account</b>? Send us the exchange name and your <b>UID</b> on Telegram. We confirm within 24 hours, then pay every Monday in USDT.</p>'
      f'<div class="row"><a class="go" id="gGo" href="https://t.me/{tg}" target="_blank" rel="noopener">Send my UID</a>'
      '<button type="button" class="lnk" id="gHelp">Where is my UID?</button></div>'
      '<p class="help" id="gHelpT" hidden>In the exchange app, open your profile (the avatar at the top). The UID is the account number shown under your name — copy it and paste it into the chat. Never send passwords, 2FA codes or API keys.</p>'
      '</div>'
      '<div class="gsticky" id="gSticky" aria-hidden="true"><span><b>Up to 60% back</b> · paid weekly in USDT</span><a href="#picks" tabindex="-1">Choose exchange</a></div>'
      "<script>(function(){"
      f"var V={data},TG='{tg}',SITE='site_mvvy2a4d_govfksp';"
      "var live=/(^|\\.)perpline\\.tech$|^probe2928-crypto\\.github\\.io$/.test(location.hostname)&&!navigator.webdriver;"
      "var SK='pl_src';function srcNow(){try{var q=new URLSearchParams(location.search),r=(q.get('ref')||q.get('utm_source')||'').toLowerCase().replace(/[^a-z0-9_-]/g,'').slice(0,32);"
      "if(r){localStorage.setItem(SK,JSON.stringify({s:r,t:Date.now()}));return r;}var j=JSON.parse(localStorage.getItem(SK)||'null');if(j&&Date.now()-j.t<2592e6)return j.s;}catch(e){}return '';}var SRC=srcNow();"
      "if(live){try{var pv=JSON.stringify({site:SITE,type:'pageview',url:location.href,path:'/pl'+location.pathname,ref:document.referrer||null,w:innerWidth,ts:Date.now(),id:Date.now().toString(36)+Math.random().toString(36).slice(2)});navigator.sendBeacon&&navigator.sendBeacon('https://savri.io/api/collect',pv);}catch(e){}}"
      "function send(name,props){if(!live)return;props=Object.assign({},props||{},SRC?{src:SRC}:{});try{if(typeof window.gtag==='function')window.gtag('event',name,Object.assign({transport_type:'beacon'},props||{}));}catch(e){}try{if(typeof window.va==='function'){window.va('event',name,props||{});return;}"
      "var p=JSON.stringify({site:SITE,type:'event',url:location.href,path:location.pathname,ref:document.referrer||null,w:innerWidth,ts:Date.now(),"
      "id:(window.crypto&&crypto.randomUUID)?crypto.randomUUID():Date.now().toString(36)+Math.random().toString(36).slice(2),name:name,props:props||{}});"
      "navigator.sendBeacon&&navigator.sendBeacon('https://savri.io/api/collect',p);if(/^pl_(signup_click|claim_click|venue_click)$/.test(name)){var vp='/_evt/'+name.slice(3)+'/'+((props&&props.venue)||'x');navigator.sendBeacon&&navigator.sendBeacon('https://savri.io/api/collect',JSON.stringify({site:SITE,type:'pageview',url:location.origin+vp,path:vp,ref:location.href,w:innerWidth,ts:Date.now(),id:Date.now().toString(36)+Math.random().toString(36).slice(2)}));"
      "if(SRC){var sp='/_src/'+SRC+'/'+name.slice(3);navigator.sendBeacon&&navigator.sendBeacon('https://savri.io/api/collect',JSON.stringify({site:SITE,type:'pageview',url:location.origin+sp,path:sp,ref:location.href,w:innerWidth,ts:Date.now(),id:Date.now().toString(36)+Math.random().toString(36).slice(3)}));}}}catch(e){}}"
      "function slugOf(href){for(var s in V){for(var i=0;i<V[s].h.length;i++){if(href.indexOf(V[s].h[i])===0)return s;}}if(href.indexOf('alphax.com/')>-1)return 'alphax';return 'other';}"
      "function placeOf(a){var p=a.closest('[data-place]');if(p)return p.getAttribute('data-place');var s=a.closest('section[id],article,li,div[id]');return s?(s.id||s.className.split(' ')[0]||'page'):'page';}"
      "var bar=document.getElementById('gBar'),K='pl_pending';"
      "function show(s){if(!bar||!V[s])return;document.getElementById('gName').textContent='your '+V[s].n+' account';"
      "var msg='Hi Perpline, I want my rebate. Exchange: '+V[s].n+(SRC?' · Via: '+SRC:'')+' · UID: ';"
      "document.getElementById('gGo').href='https://t.me/'+TG+'?text='+encodeURIComponent(msg);bar.hidden=false;}"
      "function pending(){try{var j=JSON.parse(localStorage.getItem(K)||'null');if(j&&Date.now()-j.t<2592e5)return j;}catch(e){}return null;}"
      "document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a');if(!a)return;var href=a.href||'';"
      "if(/(^|\\s)sponsored(\\s|$)/.test(a.getAttribute('rel')||'')){var s=slugOf(href),pl=placeOf(a);"
      "send('pl_signup_click',{venue:s,place:pl});send('pl_signup_'+s,{place:pl});if(/^\\/(perpline\\/)?(index\\.html)?$/.test(location.pathname))send('pl_signup_home',{venue:s,place:pl});"
      "try{localStorage.setItem(K,JSON.stringify({s:s,t:Date.now()}));}catch(e){}setTimeout(function(){show(s);},400);return;}"
      "var mx=href.match(/\\/exchanges\\/([a-z0-9-]+)\\.html/);if(mx&&href.indexOf(location.origin)===0){send('pl_venue_click',{venue:mx[1],place:placeOf(a)});return;}"
      "if(href.indexOf('t.me/'+TG)>-1){var j=pending();send('pl_claim_click',{venue:j?j.s:'none',place:placeOf(a)});"
      "if(a.id==='gGo'){try{localStorage.removeItem(K);}catch(e){}}}},true);"
      "var j=pending();if(j)show(j.s);"
      "document.addEventListener('visibilitychange',function(){if(!document.hidden){var j=pending();if(j)show(j.s);}});"
      "document.getElementById('gX').addEventListener('click',function(){bar.hidden=true;try{localStorage.removeItem(K);}catch(e){}});"
      "document.getElementById('gHelp').addEventListener('click',function(){var t=document.getElementById('gHelpT');t.hidden=!t.hidden;});"
      "var st=document.getElementById('gSticky'),picks=document.getElementById('picks'),hero=document.querySelector('.lp-hero');"
      "if(st&&picks&&hero&&'IntersectionObserver' in window){var inPick=false,pastHero=false;"
      "function upd(){var on=pastHero&&!inPick&&bar.hidden;st.classList.toggle('on',on);st.setAttribute('aria-hidden',on?'false':'true');st.querySelector('a').tabIndex=on?0:-1;}"
      "new IntersectionObserver(function(es){es.forEach(function(e){if(e.target===hero)pastHero=!e.isIntersecting;else inPick=e.isIntersecting;});upd();},{threshold:0}).observe(hero);"
      "var seen={};var io2=new IntersectionObserver(function(es){es.forEach(function(e){seen[e.target.id]=e.isIntersecting;});inPick=!!(seen.picks||seen.venues);upd();},{threshold:0});"
      "['picks','venues'].forEach(function(id){var el=document.getElementById(id);if(el)io2.observe(el);});"
      "new MutationObserver(upd).observe(bar,{attributes:true,attributeFilter:['hidden']});}"
      "})();</script><!--/gr-->")

NETWORK = ('<script src="https://chainbrief.app/network.js" data-site="perpline" defer></script>'
           # monthly trading event (banner, top bar, popup; off by itself outside its dates, skips /ko/) — src/season_event.py
           '<script src="https://perpline.tech/assets/event/season.js?v=6" defer></script>'
           # Binance partner banner + rotating exchange popup (skips /ko/ pages by itself) — assets/partner/promo.js
           '<script src="https://perpline.tech/assets/partner/promo.js?v=5" data-site="perpline" data-lang="en" defer></script>')
AUTH = f'<script src="{CONFIG["domain"]}/auth-config.js" defer></script>'  # 회원 로그인 — auth-config.js 에 키가 없으면 아무것도 안 함
# sign-up draw (off unless event/event-config.js says enabled — the config file alone loads, ~1 KB)
EVENT = '<script src="' + CONFIG["domain"].split("github.io", 1)[-1] + '/event/event-config.js" defer></script>'

GA = ('<!--ga--><script>(function(){if(!/(^|\\.)perpline\\.tech$|^probe2928-crypto\\.github\\.io$/.test(location.hostname)||navigator.webdriver)return;var s=document.createElement("script");s.async=true;'
      's.src="https://www.googletagmanager.com/gtag/js?id=G-8YQ1BGBDR7";document.head.appendChild(s);window.dataLayer=window.dataLayer||[];'
      'window.gtag=function(){dataLayer.push(arguments)};var D={ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied"};'
      'gtag("consent","default",Object.assign({analytics_storage:"denied",region:["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IS","IE","IT","LV","LI","LT","LU","MT","NL","NO","PL","PT","RO","SK","SI","ES","SE","GB","CH"]},D));'
      'gtag("consent","default",Object.assign({analytics_storage:"granted"},D));gtag("js",new Date());'
      'gtag("config","G-8YQ1BGBDR7",{allow_google_signals:false,allow_ad_personalization_signals:false})})();</script><!--/ga-->')  # visit statistics (GA4), public English pages only

def full_doc(page):
    h, b = page.split("<!--BODY-->", 1)
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8">' + GA +
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            + h + "</head><body>" + b + NETWORK + AUTH + EVENT + bm_tracking() + growth_kit() + "</body></html>\n")

PREVIEW = OUT / ".preview"  # artifact preview copy (git-ignored)

def build():
    for root in (OUT, PREVIEW):
        (root / "exchanges").mkdir(parents=True, exist_ok=True)
    idx = build_index()
    (OUT / "index.html").write_text(full_doc(idx), encoding="utf-8")
    (OUT / "ko" / "exchanges").mkdir(parents=True, exist_ok=True)
    # Sejun 2026-11-16: no Korean referral pages (FIU warning 6/24; we don't target Korea). ko/ only redirects to English.
    def ko_redirect(path, to):
        (OUT / path).write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
            f'<meta http-equiv="refresh" content="0;url={to}"><title>Perpline</title></head>'
            f'<body><p><a href="{to}">Perpline</a></p></body></html>', encoding="utf-8")
    ko_redirect("ko/index.html", "../index.html")
    (PREVIEW / "index.html").write_text(idx.replace("<!--BODY-->", ""), encoding="utf-8")  # artifact adds its own skeleton
    for i, v in enumerate(ranked(VENUES)):
        doc = full_doc(build_exchange(v, i))
        (OUT / "exchanges" / f"{v['slug']}.html").write_text(doc, encoding="utf-8")
        ko_redirect(f"ko/exchanges/{v['slug']}.html", f"../../exchanges/{v['slug']}.html")
        (PREVIEW / "exchanges" / f"{v['slug']}.html").write_text(doc, encoding="utf-8")
    from projects import build_projects
    pj = full_doc(build_projects(head, header, footer, esc, COMMON_JS, CONFIG, TG_DM, FAB))
    (OUT / "projects.html").write_text(pj, encoding="utf-8")
    from returns_page import build_returns
    rt = full_doc(build_returns(head, header, footer, esc, COMMON_JS, CONFIG, FAB))
    from alphax_page import build_alphax
    (OUT / "alphax.html").write_text(full_doc(build_alphax(head, header, footer, esc, COMMON_JS, CONFIG, FAB)), encoding="utf-8")
    (OUT / "returns.html").write_text(rt, encoding="utf-8")
    ko_redirect("ko/returns.html", "../returns.html")
    from guides import build_guides
    guide_urls = []
    for root in (OUT, PREVIEW): (root / "guides").mkdir(parents=True, exist_ok=True)
    for slug, gp, gurl in build_guides(head, header, footer, esc, COMMON_JS, CONFIG, FAB, VENUES, pct, net, link, TG_DM):
        (OUT / "guides" / f"{slug}.html").write_text(full_doc(gp), encoding="utf-8")
        guide_urls.append(gurl)
    # 2026-11-18 전략 회의: 가이드 허브(guides/index.html) — 크롤용 색인 + CollectionPage
    from guides import build_hub
    _hub, _hub_url = build_hub(head, header, footer, esc, COMMON_JS, CONFIG, FAB, VENUES, pct, net, link, TG_DM)
    (OUT / "guides" / "index.html").write_text(full_doc(_hub), encoding="utf-8")
    guide_urls.insert(0, _hub_url)
    # Sejun 2026-11-16 "페이지 2개 중복 정리": alphax.html (EN/中文) is the one AlphaX page.
    # promos/alphax.html stays only as a redirect, because Telegram posts and Telega moderation still link to it.
    (OUT / "promos").mkdir(exist_ok=True)
    _ax = CONFIG["domain"] + "/alphax.html"
    (OUT / "promos" / "alphax.html").write_text(
        '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>AlphaX special · Perpline</title>'
        f'<link rel="canonical" href="{_ax}"><meta name="robots" content="noindex,follow">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta http-equiv="refresh" content="0;url=../alphax.html">'
        '<script>location.replace("../alphax.html"+location.search+location.hash)</script></head>'
        '<body style="font:16px system-ui;padding:40px;background:#FBF8F3;color:#121212">'
        '<p>This page moved. <a href="../alphax.html">Open the AlphaX special</a></p></body></html>', encoding="utf-8")
    # Paid-test tracking links (Sejun 2026-11-05): /go/ax-<source>.html counts the click in Savri, then opens AlphaX sign-up at once.
    (OUT / "go").mkdir(exist_ok=True)
    for src in ["tg1", "tg2", "tg3", "tg4", "x1", "x2", "bm", "meta", "cb"]:
        (OUT / "go" / f"ax-{src}.html").write_text(
            '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow">'
            '<meta name="viewport" content="width=device-width,initial-scale=1"><title>Opening AlphaX sign-up…</title>'
            '<meta http-equiv="refresh" content="3;url=https://www.alphax.com/partner/7lxP6X">'
            '<script async src="https://www.googletagmanager.com/gtag/js?id=G-8YQ1BGBDR7"></script>'
            '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag("js",new Date());gtag("config","G-8YQ1BGBDR7",{send_page_view:false});</script></head>'
            '<body style="font:16px system-ui;padding:40px;background:#FBF8F3;color:#121212">'
            '<p>Opening AlphaX sign-up…</p><p><a href="https://www.alphax.com/partner/7lxP6X">Continue</a></p>'
            '<script>(function(){var U="https://www.alphax.com/partner/7lxP6X";try{if(!navigator.webdriver){var p=JSON.stringify({site:"site_mvvy2a4d_govfksp",type:"event",url:location.href,path:location.pathname,ref:document.referrer||null,w:innerWidth,ts:Date.now(),'
            'id:(window.crypto&&crypto.randomUUID)?crypto.randomUUID():Date.now().toString(36)+Math.random().toString(36).slice(2),name:"pl_signup_alphax",props:{place:"' + src + '",venue:"alphax"}});'
            'navigator.sendBeacon&&navigator.sendBeacon("https://savri.io/api/collect",p);var vp="/_evt/signup_click/alphax";navigator.sendBeacon&&navigator.sendBeacon("https://savri.io/api/collect",JSON.stringify({site:"site_mvvy2a4d_govfksp",type:"pageview",url:location.origin+vp,path:vp,ref:location.href,w:innerWidth,ts:Date.now(),id:Date.now().toString(36)+Math.random().toString(36).slice(2)}));}}catch(e){}var gone=false;function go(){if(!gone){gone=true;location.replace(U)}}try{gtag("event","pl_signup_alphax",{source:"' + src + '",venue:"alphax",transport_type:"beacon",event_callback:go});}catch(e){}setTimeout(go,900);})();</script></body></html>',
            encoding="utf-8")
    # 2026-11-16 전략 회의: 검색용 독립 도구 페이지(홈·start 미변경)
    from tool_calc import build_tool_calc
    (OUT / "tools").mkdir(exist_ok=True)
    _tc, _tc_url = build_tool_calc(head, header, footer, esc, COMMON_JS, CONFIG, FAB, VENUES, ranked, net, pct, link, TG_DM)
    (OUT / "tools" / "futures-fee-calculator.html").write_text(full_doc(_tc), encoding="utf-8")
    guide_urls.append(_tc_url)
    from event_page import build_event
    (OUT / "event").mkdir(exist_ok=True)
    ev = full_doc(build_event(head, header, footer, esc, COMMON_JS, CONFIG, TG_DM, FAB))
    (OUT / "event" / "index.html").write_text(ev.replace('<html lang="en"><head><meta charset="utf-8">',
        '<html lang="en" data-event-page data-event-hide><head><meta charset="utf-8"><meta name="robots" content="noindex">', 1), encoding="utf-8")
    # 세준 지시 2026-12-21: 매달 거래량 이벤트 (12월: 크리스마스) — src/season_event.py
    import re as _re
    from season_event import build_season_page, season_js, SEASON
    (OUT / SEASON["path"]).mkdir(parents=True, exist_ok=True)
    (OUT / SEASON["path"] / "index.html").write_text(full_doc(build_season_page(head, header, footer, esc, COMMON_JS, CONFIG, TG_DM, FAB, logo)), encoding="utf-8")
    def _logo_src(v):
        m = _re.search(r'src="([^"]+)"', logo(dict(slug=v["slug"], name=v["name"]), CONFIG["domain"] + "/", "x"))
        return m.group(1) if m else ""
    # 세준 지시 2026-12-23: 1월 바이낸스 팀 트레이딩 컵 (상금 약 30k) — src/cup_page.py
    # 12/23 15:02: 1월 컵 시리즈 6개 (Binance·OKX·Bitget·Gate·Bitunix·BloFin) + /cups/ 허브 — src/cups.py
    from cups import CUPS, build_cup, build_hub
    for _c in CUPS:
        (OUT / _c["path"]).mkdir(parents=True, exist_ok=True)
        (OUT / _c["path"] / "index.html").write_text(full_doc(build_cup(_c, head, header, footer, esc, COMMON_JS, CONFIG, TG_DM, FAB, logo)), encoding="utf-8")
    (OUT / "cups").mkdir(parents=True, exist_ok=True)
    (OUT / "cups" / "index.html").write_text(full_doc(build_hub(head, header, footer, esc, COMMON_JS, CONFIG, TG_DM, FAB, logo)), encoding="utf-8")
    (OUT / "assets" / "event").mkdir(parents=True, exist_ok=True)
    (OUT / "assets" / "event" / "season.js").write_text(season_js(CONFIG, TG_DM, _logo_src), encoding="utf-8")
    lp = full_doc(build_landing())
    (OUT / "start.html").write_text(lp.replace('<head><meta charset="utf-8">', '<head><meta charset="utf-8"><meta name="robots" content="noindex">', 1), encoding="utf-8")
    nf = full_doc(head(f"Page not found | {CONFIG['brand']}", "This page does not exist.", CONFIG["domain"] + "/404.html") +
        f"""<!--BODY-->{header(CONFIG['domain'] + '/')}<main><section class="hero center" style="min-height:60vh;justify-content:center">
<span class="label">Erreur 404</span><h1>This page has <em>moved on.</em></h1>
<p class="lede">The page you opened does not exist. The exchanges and rebates are on the home page.</p>
<div class="cta"><a class="btn" href="{CONFIG['domain']}/">Back to Perpline</a><a class="btn line" href="{TG_DM}" target="_blank" rel="noopener">Ask on Telegram</a></div>
</section></main>{footer(CONFIG['domain'] + '/')}<script>{COMMON_JS}btcPill();</script>""")
    nf = nf.replace("<div class=\"fab\">", "<div class=\"fab\" hidden>")
    (OUT / "404.html").write_text(nf.replace('<head><meta charset="utf-8">', '<head><meta charset="utf-8"><meta name="robots" content="noindex">', 1), encoding="utf-8")
    # privacy.html / terms.html — accounts (sign-in) notice, published together with the sign-in launch
    LEGAL_PRIV = [["Accounts", "Creating an account is optional; without one you can still compare exchanges, use the fee calculator and claim rebates on Telegram. When you sign up we collect: your email address, the ID of the social account you use (Google, Kakao or Apple), your name or nickname if that account shares it, which site you joined and how you arrived (ad or link details), a record of the terms and privacy consent you gave (time and version) and access logs. Optionally we collect the marketing channels you choose and a phone number if you enter one. We use this to identify you and sign you in, provide the service, answer support requests and prevent abuse, and keep it until you delete your account."], ["One account across our sites", "QURATOR, LUFT, Life Junjun, Perpline and CHAINBRIEF share one sign-in system run by the same operator. You consent separately on each site and can leave each site separately. We only send promotions through channels you agreed to, from the senders listed on the consent screen."], ["Processors and transfers", "Accounts and sign-in are handled by Supabase Inc. (USA). Account data is stored in the Seoul region (AWS ap-northeast-2) and the processor may access it from abroad for operations and support. Data is sent over HTTPS when you sign up or sign in and kept until you delete your account or the contract with the processor ends. Email or messaging providers: to be announced here before we start sending."], ["Promotions", "We send promotions only to people who opted in, per channel (email, KakaoTalk, text), and between 9 pm and 8 am only with a separate opt-in. Each message carries an (Ad) label, our name and contact, and a free way to opt out. Change your choices any time under Account > Marketing preferences; changes apply immediately and we confirm them on screen. We remind opted-in members of their choice every two years. Consent records (channel, time, wording version, hashed IP and browser data) are kept as proof until you delete your account."], ["Age", "You must be 14 or older to create an account. If we learn we collected data from a child under 14, we delete it."], ["Deleting your account", "Go to Account > Delete account. You can leave this site only or every site that uses the account; with no memberships left, the account and its data (including consent records) are deleted immediately. Payment and contract records that the law requires us to keep are separated from the account and kept only for that period. You can also disconnect the social login in your Google, Kakao or Apple settings."]]
    LEGAL_TERMS = [["Accounts", "Accounts are optional. You create one by agreeing to these terms and the privacy notice, confirming you are 14 or older, and verifying with Google, Apple or email. Marketing consent is optional and does not affect your account."], ["Your responsibilities", "Keep your sign-in method secure and do not share or transfer your account. Tell us on Telegram if you think your account was misused."], ["One account across our sites", "QURATOR, LUFT, Life Junjun, Perpline and CHAINBRIEF share one sign-in system. Each site's own terms apply to that site."], ["Leaving", "You can delete your account at any time under Account > Delete account. We may restrict an account that impersonates someone else or deliberately disrupts the service, after notice."], ["Notices", "We contact members by the registered email or on screen. Service notices such as terms changes and security alerts are not promotions and may be sent regardless of marketing consent."]]
    def legal_page(fname, title, lede, base, secs):
        body = "".join(f"<h2>{esc(h)}</h2><p>{esc(t)}</p>" for h, t in base + secs)
        d = full_doc(head(f"{title} | {CONFIG['brand']}", lede, f"{CONFIG['domain']}/{fname}") +
            f"""<!--BODY-->{header('')}<main><section class="hero center" style="min-height:0;padding:56px 20px 8px"><span class="label">Legal</span><h1>{esc(title)}</h1><p class="lede">{esc(lede)}</p></section>
<style>.legal h2{{margin:40px 0 10px;font-size:clamp(22px,4vw,28px);line-height:1.2}}.legal p{{margin:0}}</style>
<section class="wrap legal" style="max-width:760px;padding-bottom:72px;line-height:1.7">{body}<p class="fine" style="margin-top:32px">Effective from the day accounts open. Questions: Telegram <a href="{TG_DM}" target="_blank" rel="noopener">@{CONFIG['telegram_dm']}</a>.</p></section></main>{FAB}{footer('')}<script>{COMMON_JS}btcPill();</script>""")
        (OUT / fname).write_text(d, encoding="utf-8")
    legal_page("privacy.html", "Privacy notice", "What Perpline collects, why, and how to delete it.", [
        ("Without an account", "We count visits with Google Analytics 4 (pages viewed, device type, approximate region). Advertising features and Google signals are off, and in the EEA, UK and Switzerland it runs without cookies. Opt out with your browser settings or the Google Analytics opt-out add-on. Sign-up links to exchanges may also record a click for our ad network. When you contact us on Telegram, Telegram's own policy applies to that chat."),
    ], LEGAL_PRIV)
    legal_page("terms.html", "Terms of use", "The rules for using Perpline and a Perpline account.", [
        ("What Perpline is", "Perpline lists crypto futures exchanges with referral links and pays part of the referral commission back to you as a fee rebate. Nothing here is financial advice. Perpline is not directed at residents of the Republic of Korea, the United States or any jurisdiction where the listed exchanges are not licensed to serve local users."),
    ], LEGAL_TERMS)
    # partners.html — revenue-share program for trading communities and creators (Sejun 2026-11-24: 1·2·3 다 하자)
    # Partner link = any Perpline URL + ?ref=<name>. growth_kit stores it 30 days, tags Savri events (src) and the Telegram claim text (Via: name).
    PARTNER_SHARE = 50  # % of what Perpline keeps after the trader's rebate
    p_apply = TG_DM + "?text=" + urllib.parse.quote("Hi Perpline, I'd like to join the partner program.\nChannel / group link: \nAudience size: \nMain countries: ")
    p_steps = [
        ("Get your link", f"Add <b>?ref=yourname</b> to any Perpline page. For example <code>perpline.tech/?ref=yourname</code> or the <a href=\"tools/futures-fee-calculator.html\">fee calculator</a> with <code>?ref=yourname</code>. We confirm your name on Telegram."),
        ("Your traders get their rebate", "They open an exchange account through Perpline and claim 40–60% of their trading fees back, paid every Monday in USDT. Nothing changes in what they pay the exchange."),
        (f"You get {PARTNER_SHARE}% of our share", f"Each month we pay you {PARTNER_SHARE}% of what Perpline keeps from the traders you referred, after their rebate, in USDT. It continues for as long as they trade."),
    ]
    p_faq = [
        ("Who is this for?", "Telegram trading groups, YouTube and X creators, Discord servers and newsletters with an audience of futures traders outside the United States and Korea."),
        ("How do you know who came from me?", "Visits through your link are remembered for 30 days, and the rebate claim your traders send us is tagged with your name. You get a monthly statement with sign-ups, claims and your payout."),
        ("Is there an upfront fee or a posting quota?", "No. There is no fee, no minimum and no fixed posting schedule. Mention Perpline when it fits your content."),
        ("What is not allowed?", "Promising profits, spamming groups you do not run, posting to people in the United States or Korea, or hiding that your link is a referral link. Breaking these ends the partnership."),
        ("Which exchanges are included?", f"All {len(VENUES)} exchanges on our list, including OKX, Bitget, BingX, BloFin, Gate and Bitunix."),
    ]
    steps_html = "".join(f'<li><span class="pn">{i+1:02d}</span><h3>{esc(t)}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(p_steps))
    faq_html = "".join(f"<h2>{esc(q)}</h2><p>{esc(a)}</p>" for q, a in p_faq)
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p_faq]}, ensure_ascii=False)
    pd = full_doc(head(f"Partner Program: {PARTNER_SHARE}% Revenue Share for Trading Communities | {CONFIG['brand']}",
        f"Run a trading group or channel? Send futures traders to Perpline and earn {PARTNER_SHARE}% of our commission every month in USDT. No fee, no posting quota.",
        f"{CONFIG['domain']}/partners.html", extra_ld=f'<script type="application/ld+json">{faq_ld}</script>') +
        f"""<!--BODY-->{header('')}<main><section class="hero center" style="min-height:0;padding:56px 20px 8px"><span class="label">Partner program</span><h1>Bring traders. <em>Split the commission.</em></h1>
<p class="lede">Your audience gets 40–60% of their futures fees back. You get {PARTNER_SHARE}% of what we keep, every month in USDT.</p>
<div class="cta"><a class="btn" href="{esc(p_apply)}" target="_blank" rel="noopener">Apply on Telegram</a><a class="btn line" href="index.html">See the exchanges</a></div></section>
<style>.psteps{{list-style:none;margin:48px auto 0;padding:0;display:grid;gap:28px;grid-template-columns:repeat(3,minmax(0,1fr));max-width:1040px}}.psteps li{{border-top:1px solid var(--ink);padding-top:16px}}.psteps .pn{{font:12px/1 'Tenor Sans',sans-serif;letter-spacing:.2em;color:var(--tone)}}.psteps h3{{margin:12px 0 8px;font-size:22px;line-height:1.2}}.psteps p{{margin:0;line-height:1.6}}.psteps code,.legal code{{font-size:.92em;background:rgba(0,0,0,.05);padding:1px 5px;white-space:nowrap}}@media (max-width:820px){{.psteps{{grid-template-columns:1fr}}}}.legal h2{{margin:40px 0 10px;font-size:clamp(22px,4vw,28px);line-height:1.2}}.legal p{{margin:0}}</style>
<section class="wrap"><ol class="psteps">{steps_html}</ol></section>
<section class="wrap legal" style="max-width:760px;padding:24px 20px 72px;line-height:1.7">{faq_html}
<p style="margin-top:40px"><a class="btn" href="{esc(p_apply)}" target="_blank" rel="noopener">Apply on Telegram</a></p>
<p class="fine" style="margin-top:20px">Payouts are made by {CONFIG['brand']} from the referral commission the exchanges pay us. Leveraged derivatives carry a high risk of loss; partners must not present Perpline as investment advice.</p></section></main>{FAB}{footer('')}<script>{COMMON_JS}btcPill();</script>""")
    (OUT / "partners.html").write_text(pd, encoding="utf-8")
    today = datetime.date.today().isoformat()
    # lastmod: 매 빌드 '오늘'로 찍지 않고, 페이지 내용(빌드 날짜·시황 숫자 등 매일 바뀌는 줄 제외)이 바뀐 날만 올린다.
    # 기록은 src/lastmod.json(경로 → [내용 해시, 날짜]). 가이드는 guides.py의 modified와 비교해 더 늦은 날짜.
    lm_path = pathlib.Path(__file__).parent / "lastmod.json"
    try: lm = json.loads(lm_path.read_text(encoding="utf-8"))
    except Exception: lm = {}
    import hashlib
    def _norm(t):
        t = re.sub(r"<script\b[^>]*>.*?</script>", "", t, flags=re.S)  # 시세·피드 JS 제외
        t = re.sub(r"20\d\d-\d\d-\d\d|\b\d{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* 20\d\d", "", t)
        return hashlib.sha1(t.encode("utf-8")).hexdigest()[:16]
    def lastmod_for(u):
        rel = u[len(CONFIG["domain"]):].lstrip("/") or "index.html"
        if rel.endswith("/"): rel += "index.html"
        f = OUT / rel
        if not f.exists(): return today
        h = _norm(f.read_text(encoding="utf-8"))
        prev = lm.get(rel)
        d = prev[1] if prev and prev[0] == h else today
        lm[rel] = [h, d]
        return d
    urls = [CONFIG["domain"] + "/", CONFIG["domain"] + "/returns.html", CONFIG["domain"] + "/projects.html", CONFIG["domain"] + "/alphax.html", CONFIG["domain"] + "/privacy.html", CONFIG["domain"] + "/terms.html", CONFIG["domain"] + "/partners.html"] + [f"{CONFIG['domain']}/exchanges/{v['slug']}.html" for v in ranked(VENUES)] + guide_urls
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"  <url><loc>{u}</loc><lastmod>{lastmod_for(u)}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    lm_path.write_text(json.dumps(lm, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {CONFIG['domain']}/sitemap.xml\n", encoding="utf-8")
    # public feed for partner sites (CHAINBRIEF exchange sheet reads this — same origin on github.io)
    def logo_url(v):
        for ext in ("svg", "png", "webp"):
            if (LOGO_DIR / f"{v['slug']}.{ext}").exists(): return f"{CONFIG['domain']}/assets/logos/{v['slug']}.{ext}"
        return LOGOS.get(v["slug"])
    feed = sorted(VENUES, key=lambda v: (-v["rebate"], v["taker"] if v["taker"] is not None else 9))
    (OUT / "api").mkdir(exist_ok=True)
    (OUT / "api" / "venues.json").write_text(json.dumps({
        "brand": CONFIG["brand"], "url": CONFIG["domain"] + "/", "telegram": CONFIG["telegram_dm"],
        "feesChecked": CONFIG["fees_checked"], "eligibility": "Not available to residents of South Korea or the United States.",
        "venues": [{"slug": v["slug"], "name": v["name"], "rebate": v["rebate"], "maker": v["maker"], "taker": v["taker"],
                    "ref": link(v, "chainbrief"), "logo": logo_url(v),
                    "page": f"{CONFIG['domain']}/exchanges/{v['slug']}.html"} for v in feed],
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    wdir = OUT / "worker"; wdir.mkdir(exist_ok=True)
    tpl = (pathlib.Path(__file__).resolve().parent / "worker.template.js").read_text(encoding="utf-8")
    refs = {v["slug"]: v["ref"] for v in VENUES + DEX}
    (wdir / "worker.js").write_text(tpl.replace("/*REFS*/{}", json.dumps(refs, indent=2)), encoding="utf-8")
    print("built", len(VENUES), "exchange pages ->", OUT)

if __name__ == "__main__":
    build()
