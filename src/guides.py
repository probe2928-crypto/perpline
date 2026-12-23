"""Perpline · Guides — long-form English fee guides for search (guides/<slug>.html).
Rules: only fee numbers checked on the exchange's own pages (source link + date in the text),
no Korea/US targeting, no return promises or price calls. Referral links and rebates come from VENUES."""
import json

# footer links (slug, anchor text) — keep in sync with _guides()
LINKS = [("bitget-futures-fees", "Bitget futures fees explained"), ("maker-vs-taker-fees", "Maker vs taker fees in futures"), ("how-funding-fees-work", "How funding fees work"), ("how-fee-rebates-work", "How futures fee rebates work"), ("futures-break-even-price", "Futures break-even price after fees"), ("crypto-scalping-fees", "Crypto scalping fees per trade"), ("bitget-uid", "How to find your Bitget UID"), ("okx-futures-fees", "OKX futures fees explained"), ("okx-vs-bitget-futures-fees", "OKX vs Bitget futures fees"), ("okx-uid", "How to find your OKX UID"), ("bingx-futures-fees", "BingX futures fees explained"), ("bingx-vs-bitget-futures-fees", "BingX vs Bitget futures fees"), ("bitunix-futures-fees", "Bitunix futures fees explained"), ("gate-futures-fees", "Gate futures fees explained"), ("bingx-uid", "How to find your BingX UID"), ("btcc-futures-fees", "BTCC futures fees explained"), ("btcc-vs-bitunix-futures-fees", "BTCC vs Bitunix futures fees"), ("bitunix-vs-bingx-futures-fees", "Bitunix vs BingX futures fees"), ("gate-uid", "How to find your Gate UID"), ("okx-vs-bingx-futures-fees", "OKX vs BingX futures fees"), ("okx-vs-gate-futures-fees", "OKX vs Gate futures fees"), ("btcc-vs-okx-futures-fees", "BTCC vs OKX futures fees"), ("bitget-vs-bitunix-futures-fees", "Bitget vs Bitunix futures fees"), ("btcc-vs-bingx-futures-fees", "BTCC vs BingX futures fees"), ("bitget-vs-btcc-futures-fees", "Bitget vs BTCC futures fees"), ("okx-vs-bitunix-futures-fees", "OKX vs Bitunix futures fees"), ("bitget-vs-gate-futures-fees", "Bitget vs Gate futures fees"), ("bingx-vs-gate-futures-fees", "BingX vs Gate futures fees"), ("bitunix-vs-gate-futures-fees", "Bitunix vs Gate futures fees"), ("btcc-vs-gate-futures-fees", "BTCC vs Gate futures fees"), ("lowest-futures-fees", "Lowest crypto futures fees, ranked"), ("futures-fees-leverage", "Futures fees and leverage"), ("bitunix-sign-up", "Bitunix sign-up guide"), ("btcc-sign-up", "BTCC sign-up guide"), ("bingx-sign-up", "BingX sign-up guide"), ("bitget-sign-up", "Bitget sign-up guide"), ("okx-sign-up", "OKX sign-up guide"), ("gate-sign-up", "Gate sign-up guide"), ("bitget-stock-perps-fees", "Bitget stock perps fees"), ("orangex-futures-fees", "OrangeX futures fees explained"), ("binance-futures-fees", "Binance futures fees explained"), ("blofin-futures-fees", "BloFin futures fees explained"), ("deepcoin-futures-fees", "Deepcoin futures fees explained"), ("blofin-sign-up", "BloFin sign-up guide"), ("blofin-vs-bitget-futures-fees", "BloFin vs Bitget futures fees"), ("binance-vs-okx-futures-fees", "Binance vs OKX futures fees"), ("blofin-vs-okx-futures-fees", "BloFin vs OKX futures fees"), ("blofin-vs-bitunix-futures-fees", "BloFin vs Bitunix futures fees"), ("binance-vs-bitget-futures-fees", "Binance vs Bitget futures fees"), ("binance-vs-blofin-futures-fees", "Binance vs BloFin futures fees"), ("binance-vs-bingx-futures-fees", "Binance vs BingX futures fees"), ("blofin-vs-bingx-futures-fees", "BloFin vs BingX futures fees"), ("binance-vs-btcc-futures-fees", "Binance vs BTCC futures fees"), ("binance-vs-bitunix-futures-fees", "Binance vs Bitunix futures fees"), ("binance-vs-gate-futures-fees", "Binance vs Gate futures fees"), ("binance-sign-up", "Binance sign-up guide"), ("btcc-vs-blofin-futures-fees", "BTCC vs BloFin futures fees"), ("blofin-uid", "How to find your BloFin UID"), ("blofin-vs-gate-futures-fees", "BloFin vs Gate futures fees"), ("binance-uid", "How to find your Binance UID"), ("crypto-liquidation-fees", "Crypto liquidation fees compared"), ("reduce-crypto-futures-fees", "How to lower your futures fees"), ("deepcoin-vs-bitget-futures-fees", "Deepcoin vs Bitget futures fees"), ("binance-vs-deepcoin-futures-fees", "Binance vs Deepcoin futures fees")]

CSS = """
.gd-hero{padding-block:clamp(48px,7vw,96px) clamp(28px,4vw,48px);border-bottom:1px solid var(--hair)}
.gd-hero h1{font-size:clamp(40px,6vw,80px);line-height:1;max-width:18ch;margin:16px 0 18px}
.gd-hero .lede{max-width:58ch}
.gd-meta{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:22px}
.gd{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:clamp(32px,6vw,88px);padding-block:clamp(40px,6vw,80px)}
@media (max-width:960px){.gd{grid-template-columns:1fr}}
.gd-body{min-width:0;max-width:68ch}
.gd-body h2{font-size:clamp(28px,3.2vw,40px);margin:56px 0 18px;line-height:1.1}
.gd-body h2:first-child{margin-top:0}
.gd-body p,.gd-body li{font-size:18px;font-weight:300;line-height:1.7}
.gd-body p + p{margin-top:16px}
.gd-body a{text-underline-offset:3px}
.gd-body ul{margin:16px 0 0;padding-left:20px}
.gd-body ul li + li{margin-top:8px}
.gd-body .src{font-size:13.5px;color:var(--muted);margin-top:14px}
.gd-tbl{width:100%;border-collapse:collapse;margin:22px 0 6px;font-variant-numeric:tabular-nums}
.gd-tbl th,.gd-tbl td{text-align:left;padding:13px 10px 13px 0;border-bottom:1px solid var(--hair);font-size:15.5px;vertical-align:top}
.gd-tbl th{font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--muted);font-weight:500;border-bottom:1px solid var(--ink)}
.gd-tbl td:last-child,.gd-tbl th:last-child{text-align:right;padding-right:0}
.gd-tbl tr.tot td{font-weight:500}
.gd-tbl tr.tot td:last-child{font-family:var(--display);font-size:22px;color:var(--tone);font-weight:400}
.gd-scroll{overflow-x:auto}
.gd-steps{list-style:none;margin:20px 0 0;padding:0;border-top:1px solid var(--ink);counter-reset:s}
.gd-steps li{display:grid;grid-template-columns:48px minmax(0,1fr);gap:12px;padding-block:18px;border-bottom:1px solid var(--hair);counter-increment:s}
.gd-steps li::before{content:counter(s);font-family:var(--display);font-style:italic;font-size:26px;color:var(--tone);line-height:1.1}
.gd-steps b{font-weight:500;display:block;margin-bottom:2px}
.gd-steps p{font-size:16px!important;color:var(--muted)}
.gd-risk{margin-top:56px;padding:24px;border:1px solid var(--ink)}
.gd-risk h2{margin-top:0!important;font-size:26px!important}
.gd-risk p{font-size:15.5px!important}
.gd-mid{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px 20px;margin:40px 0 0;padding:18px 20px;border:1px solid var(--ink)}
.gd-mid .fine{display:block;font-size:13.5px;color:var(--muted);margin-top:4px;max-width:34ch}
.gd-mid .btn{white-space:nowrap}
@media (max-width:560px){.gd-mid .btn{width:100%;text-align:center}}
.gd-side{align-self:start;position:sticky;top:88px;display:flex;flex-direction:column;gap:18px}
@media (max-width:960px){.gd-side{position:static}}
.gd-card{border-top:1px solid var(--ink);padding-top:18px;display:flex;flex-direction:column;gap:10px}
.gd-card b.big{font-family:var(--display);font-weight:400;font-size:44px;line-height:1;color:var(--tone)}
.gd-card .btn{justify-content:center;text-align:center}
.gd-faq{margin-top:56px}
.gd-top{display:none}
@media (max-width:960px){.gd-top{display:grid;grid-template-columns:minmax(0,1fr);gap:10px;margin-top:22px;padding-top:16px;border-top:1px solid var(--ink)}
.gd-top .row{display:flex;align-items:baseline;justify-content:space-between;gap:12px}
.gd-top b{font-family:var(--display);font-weight:400;font-size:30px;line-height:1;color:var(--tone)}
.gd-top .btn{width:100%;min-height:52px;font-size:15px;letter-spacing:.02em;text-transform:none}}
"""


def _guides(V, pct, net, link, config, tg_dm):
    """Guide data. Each guide is built from the live VENUES entry so the rebate and link never drift."""
    out = []

    # ---- Bitget futures fees ---------------------------------------------------------------
    b = V["bitget"]
    # Verified 2026-11-03 on Bitget's own "Bitget Trading Fees FAQ" (updated 2026-08-20):
    # standard futures 0.02% maker / 0.06% taker, funding exchanged every 8 hours.
    MAKER, TAKER = 0.02, 0.06
    assert (b["maker"], b["taker"]) == (MAKER, TAKER), "Bitget fee in VENUES no longer matches the verified guide numbers"
    r = b["rebate"]
    FAQ_URL = "https://www.bitget.com/support/articles/12560603892734"
    BRK_URL = "https://www.bitget.com/support/articles/12560603825829"
    signup = link(b, "guide-bitget-fees")
    pos = 10000
    t_side, m_side = pos * TAKER / 100, pos * MAKER / 100
    rt_t = t_side * 2                 # market in, market out
    rt_mix = m_side + t_side          # limit in, market out
    n = 20
    mo_t, mo_mix = rt_t * n, rt_mix * n
    back_t, back_mix = mo_t * r / 100, mo_mix * r / 100
    eff_t, eff_m = net(TAKER, r), net(MAKER, r)
    def usd(x): return f"${x:,.2f}"

    body = f"""
<h2>The short version</h2>
<p>On a standard Bitget account, USDT-margined perpetual futures cost <b>{pct(MAKER)} for maker orders and {pct(TAKER)} for taker orders</b>. Those are the rates Bitget lists in its own trading fees FAQ, which we checked on 3 November 2026. Bitget says the rate falls as you climb its VIP levels, which depend on trading volume, assets or BGB holdings.</p>
<p>Most traders who search for "Bitget futures fees" are not VIPs. They pay the standard rate, often as a taker, and the cost adds up faster than the small percentages suggest. This guide shows how the fee is calculated, what a normal month of trading costs in dollars, and how a {r}% fee rebate through {config['brand']} changes that number.</p>
<p class="src">Source: <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a> (Bitget support centre, updated 20 Aug 2026), checked 3 Nov 2026. Your live account rate is shown in Bitget's fee page after you log in and always takes precedence.</p>

<h2>Maker or taker: which one are you paying?</h2>
<p>Every futures fill on Bitget is either a maker or a taker trade. A <b>maker</b> order adds liquidity: a limit order that rests on the order book until someone else trades against it. A <b>taker</b> order removes liquidity: a market order, or a limit order priced so that it fills immediately.</p>
<p>The gap matters. At the standard rate, taking costs three times as much as making ({pct(TAKER)} against {pct(MAKER)}). Stop-losses and most fast exits are taker trades, so even patient traders end up paying the higher rate on part of their volume.</p>

<h2>How the fee is calculated</h2>
<p>Bitget charges the fee on the value of the order, not on your margin. In its <a href="https://www.bitget.com/academy/Fee-Structure-and-Fee-Calculations-on-Bitget" target="_blank" rel="noopener">fee calculation guide</a> the exchange puts it simply: transaction fee equals order value times fee rate. Leverage does not change the rate, but it does change the order value you can open with the same margin, which is why fees feel heavier at high leverage.</p>
<p>Take a {usd(pos)} position. A taker fill costs {usd(pos)} × {pct(TAKER)} = <b>{usd(t_side)}</b>. A maker fill costs {usd(pos)} × {pct(MAKER)} = <b>{usd(m_side)}</b>. You pay once to open and again to close, so a full round trip with market orders on both sides costs {usd(rt_t)}.</p>

<h2>What a month of trading costs, before and after the rebate</h2>
<p>Here are two common patterns, each with twenty {usd(pos)} round trips in a month. The first uses market orders in and out. The second opens with a resting limit order and closes with a market order, which is how many swing traders actually work.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Per month</th><th>Market in, market out</th><th>Limit in, market out</th></tr></thead>
  <tbody>
    <tr><td>Fee per round trip</td><td>{usd(rt_t)}</td><td>{usd(rt_mix)}</td></tr>
    <tr><td>Fees paid to Bitget (20 round trips)</td><td>{usd(mo_t)}</td><td>{usd(mo_mix)}</td></tr>
    <tr><td>{config['brand']} rebate ({r}%)</td><td>+{usd(back_t)}</td><td>+{usd(back_mix)}</td></tr>
    <tr class="tot"><td>Net trading cost</td><td>{usd(mo_t - back_t)}</td><td>{usd(mo_mix - back_mix)}</td></tr>
  </tbody>
</table></div>
<p class="src">Standard rates {pct(MAKER)} / {pct(TAKER)} from Bitget's FAQ, checked 3 Nov 2026. Funding payments and any VIP discount are not included. The example is arithmetic, not a forecast of your trading.</p>
<p>Put another way, the {r}% rebate brings the taker rate you effectively pay from {pct(TAKER)} to <b>{pct(eff_t)}</b>, and the maker rate from {pct(MAKER)} to {pct(eff_m)}. You still pay Bitget's normal fee at the moment you trade. The rebate is paid back to you afterwards by {config['brand']}, in USDT, every Monday.</p>

<h2>Bitget spot fees vs futures fees</h2>
<p>If you searched for "Bitget trading fees", you may have seen two different numbers. They belong to two different products. Bitget's own fee FAQ lists a standard <b>spot</b> fee of 0.1% for both makers and takers, and a standard <b>futures</b> fee of {pct(MAKER)} maker and {pct(TAKER)} taker.</p>
<div class="tbl"><table>
  <thead><tr><th></th><th>Maker</th><th>Taker</th></tr></thead>
  <tbody>
    <tr><td>Spot (standard)</td><td>0.1%</td><td>0.1%</td></tr>
    <tr><td>USDT-M futures (standard)</td><td>{pct(MAKER)}</td><td>{pct(TAKER)}</td></tr>
  </tbody>
</table></div>
<p class="src">From Bitget's trading fees FAQ (<a href="{FAQ_URL}" rel="nofollow noopener" target="_blank">bitget.com</a>), checked 23 Nov 2026. VIP levels can lower both, and any BGB discount is listed on Bitget's live fee schedule. The rate shown in your account applies.</p>
<p>The futures percentage looks smaller, but it is charged on the full position value, leverage included. A 10x position on $1,000 of margin pays fees on $10,000. That is why the monthly table above matters more than the headline rate. The {config['brand']} rebate covers futures trading fees only; it does not apply to spot trades.</p>

<h2>Funding is a separate cost</h2>
<p>Perpetual futures also carry funding payments, and they are easy to confuse with trading fees. Bitget's FAQ says funding is exchanged between long and short holders every 8 hours, and its fee breakdown gives the formula as position value times the funding rate. Depending on which side of the market you are on, you either pay or receive it.</p>
<p>Funding goes from trader to trader, not to the exchange, so no rebate applies to it. If you hold positions for days, check the current funding rate and the countdown on the contract page before you open. For a short-term trader, the trading fee is often the bigger and more predictable line on the bill.</p>
<p class="src">Source: <a href="{BRK_URL}" target="_blank" rel="noopener">Understanding Bitget's Fees</a> and the <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a>, checked 3 Nov 2026.</p>

<h2>Three ways to pay less on Bitget</h2>
<ul>
  <li><b>Use limit orders where you can.</b> Entering with a resting limit order instead of a market order cuts that leg from {pct(TAKER)} to {pct(MAKER)}.</li>
  <li><b>Check your VIP level.</b> Bitget lowers fees as volume, assets or BGB holdings grow. The thresholds change, so read them on Bitget's own fee schedule rather than on third-party lists.</li>
  <li><b>Get part of the fee back.</b> Open your account through a fee-rebate partner and a share of every fee you pay comes back. Through {config['brand']} it is {r}% on Bitget, paid weekly in USDT.</li>
</ul>
<p>Before choosing an exchange on fees alone, compare the rate you would actually pay after rebates. Our <a href="../index.html#venues">exchange ranking</a> lists all eleven venues by taker fee, and the <a href="../index.html#fees">fee calculator</a> lets you enter your own size and number of trades.</p>

<h2>How to sign up and claim the {r}% rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new Bitget account through our link</b><p>Use the sign-up button on this page. The referral is attached by the link, so there is no code to type. It only works for a new account.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Set a strong password and two-factor authentication, then complete identity verification if Bitget asks for it in your country.</p></div></li>
  <li><div><b>Copy your UID</b><p>Open your profile in the Bitget app or website. The UID is the account number shown there.</p></div></li>
  <li><div><b>Send "Bitget + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send your password, 2FA codes or API keys.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>The rebate for the previous week arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p style="margin-top:20px">There is more on the account itself, including the full list of steps, on our <a href="../exchanges/bitget.html">Bitget referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you more than you expect, quickly, and can wipe out your whole margin. Start with low leverage and only trade money you can afford to lose. A fee rebate lowers your costs; it does not make a losing strategy profitable.</p>
  <p style="margin-top:12px">Bitget decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice, and {config['brand']} earns a referral commission, part of which it shares with you as the rebate.</p>
</div>
"""
    faqs = [
        ("What are Bitget's futures trading fees?",
         f"On a standard account, Bitget's USDT-margined perpetual futures cost {pct(MAKER)} for maker orders and {pct(TAKER)} for taker orders, according to Bitget's own trading fees FAQ (checked 3 November 2026). VIP levels pay less. The rate shown in your logged-in account always applies."),
        ("How do I get a discount on Bitget futures fees?",
         f"Use limit orders to pay the maker rate, move up Bitget's VIP levels, or open a new account through a fee-rebate partner. Through {config['brand']}, {r}% of the Bitget futures fees you pay comes back in USDT every Monday, which brings the effective taker rate to {pct(eff_t)}."),
        ("Does the rebate cover Bitget funding fees?",
         "No. Funding is exchanged between long and short traders every 8 hours and does not go to the exchange, so there is no commission on it to share. The rebate applies only to the trading fees you pay."),
    ]
    out.append(dict(
        slug="bitget-futures-fees",
        venue=b,
        title=f"Bitget Trading Fees 2026: Futures, Spot & a {r}% Rebate | {config['brand']}",
        h1="Bitget futures fees, <em>explained in dollars.</em>",
        crumb="Bitget futures fees",
        desc=(f"Bitget fees: futures {pct(MAKER)} maker / {pct(TAKER)} taker, spot 0.1%. What a month of trades really costs, "
              f"how funding differs, and how a {r}% rebate cuts futures taker to {pct(eff_t)}."),
        lede=(f"The standard rate is {pct(MAKER)} maker and {pct(TAKER)} taker. Here is what that adds up to in a normal month, "
              f"where funding fits in, and how to get {r}% of it back."),
        published="2026-11-03", modified="2026-11-23", checked="23 Nov 2026",
        keyword="bitget futures fees",
        body=body, faqs=faqs, signup=signup,
        side_big=pct(eff_t), side_label=f"Taker you effectively pay after the {r}% rebate (standard {pct(TAKER)})",
    ))

    # ---- Maker vs taker fees (general explainer, Bitget used for the worked numbers) -------------
    # Numbers: Bitget standard futures 0.02% maker / 0.06% taker, verified 2026-11-03 on Bitget's own
    # Trading Fees FAQ (same check as the Bitget guide above). Definitions and the
    # "commission fee = notional value * fee rate" formula read 2026-11-05 on BloFin's help centre.
    ex = V["bitget"]
    assert (ex["maker"], ex["taker"]) == (MAKER, TAKER), "Bitget fee in VENUES no longer matches the verified guide numbers"
    r2 = ex["rebate"]
    BLOFIN_FEE_URL = "https://blofin.zendesk.com/hc/en-us/articles/6228682731151-Trading-Fee"
    signup2 = link(ex, "guide-maker-taker")
    def d(x): return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    margin, lev = 2000, 10
    notional = margin * lev
    f_t, f_m = notional * TAKER / 100, notional * MAKER / 100
    trips = 30
    mixes = [("Market in, market out", f_t + f_t), ("Limit in, market out", f_m + f_t), ("Limit in, limit out", f_m + f_m)]
    rows2 = "".join(
        f"<tr><td>{name}</td><td>{d(rt)}</td><td>{d(rt * trips)}</td><td>+{d(rt * trips * r2 / 100)}</td><td>{d(rt * trips * (1 - r2 / 100))}</td></tr>"
        for name, rt in mixes)
    worst, best = mixes[0][1] * trips, mixes[2][1] * trips
    half = round((MAKER + TAKER) / 2, 4)
    body2 = f"""
<h2>The short version</h2>
<p>Every futures trade you make is charged as either a <b>maker</b> or a <b>taker</b>. Makers add orders to the book and wait. Takers trade against orders that are already there. Almost every exchange charges takers more, often two or three times more, and most retail traders pay the taker rate on far more of their volume than they realise.</p>
<p>This guide explains how an order ends up on one side or the other, how the fee is worked out in dollars, and what a realistic month looks like when you shift part of your trading from taker to maker. We use Bitget's standard USDT-margined futures rates ({pct(MAKER)} maker, {pct(TAKER)} taker, checked on Bitget's own fee FAQ on 3 November 2026) for the worked numbers, because they are typical of the market. The logic is the same on any venue in our <a href="../index.html#venues">exchange ranking</a>.</p>

<h2>What makes an order a maker or a taker</h2>
<p>The label is not about whether you are buying or selling, or long or short. It depends only on what your order does to the order book at the moment it is placed.</p>
<ul>
  <li><b>Taker:</b> an order that fills straight away against resting orders. BloFin's help centre describes it as an order that trades immediately before going on the order book. Market orders are always takers.</li>
  <li><b>Maker:</b> an order that sits on the book, in whole or in part, until someone else fills it. A limit order placed below the current price when buying, or above it when selling, is the usual example.</li>
</ul>
<p>A limit order is not automatically a maker order. If you place a buy limit above the best ask, it crosses the spread and fills at once, so it is charged as a taker. Many exchanges offer a "post-only" option that cancels the order instead of letting it take, which is the simplest way to guarantee the maker rate when you are entering a position.</p>
<p>The trades that quietly push traders onto the taker rate are exits. A stop-loss that triggers a market order is a taker trade. So is closing a position in a hurry, and a liquidation is charged at the taker rate or more (see <a href="crypto-liquidation-fees.html">crypto liquidation fees</a>). Even a patient trader who enters with limit orders usually pays the taker rate on a good share of exits.</p>
<p class="src">Source: <a href="{BLOFIN_FEE_URL}" target="_blank" rel="noopener">BloFin help centre, "Trading Fee"</a>, read 5 Nov 2026.</p>

<h2>How the fee is calculated</h2>
<p>Futures fees are charged on the full value of the position, not on the margin you put up. BloFin's help centre writes the formula as <i>commission fee = notional value × fee rate</i>, and Bitget's fee guide says the same in different words. Leverage does not change the rate. It changes the notional value you can open with the same margin, which is why fees feel so much heavier at high leverage.</p>
<p>Say you post {d(margin)} of margin at {lev}x. That opens a {d(notional)} position. At Bitget's standard rates:</p>
<ul>
  <li>Opening with a market order costs {d(notional)} × {pct(TAKER)} = <b>{d(f_t)}</b>.</li>
  <li>Opening with a resting limit order costs {d(notional)} × {pct(MAKER)} = <b>{d(f_m)}</b>.</li>
</ul>
<p>You pay again when you close. A round trip with market orders on both sides costs {d(f_t * 2)}, which is {(f_t * 2) / margin * 100:.1f}% of the margin you posted, before the price has moved at all.</p>

<h2>A month of trading: three order habits compared</h2>
<p>Here is the same trader making {trips} round trips of {d(notional)} in a month, with three different habits. The rebate column shows what comes back through {config['brand']}'s {r2}% rebate on Bitget.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Habit</th><th>Per round trip</th><th>Fees for {trips}</th><th>Rebate {r2}%</th><th>Net cost</th></tr></thead>
  <tbody>{rows2}</tbody>
</table></div>
<p class="src">Bitget standard futures rates {pct(MAKER)} / {pct(TAKER)}, from the <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a>, checked 3 Nov 2026. Funding and VIP discounts are not included. The table is arithmetic, not a forecast of your trading.</p>
<p>The gap between the first and last row is {d(worst - best)} a month on fees alone. Few people can trade only with limit orders, and nobody should skip a stop-loss to save a fee. The realistic target is the middle row: enter with limit orders when you are not in a hurry and accept the taker rate on exits.</p>
<p>A useful way to think about it is your blended rate. If half your volume is maker and half is taker, you pay about {pct(half)} on average at these rates. Every bit of volume you move from taker to maker pulls that number down.</p>

<h2>Where a rebate fits in</h2>
<p>A fee rebate does not change which rate the exchange charges you. You still pay the normal maker or taker fee at the moment you trade. The exchange then pays the referrer a commission on those fees, and a rebate service hands part of it back to you.</p>
<p>Through {config['brand']}, {r2}% of the Bitget futures fees you pay comes back in USDT every Monday. That brings the taker rate you effectively pay from {pct(TAKER)} to <b>{pct(net(TAKER, r2))}</b>, and the maker rate from {pct(MAKER)} to {pct(net(MAKER, r2))}. Because the rebate is a percentage of whatever you paid, it helps most on the taker volume you cannot avoid.</p>
<p>Rebate rates differ by exchange. Our <a href="../index.html#venues">ranking of all eleven exchanges</a> sorts them by the taker fee you pay after the rebate, and the <a href="../index.html#fees">fee calculator</a> lets you plug in your own size and number of trades. If you want the Bitget detail, including funding, our <a href="bitget-futures-fees.html">Bitget futures fees guide</a> goes further.</p>

<h2>Four habits that cut your taker share</h2>
<ul>
  <li><b>Enter with limit or post-only orders</b> when the setup is not time-critical. Waiting a few ticks often costs less than the fee difference.</li>
  <li><b>Use limit take-profits.</b> A take-profit placed in advance rests on the book, so it is usually filled as a maker.</li>
  <li><b>Trade less often, in larger steps.</b> Fees scale with notional value, so ten small scalps cost the same in fees as one position ten times the size, and usually more once you count the extra exits.</li>
  <li><b>Check your account's rate after you log in.</b> Exchanges change fee tiers and run promotions. The rate on your own fee page always takes precedence over any guide, including this one.</li>
</ul>

<h2>How to sign up and claim the {r2}% rebate on Bitget</h2>
<ol class="gd-steps">
  <li><div><b>Open a new Bitget account through our link</b><p>The referral is attached by the sign-up button on this page, so there is no code to type. It works for new accounts only.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication and complete identity checks if Bitget asks for them where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>It is the account number shown on your profile in the Bitget app or website.</p></div></li>
  <li><div><b>Send "Bitget + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over.</p></div></li>
</ol>
<p style="margin-top:20px">Prefer another venue? Each exchange has its own page with the same steps, starting from the <a href="../index.html#venues">exchange list</a> or our <a href="../exchanges/bitget.html">Bitget referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you more than you expect, very quickly, and can wipe out your whole margin. Lower fees do not make a losing strategy profitable. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Each exchange decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice, and {config['brand']} earns a referral commission, part of which it shares with you as the rebate.</p>
</div>
"""
    faqs2 = [
        ("What is the difference between maker and taker fees?",
         f"A maker order rests on the order book until someone else fills it, so it adds liquidity. A taker order fills immediately against existing orders, so it removes liquidity. Exchanges charge takers more: on a standard Bitget futures account it is {pct(MAKER)} maker against {pct(TAKER)} taker (checked 3 November 2026)."),
        ("Is a limit order always charged the maker fee?",
         "No. A limit order priced through the market, such as a buy limit above the best ask, fills at once and is charged as a taker. Use a post-only option if you want the order cancelled rather than filled as a taker."),
        ("Does a fee rebate apply to both maker and taker fees?",
         f"Yes. The rebate is a share of the trading fees you actually pay, whichever side they come from. Through {config['brand']} on Bitget it is {r2}%, which brings the effective rates to {pct(net(MAKER, r2))} maker and {pct(net(TAKER, r2))} taker. Funding payments are not trading fees and are not rebated."),
    ]
    out.append(dict(
        slug="maker-vs-taker-fees",
        venue=ex,
        title=f"Maker vs Taker Fees in Crypto Futures: What You Really Pay | {config['brand']}",
        h1="Maker vs taker fees, <em>in real dollars.</em>",
        crumb="Maker vs taker fees",
        desc=(f"Maker vs taker fees in crypto futures, with dollar examples: why takers pay up to 3x more, "
              f"how the fee is calculated, and how a {r2}% rebate lowers both."),
        lede=("Most futures traders pay the taker rate far more often than they think. Here is how each order is classified, "
              "what the difference costs in a month, and how to keep more of it."),
        published="2026-11-05", modified="2026-11-05", checked="3 Nov 2026",
        keyword="maker vs taker fees",
        body=body2, faqs=faqs2, signup=signup2,
        side_big=pct(net(TAKER, r2)), side_label=f"Bitget taker you effectively pay after the {r2}% rebate (standard {pct(TAKER)})",
    ))

    # ---- How funding fees work (perpetual futures funding explainer, Bitget used for the worked numbers) ----
    # Facts used: Bitget Trading Fees FAQ (funding exchanged every 8 hours; standard futures 0.02% / 0.06%) and
    # "Understanding Bitget's Fees" (funding = position value x funding rate), both checked 2026-11-03 (same check as above).
    # BloFin help centre "Trading Fee" (commission fee = notional value x fee rate) re-read 2026-11-10.
    # Funding rates in the tables are labelled hypothetical round numbers for arithmetic only, not exchange data.
    fx = V["bitget"]
    assert (fx["maker"], fx["taker"]) == (MAKER, TAKER), "Bitget fee in VENUES no longer matches the verified guide numbers"
    r3 = fx["rebate"]
    signup3 = link(fx, "guide-funding")
    def m(x): return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos3 = 10000
    margin3, lev3 = 1000, 10
    per_day = 3  # 8-hour interval
    rates = [0.01, 0.03]
    holds = [("One funding time (8 hours)", 1), ("One day", per_day), ("One week", per_day * 7), ("30 days", per_day * 30)]
    rows3 = "".join(
        f"<tr><td>{h}</td>" + "".join(f"<td>{m(pos3 * fr / 100 * n)}</td>" for fr in rates) + "</tr>"
        for h, n in holds)
    rt3 = pos3 * TAKER / 100 * 2
    rt3_net = rt3 * (1 - r3 / 100)
    wk_fund = pos3 * rates[0] / 100 * per_day * 7
    body3 = f"""
<h2>The short version</h2>
<p>A perpetual futures contract never expires, so exchanges use <b>funding</b> to keep its price close to the spot market. At fixed times, traders on one side of the market pay traders on the other side. When the funding rate is positive, longs pay shorts. When it is negative, shorts pay longs. The exchange sets the rate, but the money moves between traders.</p>
<p>The payment is the value of your position multiplied by the funding rate at that moment. It is charged only if you hold a position when funding is settled, and it is completely separate from the trading fee you pay to open and close. That last point matters for rebates: a fee rebate is a share of your trading fees, so it never covers funding.</p>
<p>This guide walks through the calculation in dollars, shows how funding compares with trading fees over different holding periods, and explains what to check on the contract page before you open a position. Where we need a real exchange, we use Bitget, whose own fee FAQ we checked on 3 November 2026.</p>

<h2>Why perpetual futures need funding</h2>
<p>A quarterly futures contract has an end date. As that date gets closer, its price is pulled toward the spot price, because on expiry the two have to meet. A perpetual has no end date, so nothing pulls it back by itself. If more traders want to be long than short, the perpetual can drift above the spot price and stay there.</p>
<p>Funding fixes that with a small, regular payment. If the perpetual trades above spot, the rate turns positive and longs pay shorts. Holding a long becomes slightly more expensive and holding a short slightly more rewarding, which nudges the two prices back together. When the perpetual trades below spot, the rate turns negative and the payment runs the other way.</p>
<p>Because the rate follows the market, it changes from one funding time to the next. A long that receives funding this week can be paying it next week.</p>

<h2>How the funding payment is calculated</h2>
<p>Bitget's fee breakdown gives the formula as <b>position value × funding rate</b>. Bitget's trading fees FAQ says funding is exchanged between long and short holders every 8 hours, which works out to three funding times a day on contracts with that interval. The contract page shows a countdown to the next one, and that countdown is the number to trust for the specific market you trade.</p>
<p>Like the trading fee, funding is worked out on the full position value, not the margin. Post {m(margin3)} of margin at {lev3}x and you hold a {m(pos3)} position, so funding is calculated on {m(pos3)}. Leverage does not change the rate, but it multiplies what the rate costs you relative to the money you actually put in.</p>
<p>Take that {m(pos3)} long and a funding rate of +0.01%. At the funding time you pay {m(pos3)} × 0.01% = <b>{m(pos3 * 0.01 / 100)}</b>, and that amount goes to traders holding shorts. If the rate had been −0.01%, you would have received {m(pos3 * 0.01 / 100)} instead. If you close the position before the funding time, nothing is charged or paid for that interval.</p>
<p class="src">Sources: <a href="{BRK_URL}" target="_blank" rel="noopener">Understanding Bitget's Fees</a> and the <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a>, checked 3 Nov 2026. Bitget may use a different interval on some contracts; the countdown on each contract page shows the live schedule.</p>

<h2>What funding adds up to over time</h2>
<p>A single funding payment looks tiny. The cost comes from repetition. The table below shows a {m(pos3)} position held through a run of funding times with an 8-hour interval, at two hypothetical rates. The rates are round numbers picked to make the arithmetic easy to follow. They are not a forecast, and real rates move every interval and can flip sign.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Held for</th><th>Rate +0.01% each time</th><th>Rate +0.03% each time</th></tr></thead>
  <tbody>{rows3}</tbody>
</table></div>
<p class="src">Arithmetic only: {m(pos3)} × hypothetical rate × number of funding times, assuming the rate stays the same, which it rarely does. Three funding times a day reflects the 8-hour interval in Bitget's FAQ (checked 3 Nov 2026).</p>
<p>For comparison, opening and closing that same {m(pos3)} position with market orders at Bitget's standard {pct(TAKER)} taker rate costs {m(rt3)} in trading fees. A trader who is in and out within a few hours mostly pays trading fees. A trader who holds for a week at a steady +0.01% pays {m(wk_fund)} in funding on top, which is already more than the round-trip fee. The longer you hold, the more funding decides your cost.</p>

<h2>Funding is not a trading fee, and no rebate covers it</h2>
<p>This is the point most often misunderstood. A trading fee is charged by the exchange each time an order fills, and the exchange keeps it. Funding is paid from one group of traders to another. The exchange does not earn it, so there is no referral commission on it, and nothing for a rebate service to share.</p>
<p>What a rebate does cover is the trading fee, whichever side of the market you are on. Through {config['brand']}, {r3}% of the Bitget futures fees you pay comes back in USDT every Monday. On the round trip above, that turns {m(rt3)} into {m(rt3_net)}, and brings the taker rate you effectively pay from {pct(TAKER)} to <b>{pct(net(TAKER, r3))}</b>. Funding stays exactly as the exchange calculates it.</p>
<p>So when you compare exchanges, compare trading fees after the rebate, and treat funding as a market cost that depends on the contract and the moment. Our <a href="../index.html#venues">exchange ranking</a> sorts every venue by the taker fee you pay after the rebate. If you want the detail on order types, read <a href="maker-vs-taker-fees.html">maker vs taker fees</a>, and for the full Bitget fee picture see our <a href="bitget-futures-fees.html">Bitget futures fees guide</a>.</p>

<h2>What to check before you open a position</h2>
<ul>
  <li><b>The current funding rate and its sign.</b> It is shown on the contract page next to the price. Positive means longs pay; negative means shorts pay.</li>
  <li><b>The countdown to the next funding time.</b> Opening a long a few minutes before a large positive funding time means paying it almost at once.</li>
  <li><b>How long you plan to hold.</b> For a trade of a few hours, funding is a small line. For a position held for weeks, it can become the biggest cost on the bill.</li>
  <li><b>Unusually large rates.</b> A rate many times higher than normal usually means the market is crowded on one side. That is a sign of risk, not a reason to trade.</li>
</ul>
<p>Receiving funding is not free money. A trader who opens a short only to collect positive funding still carries the full price risk of that short, and one bad move can cost far more than months of funding.</p>

<h2>How to sign up and claim the {r3}% rebate on Bitget</h2>
<ol class="gd-steps">
  <li><div><b>Open a new Bitget account through our link</b><p>The referral is attached by the sign-up button on this page, so there is no code to type. It works for new accounts only.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication and complete identity checks if Bitget asks for them where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>It is the account number shown on your profile in the Bitget app or website.</p></div></li>
  <li><div><b>Send "Bitget + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over.</p></div></li>
</ol>
<p style="margin-top:20px">Other venues work the same way. Start from the <a href="../index.html#venues">exchange list</a> or go straight to our <a href="../exchanges/bitget.html">Bitget referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you more than you expect, very quickly, and can wipe out your whole margin. Funding can add to those losses on positions you hold for a long time. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Each exchange decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice, and {config['brand']} earns a referral commission, part of which it shares with you as the rebate.</p>
</div>
"""
    faqs3 = [
        ("How are funding fees calculated in crypto futures?",
         "The payment is your position value multiplied by the funding rate at the funding time, as Bitget's fee breakdown puts it. It is calculated on the full position, leverage included, not on your margin. You pay or receive it only if you hold a position when funding is settled."),
        ("Who pays funding, longs or shorts?",
         "It depends on the sign of the rate. When the funding rate is positive, longs pay shorts. When it is negative, shorts pay longs. The rate changes every interval; Bitget's fee FAQ says funding is exchanged every 8 hours (checked 3 November 2026)."),
        ("Does a fee rebate cover funding fees?",
         f"No. Funding moves between traders and the exchange does not earn it, so there is no commission to share. A rebate covers trading fees only. Through {config['brand']} on Bitget, {r3}% of your trading fees comes back, which brings the effective taker rate from {pct(TAKER)} to {pct(net(TAKER, r3))}."),
    ]
    out.append(dict(
        slug="how-funding-fees-work",
        venue=fx,
        title=f"How Funding Fees Work in Crypto Futures (With Dollar Examples) | {config['brand']}",
        h1="How funding fees work, <em>in plain numbers.</em>",
        crumb="How funding fees work",
        desc=("How funding fees work on perpetual futures: who pays whom, the position value × rate formula, "
              "what funding costs over a day, a week or a month, and why no rebate covers it."),
        lede=("Funding is the cost of holding a perpetual, and it has nothing to do with your trading fee. "
              "Here is how it is calculated, what it adds up to, and what to check before you open."),
        published="2026-11-10", modified="2026-11-10", checked="3 Nov 2026",
        keyword="how funding fees work",
        body=body3, faqs=faqs3, signup=signup3,
        side_big=pct(net(TAKER, r3)), side_label=f"Bitget taker you effectively pay after the {r3}% rebate (funding not included)",
    ))

    # ---- How futures fee rebates work (rebate explainer, Bitget used for the worked numbers) ----------
    # Fee numbers: Bitget standard futures 0.02% maker / 0.06% taker from Bitget's Trading Fees FAQ, checked
    # 2026-11-03 (same check as above). Rebate shares, payout day, minimum and claim steps are Perpline's own
    # terms from VENUES/CONFIG. No exchange commission rates are stated because we have not seen them published.
    rx = V["bitget"]
    assert (rx["maker"], rx["taker"]) == (MAKER, TAKER), "Bitget fee in VENUES no longer matches the verified guide numbers"
    r4 = rx["rebate"]
    signup4 = link(rx, "guide-rebates")
    def k(x): return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos4, trips4 = 10000, 40
    rt4_t = pos4 * TAKER / 100 * 2
    rt4_m = pos4 * (MAKER + TAKER) / 100
    mo4_t, mo4_m = rt4_t * trips4, rt4_m * trips4
    back4_t, back4_m = mo4_t * r4 / 100, mo4_m * r4 / 100
    vs = sorted([x for x in V.values()], key=lambda x: (-x["rebate"], x["name"]))
    rows4 = "".join(f'<tr><td><a href="../exchanges/{x["slug"]}.html">{x["name"]}</a></td><td>{x["rebate"]}%</td></tr>' for x in vs)
    lo4, hi4 = min(x["rebate"] for x in vs), max(x["rebate"] for x in vs)
    body4 = f"""
<h2>The short version</h2>
<p>A futures fee rebate is a share of the trading fees you pay, handed back to you after you trade. You open an exchange account through a rebate partner's referral link, you trade as normal at the exchange's normal rate, and the partner returns an agreed percentage of those fees to you on a schedule.</p>
<p>Nothing about the trade itself changes. The exchange charges the same fee on every fill, your orders go to the same order book, and the partner never touches your account. What changes is your cost over a month: if {r4}% of your fees come back, you have effectively paid {100 - r4}% of the listed rate.</p>
<p>This guide explains where the money comes from, works through a month of trading in dollars, and lists what to check before you trust any rebate service, including ours. For the dollar example we use Bitget, whose standard futures fees we checked on its own fee FAQ on 3 November 2026.</p>

<h2>Where the rebate money comes from</h2>
<p>Most large crypto exchanges run referral or affiliate programmes. When someone opens an account through a partner's link, the exchange pays that partner a commission out of the trading fees the new account generates. The exchange is happy to do this because the partner brought it a customer who would otherwise have signed up somewhere else.</p>
<p>A rebate service is simply a partner that passes a large part of that commission back to the trader instead of keeping it. The money is not a bonus, a loan or a promotion with conditions attached to your trading. It is a slice of fees you have already paid, returned to you by the partner, who keeps the rest as its margin.</p>
<p>That is also why the rebate is tied to the account. The referral is recorded when the account is opened through the link, so the partner can only share commission on accounts it referred. At {config['brand']} the rebate applies to new accounts opened through our links.</p>

<h2>What a rebate covers, and what it does not</h2>
<ul>
  <li><b>It covers trading fees.</b> Maker and taker fees on the futures orders you fill, whether you are long or short, winning or losing.</li>
  <li><b>It does not cover funding.</b> Funding on perpetuals moves between traders, not to the exchange, so there is no commission on it to share. Our <a href="how-funding-fees-work.html">funding fees guide</a> explains the difference in detail.</li>
  <li><b>It does not lower the fee at the moment you trade.</b> You still pay the full rate on each fill. The saving arrives afterwards, when the rebate is paid.</li>
  <li><b>It does not change your trading results.</b> A rebate trims costs. It cannot turn a losing strategy into a winning one, and it is no reason to trade more than you would anyway.</li>
</ul>

<h2>A month of trading, before and after the rebate</h2>
<p>Bitget's trading fees FAQ lists standard USDT-margined futures at <b>{pct(MAKER)} maker and {pct(TAKER)} taker</b>, charged on the value of the order rather than your margin. Here is a trader who opens and closes a {k(pos4)} position {trips4} times in a month, compared in two styles: market orders on both sides, and a resting limit order to enter with a market order to exit.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Per month</th><th>Market in, market out</th><th>Limit in, market out</th></tr></thead>
  <tbody>
    <tr><td>Fee per round trip</td><td>{k(rt4_t)}</td><td>{k(rt4_m)}</td></tr>
    <tr><td>Fees paid to Bitget ({trips4} round trips)</td><td>{k(mo4_t)}</td><td>{k(mo4_m)}</td></tr>
    <tr><td>{config['brand']} rebate ({r4}%)</td><td>+{k(back4_t)}</td><td>+{k(back4_m)}</td></tr>
    <tr class="tot"><td>Net trading cost</td><td>{k(mo4_t - back4_t)}</td><td>{k(mo4_m - back4_m)}</td></tr>
  </tbody>
</table></div>
<p class="src">Source: <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a>, standard rates checked 3 Nov 2026. Funding and VIP discounts are left out. The figures are arithmetic on an example, not a forecast of anyone's trading.</p>
<p>Two things stand out. First, the order type matters before any rebate does: entering with a limit order already saves {k(mo4_t - mo4_m)} a month here. Second, the rebate scales with whatever you pay. It is a percentage of the fees actually charged, so if you reach a cheaper VIP tier or use more maker orders, the rebate shrinks in dollars but your total cost still falls. The two kinds of saving stack rather than compete. Our guide to <a href="maker-vs-taker-fees.html">maker vs taker fees</a> covers the order-type side.</p>

<h2>How rebate shares compare across exchanges</h2>
<p>The share that comes back differs by exchange, because each exchange pays its partners differently. Through {config['brand']} it currently ranges from {lo4}% to {hi4}%:</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Exchange</th><th>Rebate on futures fees</th></tr></thead>
  <tbody>{rows4}</tbody>
</table></div>
<p>A bigger percentage is not automatically the better deal. What you actually pay is the exchange's fee multiplied by what is left after the rebate, so a venue with a higher base fee and a higher rebate can end up costing the same as a cheaper venue with a smaller one. Our <a href="../index.html#venues">exchange ranking</a> does that multiplication for every venue, and the <a href="../index.html#fees">fee calculator</a> lets you plug in your own size and number of trades. Liquidity, the markets listed and whether the exchange serves your country matter as much as the fee.</p>

<h2>What to check before you trust a rebate service</h2>
<ul>
  <li><b>It should never ask for your password, 2FA codes or API keys.</b> A rebate only needs your account's UID, which is a public account number. Anyone asking for more access does not need it for a rebate.</li>
  <li><b>The payout terms should be written down.</b> When you get paid, in which currency, and whether there is a minimum. Ours: every Monday, in USDT, with a 10 USDT minimum; smaller amounts roll over to the next week.</li>
  <li><b>The rates should be published per exchange.</b> You should be able to see the percentage before you sign up, not after.</li>
  <li><b>It should be clear what the partner earns.</b> A rebate service is paid by the exchange's referral commission. If that is not explained, ask.</li>
  <li><b>The fee numbers should be sourced.</b> Base fees change. A good guide links to the exchange's own fee page and says when it was checked.</li>
</ul>

<h2>How to sign up and claim a rebate with {config['brand']}</h2>
<ol class="gd-steps">
  <li><div><b>Pick an exchange and open a new account through our link</b><p>The referral is attached by the link, so for Bitget there is no code to type. It only works for a new account.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication and complete identity checks if the exchange asks for them where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>It is the account number on your profile page in the exchange's app or website.</p></div></li>
  <li><div><b>Send "exchange name + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your trading fees arrives in USDT.</p></div></li>
</ol>
<p style="margin-top:20px">Each exchange has its own page with the referral link and its specific steps, for example our <a href="../exchanges/bitget.html">Bitget referral page</a>. For the full Bitget fee picture, read <a href="bitget-futures-fees.html">Bitget futures fees explained</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you more than you expect, very quickly, and can wipe out your whole margin. A rebate lowers your trading costs; it does not reduce that risk. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Each exchange decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice, and {config['brand']} earns a referral commission, part of which it shares with you as the rebate.</p>
</div>
"""
    faqs4 = [
        ("What is a futures trading fee rebate?",
         f"It is a share of the trading fees you pay that is returned to you after you trade. You open an exchange account through a rebate partner's referral link, pay the normal fee on every order, and the partner sends back an agreed percentage. Through {config['brand']} that is {lo4}% to {hi4}% depending on the exchange, paid in USDT every Monday."),
        ("Is a fee rebate safe? Do I have to share my account?",
         "A rebate only needs your account UID, which is a public account number. You keep full control of the account, and a genuine rebate service never asks for your password, 2FA codes or API keys. The usual risks of leveraged trading still apply in full."),
        ("Does a rebate change the fee I pay on each trade?",
         f"No. The exchange charges its normal rate on every fill. The rebate is paid afterwards, so your effective cost falls. On Bitget's standard {pct(TAKER)} taker rate, a {r4}% rebate means you effectively pay {pct(net(TAKER, r4))}. Funding payments are not covered."),
    ]
    out.append(dict(
        slug="how-fee-rebates-work",
        venue=rx,
        title=f"How Crypto Futures Fee Rebates Work (Dollar Example) | {config['brand']}",
        h1="How futures fee rebates work, <em>and who pays for them.</em>",
        crumb="How fee rebates work",
        desc=(f"How crypto futures fee rebates work: where the money comes from, what they cover, a month of trades "
              f"before and after a {r4}% rebate, and what to check before you trust a rebate service."),
        lede=("A rebate is part of your trading fee, paid back to you after you trade. Here is where that money comes from, "
              "what it does and does not cover, and what it adds up to in a normal month."),
        published="2026-11-12", modified="2026-11-12", checked="3 Nov 2026",
        keyword="trading fee rebate",
        body=body4, faqs=faqs4, signup=signup4,
        side_big=pct(net(TAKER, r4)), side_label=f"Bitget taker you effectively pay after the {r4}% rebate (standard {pct(TAKER)})",
    ))

    # ---- Break-even price after fees (Bitget standard rates for the worked numbers) -------------------
    # Fee numbers: Bitget standard futures 0.02% maker / 0.06% taker from Bitget's Trading Fees FAQ, checked
    # 2026-11-03 (same check as above). "fee = order value x fee rate" from Bitget's fee calculation guide and
    # BloFin's help centre (read 2026-11-05). Funding every 8 hours from the same Bitget FAQ. Everything else is
    # arithmetic. The $70,000 entry is an illustrative round number, not a price call.
    bx = V["bitget"]
    assert (bx["maker"], bx["taker"]) == (MAKER, TAKER), "Bitget fee in VENUES no longer matches the verified guide numbers"
    r5 = bx["rebate"]
    signup5 = link(bx, "guide-break-even")
    entry, size5 = 70000, 10000
    def be_long(fi, fo): return entry * (1 + fi / 100) / (1 - fo / 100)
    def be_short(fi, fo): return entry * (1 - fi / 100) / (1 + fo / 100)
    def mv(x): return abs(x - entry) / entry * 100
    def p2(x): return f"${x:,.2f}"
    def pm(x): return f"{x:.3f}".rstrip("0").rstrip(".") + "%"
    eT, eM = net(TAKER, r5), net(MAKER, r5)
    cases = [("Market in, market out", TAKER, TAKER, eT, eT),
             ("Limit in, market out", MAKER, TAKER, eM, eT),
             ("Limit in, limit out", MAKER, MAKER, eM, eM)]
    rows5 = "".join(
        f"<tr><td>{nm}</td><td>{p2(be_long(a, b_))}</td><td>{pm(mv(be_long(a, b_)))}</td><td>{pm(mv(be_long(c, d_)))}</td></tr>"
        for nm, a, b_, c, d_ in cases)
    bl_tt, bs_tt = be_long(TAKER, TAKER), be_short(TAKER, TAKER)
    rt5 = size5 * TAKER / 100 * 2
    levs = [5, 10, 20, 50]
    rows5b = "".join(f"<tr><td>{L}x</td><td>${size5 / L:,.0f}</td><td>{p2(rt5)}</td><td>{rt5 / (size5 / L) * 100:.1f}%</td></tr>" for L in levs)
    fund_ill = 0.01
    body5 = f"""
<h2>The short version</h2>
<p>Your break-even price is the exit price at which a futures trade ends at exactly zero after fees. It is never your entry price. You pay a fee to open and another to close, so the market has to move in your favour by at least the cost of both before the trade starts to make money.</p>
<p>On Bitget's standard futures rates ({pct(MAKER)} maker, {pct(TAKER)} taker, checked on Bitget's own fee FAQ on 3 November 2026), a long opened and closed with market orders needs the price to rise about <b>{pm(mv(bl_tt))}</b> just to cover fees. That sounds tiny. For a scalper aiming at a few tenths of a percent, it can be a third of the target or more. This guide shows the formula, works it through in dollars, and shows how order type, leverage, funding and a fee rebate each move the number.</p>
<p class="src">Fee rates: <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a>, checked 3 Nov 2026. Your logged-in fee page always takes precedence over any guide.</p>

<h2>The formula, without the jargon</h2>
<p>Futures fees are charged on the value of the order, not on your margin. Bitget's <a href="https://www.bitget.com/academy/Fee-Structure-and-Fee-Calculations-on-Bitget" target="_blank" rel="noopener">fee calculation guide</a> puts it as order value times fee rate, and <a href="{BLOFIN_FEE_URL}" target="_blank" rel="noopener">BloFin's help centre</a> writes the same thing as notional value times fee rate. The closing fee is charged on the value at the exit price, which is why the break-even price is slightly more than entry plus two fees.</p>
<p>For a long position, with an opening fee rate <i>f<sub>open</sub></i> and a closing fee rate <i>f<sub>close</sub></i>:</p>
<p><b>Break-even = entry × (1 + f<sub>open</sub>) ÷ (1 − f<sub>close</sub>)</b></p>
<p>For a short, the signs flip: <b>entry × (1 − f<sub>open</sub>) ÷ (1 + f<sub>close</sub>)</b>. A quick mental shortcut is that the price has to move by roughly the two fee rates added together. With market orders on Bitget that is {pct(TAKER)} + {pct(TAKER)}, or about 0.12%.</p>

<h2>A worked example in dollars</h2>
<p>Take an illustrative entry price of {p2(entry)} for BTC and a {d(size5)} position. This is a round number for the arithmetic, not a view on where the price is heading.</p>
<ul>
  <li><b>Long, market in and market out:</b> break-even is {p2(bl_tt)}, a move of {p2(bl_tt - entry)} above entry.</li>
  <li><b>Short, market in and market out:</b> break-even is {p2(bs_tt)}, a move of {p2(entry - bs_tt)} below entry.</li>
</ul>
<p>In fee terms, that position costs about {d(size5 * TAKER / 100)} to open and a little more than that to close, around {p2(rt5)} in total. Every dollar of price movement before break-even is just paying the exchange.</p>

<h2>How order type changes your break-even</h2>
<p>Because the formula uses the fee rate on each leg, the cheapest way to lower your break-even is to pay the maker rate on one or both sides. The table shows a long from {p2(entry)} on Bitget's standard rates, then the same trade with {config['brand']}'s {r5}% rebate counted in.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit (long)</th><th>Break-even price</th><th>Move needed</th><th>Move needed after {r5}% rebate</th></tr></thead>
  <tbody>{rows5}</tbody>
</table></div>
<p class="src">Bitget standard futures rates {pct(MAKER)} / {pct(TAKER)}, checked 3 Nov 2026. Funding and VIP discounts not included. Arithmetic only, not a forecast.</p>
<p>The rebate column is an effective figure. On the day you trade, Bitget charges its normal fee and your exchange screen shows the normal numbers. The rebate comes back afterwards, in USDT every Monday, so over a month your real break-even sits at the lower figure. For a trader who closes a lot of positions at small gains, that difference adds up.</p>
<p>A limit order only gets the maker rate if it rests on the book. A buy limit placed above the best ask fills at once and is charged as a taker. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> covers this in more detail.</p>

<h2>Leverage does not move the price, but it moves the pain</h2>
<p>Leverage does not change the fee rate or the percentage move you need to break even. It changes how large that cost is compared with the margin you put up. Here is the same {d(size5)} market-in, market-out round trip at different leverage settings.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Leverage</th><th>Margin posted</th><th>Round-trip fees</th><th>Fees as % of margin</th></tr></thead>
  <tbody>{rows5b}</tbody>
</table></div>
<p>At 50x, fees alone take a noticeable bite out of your margin on every round trip, before the market has done anything. High leverage also puts your liquidation price much closer to entry, and each exchange sets its own margin rules for that. Fees are one more reason to treat high leverage with care, not a reason to use it.</p>

<h2>Funding moves it too, if you hold</h2>
<p>Perpetual futures carry funding payments between longs and shorts. Bitget's fee FAQ says funding is exchanged every 8 hours, and the payment is position value times the funding rate. If you hold through a funding time while your side is paying, your break-even moves against you by about that rate. As an illustration only, a funding rate of {pm(fund_ill)} on the {d(size5)} position would cost {p2(size5 * fund_ill / 100)} per settlement. When your side is receiving, it moves in your favour.</p>
<p>Funding goes from trader to trader, not to the exchange, so no rebate covers it. Our guide on <a href="how-funding-fees-work.html">how funding fees work</a> explains how to read the rate and countdown before you open.</p>

<h2>Four ways to bring your break-even closer</h2>
<ul>
  <li><b>Enter with a limit or post-only order</b> when the trade is not urgent. On Bitget's standard rates that cuts the opening leg from {pct(TAKER)} to {pct(MAKER)}.</li>
  <li><b>Set take-profits as limit orders.</b> A resting take-profit is usually filled as a maker. Keep stop-losses as they are: protection matters more than the fee.</li>
  <li><b>Trade fewer, more deliberate positions.</b> Each round trip resets the break-even hurdle. Many small scalps pay it many times.</li>
  <li><b>Get part of every fee back.</b> A rebate lowers the effective rate on every leg you cannot avoid paying as a taker. Through {config['brand']}, {r5}% of Bitget futures fees comes back, which brings the taker rate you effectively pay to {pct(eT)}. Compare all venues in our <a href="../index.html#venues">exchange ranking</a> or put your own numbers into the <a href="../index.html#fees">fee calculator</a>.</li>
</ul>

<h2>How to sign up and claim the {r5}% rebate on Bitget</h2>
<ol class="gd-steps">
  <li><div><b>Open a new Bitget account through our link</b><p>Use the sign-up button on this page. The referral is attached by the link, so there is no code to type. It works for new accounts only.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication and complete identity checks if Bitget asks for them where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>It is the account number on your profile in the Bitget app or website.</p></div></li>
  <li><div><b>Send "Bitget + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your trading fees arrives in USDT.</p></div></li>
</ol>
<p style="margin-top:20px">The full Bitget picture is in <a href="bitget-futures-fees.html">Bitget futures fees explained</a>, and the account steps are on our <a href="../exchanges/bitget.html">Bitget referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you more than you expect, very quickly, and can wipe out your whole margin. Knowing your break-even price does not make a trade safe, and a rebate lowers costs without lowering that risk. Use low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Each exchange decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice, and {config['brand']} earns a referral commission, part of which it shares with you as the rebate.</p>
</div>
"""
    faqs5 = [
        ("How do I calculate the break-even price on a futures trade?",
         "For a long, break-even = entry × (1 + opening fee rate) ÷ (1 − closing fee rate). For a short, it is entry × (1 − opening fee rate) ÷ (1 + closing fee rate). As a shortcut, the price has to move by roughly the two fee rates added together before the trade covers its fees."),
        ("Does leverage change my break-even price?",
         "No. Fees are charged on the position's value, so the percentage move you need is the same at 2x or 50x. What leverage changes is how large those fees are compared with your margin, and how close your liquidation price is to entry."),
        ("Does a fee rebate lower my break-even price?",
         f"Not on the exchange screen, because the exchange still charges its normal fee when you trade. It lowers your effective break-even over time, because part of each fee comes back later. With a {r5}% rebate on Bitget's standard {pct(TAKER)} taker rate, you effectively pay {pct(eT)} per leg. Funding payments are not covered."),
    ]
    out.append(dict(
        slug="futures-break-even-price",
        venue=bx,
        title=f"Futures Break-Even Price After Fees: Formula & Examples | {config['brand']}",
        h1="Your futures break-even price, <em>after fees.</em>",
        crumb="Futures break-even price",
        desc=(f"How to calculate the break-even price on crypto futures after maker and taker fees, with dollar examples, "
              f"leverage, funding, and how a {r5}% rebate lowers the move you need."),
        lede=("Fees mean a trade has to move before it makes a cent. Here is the formula, a worked example in dollars, "
              "and what order type, leverage, funding and a rebate do to the number."),
        published="2026-11-14", modified="2026-11-14", checked="3 Nov 2026",
        keyword="futures break even price",
        body=body5, faqs=faqs5, signup=signup5,
        side_big=pm(mv(be_long(eT, eT))), side_label=f"Bitget market-in, market-out break-even move after the {r5}% rebate (standard {pm(mv(bl_tt))})",
    ))

    # ---- Crypto scalping fees (fee drag on many small trades, Bitget standard rates for the worked numbers) ----
    # Fee numbers: Bitget standard futures 0.02% maker / 0.06% taker from Bitget's Trading Fees FAQ, checked
    # 2026-11-03 (same check as above). "fee = order value x fee rate" from Bitget's fee calculation guide and
    # BloFin's help centre (read 2026-11-05). Funding every 8 hours from the same Bitget FAQ. Target moves,
    # position size and trade counts are illustrative round numbers, not a strategy or a forecast.
    sx = V["bitget"]
    assert (sx["maker"], sx["taker"]) == (MAKER, TAKER), "Bitget fee in VENUES no longer matches the verified guide numbers"
    r6 = sx["rebate"]
    signup6 = link(sx, "guide-scalping")
    def s6(x): return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def pp(x): return f"{x:.3f}".rstrip("0").rstrip(".") + "%"
    habits6 = [("Market in, market out", TAKER + TAKER), ("Limit in, market out", MAKER + TAKER), ("Limit in, limit out", MAKER + MAKER)]
    targets6 = [0.2, 0.3, 0.5, 1.0]
    rows6a = "".join(
        f"<tr><td>{pp(t)}</td>" + "".join(f"<td>{rt / t * 100:.0f}%</td>" for _, rt in habits6) + "</tr>"
        for t in targets6)
    size6, per_day6, days6 = 5000, 15, 20
    trips6 = per_day6 * days6
    vol6 = size6 * 2 * trips6
    rows6b = "".join(
        f"<tr><td>{name}</td><td>{s6(size6 * rt / 100)}</td><td>{s6(size6 * rt / 100 * trips6)}</td>"
        f"<td>+{s6(size6 * rt / 100 * trips6 * r6 / 100)}</td><td>{s6(size6 * rt / 100 * trips6 * (1 - r6 / 100))}</td></tr>"
        for name, rt in habits6)
    rt_tt6 = TAKER * 2
    rt_tt6_net = net(TAKER, r6) * 2
    t_ex6 = 0.3
    month_tt6 = size6 * rt_tt6 / 100 * trips6
    body6 = f"""
<h2>The short version</h2>
<p>Scalping means taking many small trades and aiming for small price moves on each one. That style has one cost that grows faster than any other: trading fees. The fee rate per trade is the same whether you hold for thirty seconds or three days, so the more often you open and close, the more of your gross result goes to the exchange.</p>
<p>This guide puts numbers on that. It shows how much of a small target move the fees take, what a month of scalping costs in dollars, how the order type you use changes the bill, and where a fee rebate fits. We use Bitget's standard USDT-margined futures rates ({pct(MAKER)} maker, {pct(TAKER)} taker), which we checked on Bitget's own fee FAQ on 3 November 2026. The arithmetic works the same way on any exchange in our <a href="../index.html#venues">fee ranking</a>.</p>
<p class="src">Source: <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a>, checked 3 Nov 2026. Your logged-in fee rate always takes precedence over any guide.</p>

<h2>Why fees hit scalpers harder</h2>
<p>Futures fees are charged on the full value of each order. Bitget's <a href="https://www.bitget.com/academy/Fee-Structure-and-Fee-Calculations-on-Bitget" target="_blank" rel="noopener">fee calculation guide</a> puts it as order value times fee rate, and BloFin's help centre uses the same formula. You pay once to open and once to close, so the cost of a round trip is the two rates added together.</p>
<p>On Bitget's standard rates, a round trip with market orders on both sides costs {pp(rt_tt6)} of the position value. That sounds tiny. But a scalper is not aiming for 10% moves. If your target on a trade is a {pp(t_ex6)} move in your favour, fees of {pp(rt_tt6)} take roughly <b>{rt_tt6 / t_ex6 * 100:.0f}% of that target</b> before anything else happens. A swing trader aiming for 5% barely notices the same fee. A scalper feels it on every trade.</p>
<p>The table shows how much of a winning trade's target move goes to fees, for three order habits. The smaller the target, the bigger the share.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Target move</th><th>Market in, market out ({pp(habits6[0][1])})</th><th>Limit in, market out ({pp(habits6[1][1])})</th><th>Limit in, limit out ({pp(habits6[2][1])})</th></tr></thead>
  <tbody>{rows6a}</tbody>
</table></div>
<p class="src">Share of the target move taken by round-trip fees at Bitget's standard {pct(MAKER)} / {pct(TAKER)} rates (checked 3 Nov 2026). Approximate, because the closing fee is charged on the closing value. Target moves are illustrative, not a strategy.</p>
<p>Losing trades are worse still. A stopped-out scalp loses the price move and pays both fees on top. Fees never cancel out between winners and losers; every trade adds to them.</p>

<h2>A month of scalping, in dollars</h2>
<p>Take a trader who opens a {s6(size6)} position (margin times leverage) {per_day6} times a day and trades {days6} days a month. That is {trips6} round trips and about {s6(vol6)} of traded volume, counting both the open and the close. Here is what the fees come to with each habit, and what comes back through {config['brand']}'s {r6}% rebate on Bitget.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Habit</th><th>Per round trip</th><th>Fees for {trips6}</th><th>Rebate {r6}%</th><th>Net cost</th></tr></thead>
  <tbody>{rows6b}</tbody>
</table></div>
<p class="src">Bitget standard futures rates {pct(MAKER)} / {pct(TAKER)}, from the <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a>, checked 3 Nov 2026. Funding and VIP discounts are not included. Arithmetic only, not a forecast of anyone's trading.</p>
<p>Leverage does not change these numbers. Fees follow the position value, so a {s6(size6)} position costs the same whether you back it with $500 at 10x or $2,500 at 2x. What leverage changes is how big the fees look next to your margin. Our <a href="futures-break-even-price.html">break-even guide</a> works through that, and the <a href="../tools/futures-fee-calculator.html">fee calculator</a> lets you enter your own size and trade count.</p>

<h2>The order type matters more than the exchange</h2>
<p>At these rates, a taker fill costs three times a maker fill. For someone who trades {per_day6} times a day, moving entries from market orders to resting limit orders cuts the monthly bill by a third in the example above, before any rebate. A few habits help:</p>
<ul>
  <li><b>Use post-only orders for entries.</b> A post-only order is cancelled rather than filled as a taker, so you only ever pay the maker rate on it. A plain limit order priced through the market still fills as a taker.</li>
  <li><b>Place take-profits in advance.</b> A take-profit resting on the book is usually filled as a maker.</li>
  <li><b>Accept the taker rate on stops.</b> Stop-losses that trigger market orders are taker trades, and skipping a stop to save a fee is a bad trade. Plan for that cost rather than avoiding it.</li>
  <li><b>Count your trades.</b> Many scalpers find that a handful of impulsive re-entries each day make up a large part of their fee bill. Fewer, better trades cost less.</li>
</ul>
<p>Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains how an order ends up on each side in more detail.</p>

<h2>Funding usually matters less, but check it</h2>
<p>Perpetual futures also carry funding payments. Bitget's FAQ says funding is exchanged between long and short holders every 8 hours, and it is charged only on positions that are open when funding is settled. A scalper who is flat at those times often pays little or none. If a trade runs over a funding time, though, the payment is worked out on the full position value, like the fee. Check the countdown on the contract page before you hold through it. The <a href="how-funding-fees-work.html">funding guide</a> has the details.</p>

<h2>Where a fee rebate fits</h2>
<p>A rebate does not change what the exchange charges when you trade. It returns part of the fee afterwards. Because it is a percentage of whatever you paid, it is worth most to the people who pay the most fees, and that is usually scalpers.</p>
<p>Through {config['brand']}, {r6}% of the Bitget futures fees you pay comes back in USDT every Monday. That brings the taker rate you effectively pay from {pct(TAKER)} to <b>{pct(net(TAKER, r6))}</b>, and a market-in, market-out round trip from {pp(rt_tt6)} to {pp(rt_tt6_net)}. On the {pp(t_ex6)} target above, the fee share drops from about {rt_tt6 / t_ex6 * 100:.0f}% to about {rt_tt6_net / t_ex6 * 100:.0f}%. In the monthly example, the market-order habit returns {s6(month_tt6 * r6 / 100)} of the {s6(month_tt6)} paid.</p>
<p>If you are choosing a venue for frequent trading, compare the taker rate left after the rebate, not the headline rate alone. Our <a href="../index.html#venues">exchange ranking</a> sorts all eleven venues that way. Fees are not the only thing that matters for scalping, so also look at how liquid the markets you trade are, and read each exchange's own fee schedule for VIP tiers.</p>

<h2>How to sign up and claim the {r6}% rebate on Bitget</h2>
<ol class="gd-steps">
  <li><div><b>Open a new Bitget account through our link</b><p>The referral is attached by the sign-up button on this page, so there is no code to type. It works for new accounts only.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication and complete identity checks if Bitget asks for them where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>It is the account number shown on your profile in the Bitget app or website.</p></div></li>
  <li><div><b>Send "Bitget + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over.</p></div></li>
</ol>
<p style="margin-top:20px">The full fee picture for this exchange is in <a href="bitget-futures-fees.html">Bitget futures fees explained</a>, and the account steps are on our <a href="../exchanges/bitget.html">Bitget referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Scalping leveraged futures is fast and unforgiving. Losses can add up quickly and can wipe out your whole margin, and lower fees do not make a losing approach profitable. Use low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Each exchange decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice, and {config['brand']} earns a referral commission, part of which it shares with you as the rebate.</p>
</div>
"""
    faqs6 = [
        ("How much do fees cost when scalping crypto futures?",
         f"Each round trip costs the opening plus the closing fee rate on the position value. On Bitget's standard rates ({pct(MAKER)} maker, {pct(TAKER)} taker, checked 3 November 2026), that is {pp(rt_tt6)} with market orders both ways and {pp(MAKER * 2)} with limit orders both ways. On a {pp(t_ex6)} target move, market-order fees take roughly {rt_tt6 / t_ex6 * 100:.0f}% of the gain."),
        ("How can scalpers lower their trading fees?",
         f"Enter with post-only limit orders so you pay the maker rate, rest take-profits on the book, cut unnecessary trades, and open your account through a fee-rebate partner. Through {config['brand']}, {r6}% of Bitget futures fees comes back in USDT every Monday, which brings the effective taker rate to {pct(net(TAKER, r6))}."),
        ("Does leverage increase my scalping fees?",
         "Not the rate. Fees are charged on the position value, so the same position size costs the same at any leverage. Higher leverage lets you open a bigger position with the same margin, and the fee on that bigger position is larger compared with your margin."),
    ]
    out.append(dict(
        slug="crypto-scalping-fees",
        venue=sx,
        title=f"Crypto Scalping Fees: What Futures Fees Cost Per Trade | {config['brand']}",
        h1="Scalping crypto futures: <em>what the fees take.</em>",
        crumb="Crypto scalping fees",
        desc=(f"How trading fees eat into crypto futures scalping: share of each target move, a month of trades in dollars, "
              f"maker vs taker habits, and how a {r6}% rebate cuts the bill."),
        lede=("When each trade aims for a small move, fees decide a lot. Here is how much they take per trade and per month, "
              "and what order type, funding and a rebate change."),
        published="2026-11-17", modified="2026-11-17", checked="3 Nov 2026",
        keyword="crypto scalping fees",
        body=body6, faqs=faqs6, signup=signup6,
        side_big=pct(net(TAKER, r6)), side_label=f"Bitget taker you effectively pay after the {r6}% rebate (standard {pct(TAKER)})",
    ))

    # ---- Bitget UID: find it and use it to claim a rebate (2026-11-19, 서이오) -------------------------
    # UID steps verified 2026-11-19 on Bitget's own support article "How to Check Your Bitget Account UID"
    # (dated 2026-01-30). Fee numbers: Bitget standard futures 0.02% / 0.06%, verified 2026-11-03 (see above).
    ux = V["bitget"]
    assert (ux["maker"], ux["taker"]) == (MAKER, TAKER), "Bitget fee in VENUES no longer matches the verified guide numbers"
    r7 = ux["rebate"]
    UID_URL = "https://www.bitget.com/support/articles/12560603808647"
    signup7 = link(ux, "guide-bitget-uid")
    def s7(x): return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    size7, trips7 = 5000, 30
    rt7_t, rt7_m = size7 * TAKER / 100 * 2, size7 * (MAKER + TAKER) / 100
    rows7 = "".join(
        f"<tr><td>{name}</td><td>{s7(rt)}</td><td>{s7(rt * trips7)}</td><td>+{s7(rt * trips7 * r7 / 100)}</td><td>{s7(rt * trips7 * (1 - r7 / 100))}</td></tr>"
        for name, rt in [("Market in, market out", rt7_t), ("Limit in, market out", rt7_m)])
    body7 = f"""
<h2>The short version</h2>
<p>Your Bitget UID is the user identification number Bitget creates for your account when you sign up. On the website it appears when you hover over the profile icon in the top-right corner. In the app, tap the profile icon at the top left of the Home page, then <b>Profile</b>. In both places you can tap or click the number to copy it.</p>
<p>That is the whole answer if you are in a hurry. The rest of this guide covers why a fee-rebate service asks for your UID, what you should and should not send with it, and what the rebate is worth in dollars on Bitget's standard futures fees, so you can decide whether claiming one is worth five minutes.</p>
<p class="src">Source: <a href="{UID_URL}" target="_blank" rel="noopener">How to Check Your Bitget Account UID</a> (Bitget Support Center, dated 30 Jan 2026), checked 19 Nov 2026. Bitget redesigns its menus from time to time; if a button has moved, the support article is the place to check.</p>

<h2>What a UID is, and what it is not</h2>
<p>Bitget describes the UID as a user identification number that is generated automatically at sign-up. Each account has exactly one, and its support team uses it to identify the account for customer support and other account-related services.</p>
<p>It is not your email address or your phone number, and you cannot pick it. Bitget's support article is clear that the UID cannot be changed. If you open a second account, that account gets a different UID. This matters for rebates: a rebate is tied to the specific account that was opened through a referral link, so the UID you send has to be that account's UID.</p>

<h2>How to find your Bitget UID on the website</h2>
<ol class="gd-steps">
  <li><div><b>Log in to Bitget in your browser</b><p>Use the account you want the rebate on.</p></div></li>
  <li><div><b>Hover over the profile icon</b><p>It sits in the top-right corner. Bitget calls it "My Profile". Your UID appears in the menu that opens.</p></div></li>
  <li><div><b>Click to copy it</b><p>Clicking the number copies it. You can also open your Dashboard (the profile page of your account) and copy the UID from there.</p></div></li>
</ol>

<h2>How to find your Bitget UID in the app</h2>
<ol class="gd-steps">
  <li><div><b>Open the Bitget app and log in</b><p>Make sure you are on the right account if you have more than one.</p></div></li>
  <li><div><b>Tap the profile icon</b><p>On the Home page, it is in the top-left corner.</p></div></li>
  <li><div><b>Tap "Profile"</b><p>Your UID is shown on the screen. Tap it to copy.</p></div></li>
</ol>
<p style="margin-top:20px">Paste it somewhere and check it before you send it. A single wrong digit points to someone else's account, and a rebate cannot be matched to your trades until the number is right.</p>

<h2>Why a rebate service asks for your UID</h2>
<p>When you open a Bitget account through a referral link, Bitget records that account under the referrer and pays the referrer a commission on the trading fees the account generates. A fee-rebate service passes part of that commission back to you. The UID is how the two sides are matched: it lets us find your account in the referral records and work out how much of your fees to return. Our guide to <a href="how-fee-rebates-work.html">how fee rebates work</a> goes through where the money comes from in more detail.</p>
<p>That also explains the one rule that catches people out. The referral is attached when the account is created. An account you opened earlier without our link is not in our referral records, so sending its UID will not start a rebate. The rebate on this page is for a <b>new</b> Bitget account opened through the sign-up button here.</p>

<h2>What to send, and what never to send</h2>
<p>A UID identifies an account. On its own it does not let anyone log in, trade or withdraw. Those actions need your password, your two-factor codes or an API key. Sending a UID to claim a rebate is normal, but keep the rest to yourself:</p>
<ul>
  <li><b>Send:</b> the exchange name and your UID, for example "Bitget 1234567890" (with your own number).</li>
  <li><b>Never send:</b> your password, 2FA or email verification codes, API keys, seed phrases, or screenshots that show any of these.</li>
  <li><b>Be wary of:</b> anyone who contacts you first and asks for your UID plus anything else. We only reply to messages you start, and we never ask for login details.</li>
</ul>

<h2>What the rebate is worth on Bitget</h2>
<p>On a standard Bitget account, USDT-margined perpetual futures cost {pct(MAKER)} for maker orders and {pct(TAKER)} for taker orders. Those are the rates in Bitget's own <a href="{FAQ_URL}" target="_blank" rel="noopener">trading fees FAQ</a>, which we checked on 3 November 2026. The fee is charged on the full position value, once to open and once to close.</p>
<p>Here is a trader who opens a {s7(size7)} position (margin times leverage) {trips7} times in a month, with two common order habits, and what comes back through {config['brand']}'s {r7}% rebate on Bitget.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Habit</th><th>Per round trip</th><th>Fees for {trips7}</th><th>Rebate {r7}%</th><th>Net cost</th></tr></thead>
  <tbody>{rows7}</tbody>
</table></div>
<p class="src">Bitget standard futures rates {pct(MAKER)} / {pct(TAKER)}, from the <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a>, checked 3 Nov 2026. Funding and VIP discounts are not included. The table is arithmetic, not a forecast of anyone's trading. Your logged-in fee rate always takes precedence.</p>
<p>Put simply, the {r7}% rebate brings the taker rate you effectively pay from {pct(TAKER)} to <b>{pct(net(TAKER, r7))}</b>, and the maker rate from {pct(MAKER)} to {pct(net(MAKER, r7))}. You still pay Bitget's normal fee when you trade; the rebate comes back afterwards. Funding payments go between traders rather than to the exchange, so they are not rebated. For the full fee picture, read <a href="bitget-futures-fees.html">Bitget futures fees explained</a>, or enter your own numbers in the <a href="../tools/futures-fee-calculator.html">fee calculator</a>.</p>

<h2>How to sign up and claim the {r7}% rebate on Bitget</h2>
<ol class="gd-steps">
  <li><div><b>Open a new Bitget account through our link</b><p>Use the sign-up button on this page. The referral is attached by the link, so there is no code to type. It only works for a new account.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication and complete identity checks if Bitget asks for them where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>Website: hover over the profile icon at the top right. App: profile icon at the top left, then Profile.</p></div></li>
  <li><div><b>Send "Bitget + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p style="margin-top:20px">Trading somewhere else? Every exchange we list has its own page with the same steps. Start from the <a href="../index.html#venues">exchange ranking</a>, which sorts all eleven venues by the taker fee left after the rebate, or go straight to our <a href="../exchanges/bitget.html">Bitget referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you more than you expect, quickly, and can wipe out your whole margin. A fee rebate lowers your costs; it does not make a losing strategy profitable. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Bitget decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice, and {config['brand']} earns a referral commission, part of which it shares with you as the rebate.</p>
</div>
"""
    faqs7 = [
        ("Where do I find my Bitget UID?",
         "On the Bitget website, log in and hover over the profile icon in the top-right corner; the UID appears and you can click to copy it, or copy it from your Dashboard. In the app, tap the profile icon at the top left of the Home page, then Profile. These steps are from Bitget's support article, checked 19 November 2026."),
        ("Is it safe to share my Bitget UID?",
         "A UID identifies your account, and on its own it does not let anyone log in, trade or withdraw. Sharing it to claim a rebate or get support is normal. Never share your password, 2FA or email codes, API keys or seed phrase with anyone, including a rebate service."),
        ("Can I get a rebate on a Bitget account I already have?",
         f"Not through {config['brand']}. The referral is attached when an account is created, so the rebate works only for a new Bitget account opened through our link. On that account, {r7}% of the futures fees you pay comes back in USDT every Monday."),
    ]
    out.append(dict(
        slug="bitget-uid",
        venue=ux,
        title=f"How to Find Your Bitget UID (App & Web) and Claim a {r7}% Rebate | {config['brand']}",
        h1="Your Bitget UID: <em>where to find it, and what it gets you.</em>",
        crumb="Find your Bitget UID",
        desc=(f"Find your Bitget UID in the app or on the website in three taps, what is safe to share, "
              f"and how sending it gets {r7}% of your futures fees back each week."),
        lede=("Website: hover over the profile icon, top right. App: profile icon, top left, then Profile. "
              f"Here is what a UID is for, what never to send with it, and what claiming a {r7}% rebate is worth."),
        published="2026-11-19", modified="2026-11-19", checked="3 Nov 2026",
        keyword="bitget uid",
        body=body7, faqs=faqs7, signup=signup7,
        side_big=pct(net(TAKER, r7)), side_label=f"Bitget taker you effectively pay after the {r7}% rebate (standard {pct(TAKER)})",
    ))

    # ---- OKX futures fees (2026-11-20, 서이오) ---------------------------------------------------------
    # Verified 2026-11-20 on OKX's own help centre:
    #  - "How are futures trading fees calculated on OKX?" (updated 2026-08-26): "If the fee level is lv1, then the taker
    #    fee rate is 0.05%, and the maker fee rate is 0.02%", formula contract value x contracts x price x rate.
    #  - "Trading Fee Rules FAQ" (OKX Singapore, updated 2026-09-09): Regular/VIP levels by asset amount or 30-day volume,
    #    formula and worked example (100 BTCUSDT contracts x 0.01 BTC x 20,000 = taker 10 USDT / maker 4 USDT),
    #    liquidation charged at the current taker rate, expiry settlement 0.01%.
    #  - "Perpetual funding fee mechanism" (updated 2026-10-28): every 8 hours (00:00, 08:00, 16:00 UTC) by default,
    #    can switch to 1/2/4 hours; OKX charges no service fee on funding.
    #  - "How do I find my user ID (UID)?" (updated 2026-08-25): web and app steps.
    o = V["okx"]
    O_MAKER, O_TAKER = 0.02, 0.05
    assert (o["maker"], o["taker"]) == (O_MAKER, O_TAKER), "OKX fee in VENUES no longer matches the verified guide numbers"
    r8 = o["rebate"]
    OKX_CALC = "https://www.okx.com/en-us/help/how-to-calculate-the-contract-transaction-fee"
    OKX_RULES = "https://www.okx.com/en-sg/help/trading-fee-rules-faq"
    OKX_FUND = "https://www.okx.com/en-us/help/iv-introduction-to-perpetual-swap-funding-fee"
    OKX_UID = "https://www.okx.com/en-ae/help/how-do-i-find-my-user-id-uid"
    signup8 = link(o, "guide-okx-fees")
    def s8(x): return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos8, n8 = 10000, 20
    rt8_t = pos8 * O_TAKER / 100 * 2
    rt8_m = pos8 * (O_MAKER + O_TAKER) / 100
    rt8_mm = pos8 * O_MAKER / 100 * 2
    rows8 = "".join(
        f"<tr><td>{name}</td><td>${rt:,.2f}</td><td>${rt * n8:,.2f}</td><td>+${rt * n8 * r8 / 100:,.2f}</td><td>${rt * n8 * (1 - r8 / 100):,.2f}</td></tr>"
        for name, rt in [("Market in, market out", rt8_t), ("Limit in, market out", rt8_m), ("Limit in, limit out", rt8_mm)])
    ex_notional = 100 * 0.01 * 20000
    body8 = f"""
<h2>The short version</h2>
<p>At OKX's entry fee level (Lv1, the "Regular" tier most accounts start on), perpetual and expiry futures cost <b>{pct(O_MAKER)} for maker orders and {pct(O_TAKER)} for taker orders</b>. That is the rate OKX's own help centre uses when it explains how futures fees are calculated, which we checked on 20 November 2026. Higher VIP levels pay less.</p>
<p>The fee is charged on the full value of the position, not on your margin, and you pay it twice: once to open and once to close. On a {s8(pos8)} position that is {s8(pos8 * O_TAKER / 100)} per side as a taker. This guide turns those percentages into a monthly dollar figure, separates trading fees from funding, and shows what a {r8}% rebate through {config['brand']} does to the rate you end up paying.</p>
<p class="src">Sources: <a href="{OKX_CALC}" target="_blank" rel="noopener">How are futures trading fees calculated on OKX?</a> (OKX help centre, updated 26 Aug 2026) and <a href="{OKX_RULES}" target="_blank" rel="noopener">Trading Fee Rules FAQ</a> (updated 9 Sep 2026), both checked 20 Nov 2026. OKX runs regional entities with their own terms, so the rate on your logged-in fee page is the one that applies to you.</p>

<h2>How OKX sets your fee level</h2>
<p>OKX splits accounts into two groups: Regular and VIP. According to its trading fee rules, VIP levels are based on your asset balance or your trading volume over the past 30 days, and you get whichever of the two gives the better rate. The volume that counts covers spot, perpetual and expiry futures, options and spreads together.</p>
<p>For most people this is academic. VIP thresholds are set for large accounts, and if you trade a few thousand dollars at a time you are on the Regular tier and will stay there. That makes the entry rate the number to plan around, and it is why order type and rebates matter more to an ordinary trader than chasing a VIP level.</p>

<h2>Maker or taker on OKX</h2>
<p>A <b>taker</b> order fills straight away against orders already on the book: every market order, and any limit order priced to fill at once. A <b>maker</b> order rests on the book first and fills later when someone trades against it. On OKX the taker rate is two and a half times the maker rate ({pct(O_TAKER)} against {pct(O_MAKER)}).</p>
<p>Two details catch people out. Stop-losses that trigger as market orders are taker fills. And if a position is forcibly liquidated, OKX's fee rules say the liquidation is charged at the taker rate of your current tier, on top of the loss itself. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> goes through the difference in more depth.</p>

<h2>How the fee is calculated</h2>
<p>OKX's formula for USDT-margined perpetuals is: fee rate × number of contracts × contract size × fill price. Each contract stands for a fixed amount of the coin, so the part after the fee rate is simply the dollar value of what you traded.</p>
<p>OKX's own worked example uses 100 BTCUSDT perpetual contracts, each worth 0.01 BTC, with bitcoin at 20,000 USDT. That is a position worth {s8(ex_notional)}. As a taker the fee is {s8(ex_notional)} × {pct(O_TAKER)} = <b>{s8(ex_notional * O_TAKER / 100)}</b>; as a maker it is {s8(ex_notional)} × {pct(O_MAKER)} = <b>{s8(ex_notional * O_MAKER / 100)}</b>. The fee is taken in USDT when the order fills.</p>
<p>Leverage does not change the rate. It changes how large a position you can open with the same margin, and the fee follows the position. A {s8(1000)} margin at 10× opens a {s8(pos8)} position and pays fees on {s8(pos8)}, not on {s8(1000)}. If you want to see where that leaves your break-even, read <a href="futures-break-even-price.html">futures break-even price after fees</a>.</p>

<h2>What a month on OKX costs, before and after the rebate</h2>
<p>Here is a trader who opens and closes a {s8(pos8)} position {n8} times in a month, with three different order habits, and what comes back through {config['brand']}'s {r8}% rebate on OKX.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Habit</th><th>Per round trip</th><th>Fees for {n8}</th><th>Rebate {r8}%</th><th>Net cost</th></tr></thead>
  <tbody>{rows8}</tbody>
</table></div>
<p class="src">OKX Lv1 futures rates {pct(O_MAKER)} maker / {pct(O_TAKER)} taker from the <a href="{OKX_CALC}" target="_blank" rel="noopener">OKX help centre</a>, checked 20 Nov 2026. Funding and VIP discounts are not included. The table is arithmetic, not a forecast of anyone's trading.</p>
<p>The rebate brings the taker rate you effectively pay from {pct(O_TAKER)} to <b>{pct(net(O_TAKER, r8))}</b>, and the maker rate from {pct(O_MAKER)} to {pct(net(O_MAKER, r8))}. You still pay OKX's normal fee when you trade. The rebate is paid back to you afterwards by {config['brand']}, in USDT, every Monday. To try your own size and trade count, use the <a href="../tools/futures-fee-calculator.html">fee calculator</a>.</p>

<h2>Funding is not a trading fee</h2>
<p>Perpetual futures also carry funding, and it shows up on the same statement, so it is easy to lump in with fees. It is a different thing. OKX's funding page says funding is exchanged every 8 hours by default, at 00:00, 08:00 and 16:00 UTC, and that some contracts switch to every 1, 2 or 4 hours when the rate hits its cap or floor. When the rate is positive, longs pay shorts; when it is negative, shorts pay longs. The amount is position value × funding rate.</p>
<p>OKX says it charges no service fee on funding, because the money goes from trader to trader. That is also why no rebate applies to it. If you hold positions across several funding times, check the current rate and countdown on the contract page before you open. Our <a href="how-funding-fees-work.html">funding fees guide</a> explains how the rate moves.</p>
<p class="src">Source: <a href="{OKX_FUND}" target="_blank" rel="noopener">Perpetual funding fee mechanism</a> (OKX help centre, updated 28 Oct 2026), checked 20 Nov 2026. Expiry futures also carry a separate 0.01% settlement fee at expiry, per OKX's <a href="{OKX_RULES}" target="_blank" rel="noopener">fee rules</a>.</p>

<h2>Three ways to pay less on OKX</h2>
<ul>
  <li><b>Enter with limit orders.</b> A resting limit entry moves that leg from {pct(O_TAKER)} to {pct(O_MAKER)}. Over twenty round trips on {s8(pos8)}, that alone is the gap between the first two rows of the table above.</li>
  <li><b>Trade less often, in the same size.</b> Fees scale with the number of round trips. Ten well-chosen trades cost half as much as twenty rushed ones.</li>
  <li><b>Get part of every fee back.</b> Open your OKX account through a fee-rebate partner and a share of the commission comes back to you. Through {config['brand']} it is {r8}% on OKX, paid weekly in USDT. Our guide to <a href="how-fee-rebates-work.html">how fee rebates work</a> explains where the money comes from.</li>
</ul>

<h2>How to sign up and claim the {r8}% rebate on OKX</h2>
<ol class="gd-steps">
  <li><div><b>Open a new OKX account through our link</b><p>Use the sign-up button on this page. The referral is attached by the link, so there is no code to type. It only works for a new account.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication and complete identity verification if OKX asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>Website: hover over the profile option to see your user ID, or open Profile &gt; Personal info and use the copy button. App: open the menu to reach the User Center; your UID is in the Profile section with a Copy option.</p></div></li>
  <li><div><b>Send "OKX + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">UID steps from <a href="{OKX_UID}" target="_blank" rel="noopener">How do I find my user ID (UID)?</a> (OKX help centre, updated 25 Aug 2026), checked 20 Nov 2026. Step-by-step with what is safe to send: <a href="okx-uid.html">how to find your OKX UID</a>.</p>
<p style="margin-top:20px">Comparing venues first? The <a href="../index.html#venues">exchange ranking</a> sorts every exchange we list by the taker fee left after the rebate. For the account itself, see our <a href="../exchanges/okx.html">OKX referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you more than you expect, quickly, and can wipe out your whole margin. A fee rebate lowers your costs; it does not make a losing strategy profitable. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">OKX decides which countries it serves and runs separate regional entities, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice, and {config['brand']} earns a referral commission, part of which it shares with you as the rebate.</p>
</div>
"""
    faqs8 = [
        ("What are OKX's futures trading fees?",
         f"At OKX's entry fee level (Lv1), futures cost {pct(O_MAKER)} for maker orders and {pct(O_TAKER)} for taker orders, charged on the full position value when you open and again when you close. That is the rate in OKX's help centre, checked 20 November 2026. VIP levels pay less, and the rate on your logged-in fee page always applies."),
        ("How do I get a discount on OKX futures fees?",
         f"Use limit orders to pay the maker rate, reach a VIP level through assets or 30-day volume, or open a new account through a fee-rebate partner. Through {config['brand']}, {r8}% of the OKX futures fees you pay comes back in USDT every Monday, which brings the effective taker rate to {pct(net(O_TAKER, r8))}."),
        ("Is the OKX funding fee part of the trading fee?",
         "No. Funding is exchanged between long and short holders, every 8 hours by default (00:00, 08:00 and 16:00 UTC), and OKX says it takes no service fee on it. Because it does not go to the exchange, it is not covered by a fee rebate."),
    ]
    out.append(dict(
        slug="okx-futures-fees",
        venue=o,
        title=f"OKX Futures Fees 2026: Maker, Taker, Funding & a {r8}% Rebate | {config['brand']}",
        h1="OKX futures fees, <em>worked out in dollars.</em>",
        crumb="OKX futures fees",
        desc=(f"OKX futures fees are {pct(O_MAKER)} maker / {pct(O_TAKER)} taker at Lv1. What a month of trades costs, "
              f"how funding differs, and how a {r8}% rebate cuts taker to {pct(net(O_TAKER, r8))}."),
        lede=(f"The entry rate is {pct(O_MAKER)} maker and {pct(O_TAKER)} taker, charged on the whole position. "
              f"Here is what that comes to in a normal month, where funding fits in, and how to get {r8}% of it back."),
        published="2026-11-20", modified="2026-11-20", checked="20 Nov 2026",
        keyword="okx futures fees",
        body=body8, faqs=faqs8, signup=signup8,
        side_big=pct(net(O_TAKER, r8)), side_label=f"OKX taker you effectively pay after the {r8}% rebate (Lv1 {pct(O_TAKER)})",
    ))

    # ---- OKX vs Bitget futures fees (2026-11-23, 서이오) ------------------------------------------------
    # No new fee numbers: reuses only the rates already verified on the exchanges' own pages —
    #  OKX Lv1 0.02%/0.05%, VIP by assets or 30-day volume, liquidation at taker rate, funding 8h default
    #  (OKX help centre, checked 2026-11-20, see block above) and Bitget standard 0.02%/0.06%, VIP by volume/assets/BGB,
    #  funding every 8 hours (Bitget Trading Fees FAQ, checked 2026-11-03, see first block).
    #  Re-reading both pages on 2026-11-23 failed (fetch not approved in the scheduled run), so the text keeps the original check dates.
    #  Bitget UID steps re-read 2026-11-23 on "How to Check Your Bitget Account UID" (page dated 2026-01-30).
    bx, ox = V["bitget"], V["okx"]
    assert (bx["maker"], bx["taker"]) == (MAKER, TAKER) and (ox["maker"], ox["taker"]) == (O_MAKER, O_TAKER)
    rb9, ro9 = bx["rebate"], ox["rebate"]
    sign_o9, sign_b9 = link(ox, "guide-okx-vs-bitget"), link(bx, "guide-okx-vs-bitget")
    def s9(x): return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos9, n9 = 10000, 20
    habits9 = [("Market in, market out", O_TAKER * 2, TAKER * 2),
               ("Limit in, market out", O_MAKER + O_TAKER, MAKER + TAKER),
               ("Limit in, limit out", O_MAKER * 2, MAKER * 2)]
    rows9 = "".join(
        f"<tr><td>{h}</td><td>{s9(pos9 * o_ / 100 * n9)}</td><td>{s9(pos9 * o_ / 100 * n9 * (1 - ro9 / 100))}</td>"
        f"<td>{s9(pos9 * b_ / 100 * n9)}</td><td>{s9(pos9 * b_ / 100 * n9 * (1 - rb9 / 100))}</td></tr>"
        for h, o_, b_ in habits9)
    gap9 = pos9 * (TAKER - O_TAKER) / 100 * 2 * n9
    body9 = f"""
<h2>The short version</h2>
<p>On the entry fee tier, OKX and Bitget charge the same for maker orders on perpetual futures, <b>{pct(O_MAKER)}</b>. The difference is on the taker side: <b>{pct(O_TAKER)} on OKX against {pct(TAKER)} on Bitget</b>. If most of your fills are market orders, OKX is the cheaper of the two by one basis point per side. If you mostly work with resting limit orders, the two cost the same.</p>
<p>That is a small gap on a single trade and a real one over a month. A trader who opens and closes a {s9(pos9)} position {n9} times with market orders pays {s9(gap9)} more on Bitget than on OKX, before any rebate. Below we put both exchanges side by side in dollars, cover what changes the rate (VIP levels, order type, liquidations), and show what a fee rebate through {config['brand']} leaves you paying on each.</p>
<p class="src">Sources: OKX Lv1 rates from <a href="{OKX_CALC}" target="_blank" rel="noopener">How are futures trading fees calculated on OKX?</a> and the <a href="{OKX_RULES}" target="_blank" rel="noopener">OKX Trading Fee Rules FAQ</a>, checked 20 Nov 2026. Bitget standard rates from the <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a>, checked 3 Nov 2026. The rate on your own logged-in fee page always takes precedence.</p>

<h2>Side by side: the rates that matter</h2>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Entry tier, USDT perpetuals</th><th>OKX (Lv1)</th><th>Bitget (standard)</th></tr></thead>
  <tbody>
    <tr><td>Maker fee</td><td>{pct(O_MAKER)}</td><td>{pct(MAKER)}</td></tr>
    <tr><td>Taker fee</td><td>{pct(O_TAKER)}</td><td>{pct(TAKER)}</td></tr>
    <tr><td>Market round trip on {s9(pos9)}</td><td>{s9(pos9 * O_TAKER / 100 * 2)}</td><td>{s9(pos9 * TAKER / 100 * 2)}</td></tr>
    <tr><td>How VIP levels are set</td><td>Assets or 30-day volume, whichever is better</td><td>Volume, assets or BGB holdings</td></tr>
    <tr><td>Default funding interval</td><td>Every 8 hours</td><td>Every 8 hours</td></tr>
    <tr><td>{config['brand']} rebate</td><td>{ro9}%</td><td>{rb9}%</td></tr>
    <tr class="tot"><td>Taker you effectively pay</td><td>{pct(net(O_TAKER, ro9))}</td><td>{pct(net(TAKER, rb9))}</td></tr>
  </tbody>
</table></div>
<p class="src">Fee rows from each exchange's own help centre (dates above). Rebate rows are {config['brand']}'s rates. The last row is the taker fee minus the rebate, not a rate either exchange quotes.</p>
<p>Both exchanges charge the fee on the full value of the position, not on the margin you put up, and both charge it twice: once to open and once to close. Leverage does not change the rate. It changes how big a position the same margin can open, and the fee follows the position. A {s9(1000)} margin at 10× pays fees on {s9(pos9)}.</p>

<h2>What a month costs on each, before and after the rebate</h2>
<p>Same trader, same habits, two exchanges: {n9} round trips a month on a {s9(pos9)} position. The three rows are three ways of placing the orders.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Habit</th><th>OKX fees</th><th>OKX net ({ro9}%)</th><th>Bitget fees</th><th>Bitget net ({rb9}%)</th></tr></thead>
  <tbody>{rows9}</tbody>
</table></div>
<p class="src">OKX Lv1 {pct(O_MAKER)} / {pct(O_TAKER)} (checked 20 Nov 2026), Bitget standard {pct(MAKER)} / {pct(TAKER)} (checked 3 Nov 2026). Funding and VIP discounts not included. The table is arithmetic, not a forecast of anyone's trading.</p>
<p>Two things stand out. First, the order habit moves the bill far more than the choice of exchange: going from market-in-market-out to limit-in-limit-out cuts the monthly cost by more than half on either venue. Second, once both legs are limit orders the two exchanges cost exactly the same, because the maker rates match. The OKX advantage only exists on taker fills.</p>
<p>To try your own size and trade count on both exchanges at once, use the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>What changes your rate on each exchange</h2>
<p><b>VIP levels.</b> OKX's fee rules say VIP levels depend on your asset balance or your trading volume over the past 30 days, and you get whichever gives the better rate. Bitget says its rates fall as you move up VIP levels based on trading volume, assets or BGB holdings. Either way, the thresholds are aimed at large accounts. If you trade a few thousand dollars at a time, plan around the entry rates in the table, and read the current thresholds on each exchange's own fee page rather than on third-party lists.</p>
<p><b>Order type.</b> A taker order fills straight away against the book: every market order, and a limit order priced to fill at once. A maker order rests on the book until someone trades against it. Stop-losses that trigger as market orders are taker fills on both exchanges, so even a patient trader pays the taker rate on some exits. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains the difference in more depth.</p>
<p><b>Liquidation.</b> OKX's fee rules say a forced liquidation is charged at the taker rate of your current tier, on top of the loss. That is one more reason to size positions so a single move cannot liquidate you.</p>

<h2>Funding is not part of the comparison</h2>
<p>Perpetual futures on both exchanges also carry funding, a payment between long and short holders that keeps the contract price close to the spot price. OKX exchanges funding every 8 hours by default, at 00:00, 08:00 and 16:00 UTC, and some contracts switch to every 1, 2 or 4 hours when the rate hits its cap or floor. Bitget's FAQ also gives 8 hours. When the rate is positive, longs pay shorts; when negative, shorts pay longs.</p>
<p>Funding goes from trader to trader, so neither exchange keeps it and no rebate applies to it. The rate depends on the contract and the moment, not on which exchange's fee schedule is cheaper, so it does not belong in a fee comparison. Check the live rate and countdown on the contract page before you hold through a funding time. Our <a href="how-funding-fees-work.html">funding fees guide</a> explains how the rate moves.</p>
<p class="src">Funding sources: <a href="{OKX_FUND}" target="_blank" rel="noopener">OKX perpetual funding fee mechanism</a> (checked 20 Nov 2026) and <a href="{BRK_URL}" target="_blank" rel="noopener">Understanding Bitget's Fees</a> (checked 3 Nov 2026).</p>

<h2>Which one fits how you trade</h2>
<ul>
  <li><b>Mostly market orders, short holds.</b> OKX's lower taker rate is the one number that separates the two. After rebates the effective taker is {pct(net(O_TAKER, ro9))} on OKX and {pct(net(TAKER, rb9))} on Bitget.</li>
  <li><b>Mostly limit orders.</b> Fees are a tie at {pct(O_MAKER)} per side, so choose on what else matters to you: the contracts you trade, the app, and which entity serves your country.</li>
  <li><b>Already using one of them.</b> Switching exchanges to save one basis point is rarely worth the hassle. Moving more of your entries to limit orders saves more on either.</li>
</ul>
<p>None of this is a recommendation to trade. It is a comparison of what trading costs if you already do. For the full picture on each venue, see our <a href="okx-futures-fees.html">OKX futures fees guide</a> and <a href="bitget-futures-fees.html">Bitget futures fees guide</a>, or the <a href="../index.html#venues">ranking of all eleven exchanges</a> by the taker fee left after the rebate.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p><a href="{sign_o9}" target="_blank" rel="sponsored nofollow noopener">OKX ({ro9}% back)</a> or <a href="{sign_b9}" target="_blank" rel="sponsored nofollow noopener">Bitget ({rb9}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>OKX website: hover over the profile option, or open Profile &gt; Personal info and use the copy button. Bitget website: hover over the My Profile icon in the top-right corner and click to copy. In either app, open your profile from the home screen and the UID is shown with a copy option.</p></div></li>
  <li><div><b>Send "exchange name + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">UID steps from <a href="{OKX_UID}" target="_blank" rel="noopener">OKX: How do I find my user ID (UID)?</a> (checked 20 Nov 2026) and <a href="{UID_URL}" target="_blank" rel="noopener">Bitget: How to Check Your Bitget Account UID</a> (checked 23 Nov 2026). More on each account: <a href="../exchanges/okx.html">OKX referral page</a> · <a href="../exchanges/bitget.html">Bitget referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you more than you expect, quickly, and can wipe out your whole margin. A lower fee or a rebate reduces your costs; it does not make a losing strategy profitable. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">OKX and Bitget each decide which countries they serve, and OKX runs separate regional entities, so check the terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice, and {config['brand']} earns a referral commission, part of which it shares with you as the rebate.</p>
</div>
"""
    faqs9 = [
        ("Is OKX or Bitget cheaper for futures?",
         f"On the entry tier, maker orders cost the same on both ({pct(O_MAKER)}). Taker orders cost {pct(O_TAKER)} on OKX and {pct(TAKER)} on Bitget, so OKX is cheaper if you mostly use market orders. Rates checked on each exchange's help centre (OKX 20 Nov 2026, Bitget 3 Nov 2026); your logged-in fee page always applies."),
        ("What do I pay after a rebate on OKX and Bitget?",
         f"Through {config['brand']}, {ro9}% of OKX futures fees and {rb9}% of Bitget futures fees come back in USDT every Monday. That brings the effective taker rate to {pct(net(O_TAKER, ro9))} on OKX and {pct(net(TAKER, rb9))} on Bitget. You still pay the normal fee when you trade; the rebate is paid afterwards."),
        ("Does the funding fee differ between OKX and Bitget?",
         "Funding is not a trading fee. On both exchanges it is exchanged between long and short holders, every 8 hours by default, and the exchange does not keep it. The rate depends on the contract and market conditions, so check it on the contract page. No rebate applies to funding."),
    ]
    out.append(dict(
        slug="okx-vs-bitget-futures-fees",
        venue=ox,
        title=f"OKX vs Bitget Futures Fees 2026: Maker, Taker & Rebates Compared | {config['brand']}",
        h1="OKX vs Bitget futures fees, <em>side by side.</em>",
        crumb="OKX vs Bitget futures fees",
        desc=(f"OKX vs Bitget futures fees: both {pct(O_MAKER)} maker, taker {pct(O_TAKER)} vs {pct(TAKER)}. Monthly cost in dollars "
              f"for three order habits, and what a {ro9}% rebate leaves you paying."),
        lede=(f"Maker fees are a tie. Taker fees are not: {pct(O_TAKER)} on OKX, {pct(TAKER)} on Bitget. "
              f"Here is what that difference comes to in a month, and what each costs after a rebate."),
        published="2026-11-23", modified="2026-11-23", checked="20 Nov 2026 (OKX) · 3 Nov 2026 (Bitget)",
        keyword="okx vs bitget fees",
        body=body9, faqs=faqs9, signup=sign_o9,
        side_big=pct(net(O_TAKER, ro9)), side_label=f"OKX taker you effectively pay after the {ro9}% rebate (Bitget: {pct(net(TAKER, rb9))})",
    ))

    # ---- OKX UID: find it and use it to claim a rebate (2026-11-24, 서이오) ------------------------------
    # No new numbers. UID steps and fees reuse only what was verified 2026-11-20 on OKX's own help centre (block above):
    #  "How do I find my user ID (UID)?" (updated 2026-08-25): web = hover over the profile option, or Profile > Personal info
    #  + copy button; app = menu > User Center, UID in the Profile section with Copy.
    #  Lv1 0.02% / 0.05%, liquidation at current taker rate, VIP by assets or 30-day volume, funding 8h, regional entities.
    #  Re-reading the UID page on 2026-11-24 failed (fetch not approved in the scheduled run), so the text keeps 20 Nov 2026.
    ou = V["okx"]
    assert (ou["maker"], ou["taker"]) == (O_MAKER, O_TAKER), "OKX fee in VENUES no longer matches the verified guide numbers"
    r10 = ou["rebate"]
    signup10 = link(ou, "guide-okx-uid")
    def s10(x): return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    size10, trips10 = 5000, 30
    habits10 = [("Market in, market out", O_TAKER * 2), ("Limit in, market out", O_MAKER + O_TAKER), ("Limit in, limit out", O_MAKER * 2)]
    rows10 = "".join(
        f"<tr><td>{h}</td><td>${size10 * rt / 100:,.2f}</td><td>${size10 * rt / 100 * trips10:,.2f}</td>"
        f"<td>+${size10 * rt / 100 * trips10 * r10 / 100:,.2f}</td><td>${size10 * rt / 100 * trips10 * (1 - r10 / 100):,.2f}</td></tr>"
        for h, rt in habits10)
    mo10_t = size10 * O_TAKER / 100 * 2 * trips10
    body10 = f"""
<h2>The short version</h2>
<p>Your OKX UID is the user ID number attached to your account. On the OKX website, hover over the profile option at the top of the page and the UID is shown there. You can also open <b>Profile &gt; Personal info</b> and use the copy button next to it. In the OKX app, open the menu to reach the <b>User Center</b>; the UID sits in the Profile section with a <b>Copy</b> option.</p>
<p>If that is all you came for, you are done. The rest of this page is for people who were asked for their UID by a fee-rebate service and want to know three things first: why the number is needed, what is safe to send alongside it, and whether the rebate is worth the two minutes on OKX's actual fees.</p>
<p class="src">Source: <a href="{OKX_UID}" target="_blank" rel="noopener">How do I find my user ID (UID)?</a> (OKX help centre, updated 25 Aug 2026), checked 20 Nov 2026. OKX runs separate regional entities and updates its menus from time to time, so if a button has moved on your version, that help article is the place to look.</p>

<h2>How to find your OKX UID on the website</h2>
<ol class="gd-steps">
  <li><div><b>Log in at okx.com</b><p>Use the account you actually trade on. If you have more than one, check you are in the right one before you copy anything.</p></div></li>
  <li><div><b>Hover over the profile option</b><p>It is in the top bar. Your user ID appears in the panel that opens.</p></div></li>
  <li><div><b>Or open Profile &gt; Personal info</b><p>The UID is listed on that page with a copy button beside it. Copying beats retyping a long number by hand.</p></div></li>
</ol>

<h2>How to find your OKX UID in the app</h2>
<ol class="gd-steps">
  <li><div><b>Open the OKX app and log in</b><p>Same rule: be sure you are on the account you want the rebate on.</p></div></li>
  <li><div><b>Open the menu and go to User Center</b><p>This is where OKX keeps your account details.</p></div></li>
  <li><div><b>Find the Profile section and tap Copy</b><p>Your UID is shown there. Tap Copy and paste it somewhere to check it.</p></div></li>
</ol>
<p style="margin-top:20px">Before sending it anywhere, read the pasted number once against the screen. One wrong digit belongs to a different account, and a rebate cannot be matched to your trades until the number is right.</p>

<h2>Why a rebate service asks for it</h2>
<p>When an account is opened through a referral link, OKX records it under the referrer and shares part of the trading fees that account pays. A fee-rebate service such as {config['brand']} passes a slice of that share back to the trader. The UID is the link between the two records: it lets us find your account in the referral report and work out how much of your fees to return each week. Our guide to <a href="how-fee-rebates-work.html">how fee rebates work</a> goes through where the money comes from.</p>
<p>The same mechanism explains the most common disappointment. The referral is fixed when the account is created. An OKX account you opened earlier without our link is not in our referral report, so sending its UID will not start a rebate. The rebate described here is for a <b>new</b> OKX account opened through the sign-up button on this page.</p>

<h2>What to send, and what never to send</h2>
<p>A UID tells someone which account you mean. It is not a key to that account: logging in, trading and withdrawing need your password, your two-factor codes or an API key. So sending a UID to claim a rebate or to get support is routine. Everything else stays with you.</p>
<ul>
  <li><b>Send:</b> the exchange and the number, for example "OKX 1234567890" with your own UID.</li>
  <li><b>Never send:</b> passwords, 2FA or email verification codes, API keys, seed phrases, or screenshots that show any of them.</li>
  <li><b>Be suspicious of:</b> anyone who messages you first, or who asks for your UID together with anything else. We reply only to conversations you start, and we never ask for login details.</li>
</ul>

<h2>What the rebate is worth on OKX</h2>
<p>At OKX's entry fee level (Lv1), futures cost {pct(O_MAKER)} for maker orders and {pct(O_TAKER)} for taker orders, according to OKX's own explanation of <a href="{OKX_CALC}" target="_blank" rel="noopener">how futures trading fees are calculated</a>. The fee is charged on the full position value, not your margin, once when you open and again when you close. VIP levels pay less, but OKX sets them by asset balance or 30-day trading volume, at levels aimed at large accounts.</p>
<p>Here is a trader who opens and closes a {s10(size10)} position (margin times leverage) {trips10} times in a month, with three order habits, and what comes back through {config['brand']}'s {r10}% rebate on OKX.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Habit</th><th>Per round trip</th><th>Fees for {trips10}</th><th>Rebate {r10}%</th><th>Net cost</th></tr></thead>
  <tbody>{rows10}</tbody>
</table></div>
<p class="src">OKX Lv1 futures rates {pct(O_MAKER)} / {pct(O_TAKER)} from the <a href="{OKX_CALC}" target="_blank" rel="noopener">OKX help centre</a> and <a href="{OKX_RULES}" target="_blank" rel="noopener">Trading Fee Rules FAQ</a>, checked 20 Nov 2026. Funding and VIP discounts not included. The table is arithmetic, not a forecast of anyone's trading. The rate on your logged-in fee page always applies.</p>
<p>The habit that pays most in fees also gets the most back: on the market-in, market-out row, {s10(mo10_t)} of fees returns {s10(mo10_t * r10 / 100)} in a month. In rate terms, the rebate brings the taker fee you effectively pay from {pct(O_TAKER)} to <b>{pct(net(O_TAKER, r10))}</b>, and the maker fee from {pct(O_MAKER)} to {pct(net(O_MAKER, r10))}. You still pay OKX's normal fee when you trade; the rebate is paid afterwards, in USDT, every Monday.</p>
<p>Two things the rebate does not touch. Funding moves between long and short holders, every 8 hours by default on OKX, and OKX says it takes no service fee on it, so there is nothing to share back. And if a position is forcibly liquidated, OKX charges that at your taker rate on top of the loss; a rebate on the fee does nothing about the loss. For the full fee picture, read <a href="okx-futures-fees.html">OKX futures fees explained</a>, or put your own numbers in the <a href="../tools/futures-fee-calculator.html">fee calculator</a>.</p>

<h2>How to sign up and claim the {r10}% rebate on OKX</h2>
<ol class="gd-steps">
  <li><div><b>Open a new OKX account through our link</b><p>Use the sign-up button on this page. The referral is attached by the link, so there is no code to type. It only works for a new account.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication and complete identity verification if OKX asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>Website: hover over the profile option, or Profile &gt; Personal info and the copy button. App: menu, User Center, Profile section, Copy.</p></div></li>
  <li><div><b>Send "OKX + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p style="margin-top:20px">Still choosing an exchange? The <a href="../index.html#venues">exchange ranking</a> sorts every venue we list by the taker fee left after the rebate, and <a href="okx-vs-bitget-futures-fees.html">OKX vs Bitget futures fees</a> puts the two side by side. For the account itself, see our <a href="../exchanges/okx.html">OKX referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you more than you expect, quickly, and can wipe out your whole margin. A fee rebate lowers your costs; it does not make a losing strategy profitable. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">OKX decides which countries it serves and runs separate regional entities, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice, and {config['brand']} earns a referral commission, part of which it shares with you as the rebate.</p>
</div>
"""
    faqs10 = [
        ("Where do I find my OKX UID?",
         "On the OKX website, log in and hover over the profile option to see your user ID, or open Profile > Personal info and use the copy button. In the app, open the menu, go to User Center, and copy the UID from the Profile section. These steps are from OKX's help centre, checked 20 November 2026."),
        ("Is it safe to share my OKX UID?",
         "A UID identifies your account; on its own it does not let anyone log in, trade or withdraw. Sharing it to claim a rebate or get support is normal. Never share your password, 2FA or email codes, API keys or seed phrase with anyone, including a rebate service."),
        ("Can I get a rebate on an OKX account I already have?",
         f"Not through {config['brand']}. The referral is attached when an account is created, so the rebate works only for a new OKX account opened through our link. On that account, {r10}% of the futures fees you pay comes back in USDT every Monday."),
    ]
    out.append(dict(
        slug="okx-uid",
        venue=ou,
        title=f"How to Find Your OKX UID (App & Web) and Claim a {r10}% Fee Rebate | {config['brand']}",
        h1="Your OKX UID: <em>where it is, and what it gets you.</em>",
        crumb="Find your OKX UID",
        desc=(f"Find your OKX UID on the website or in the app in a few taps, what is safe to send with it, "
              f"and how it gets {r10}% of your OKX futures fees back every week."),
        lede=("Website: hover over the profile option, or Profile > Personal info. App: menu, User Center, Profile. "
              f"Here is why a rebate service needs it, what never to send with it, and what {r10}% back is worth."),
        published="2026-11-24", modified="2026-11-24", checked="20 Nov 2026",
        keyword="okx uid",
        body=body10, faqs=faqs10, signup=signup10,
        side_big=pct(net(O_TAKER, r10)), side_label=f"OKX taker you effectively pay after the {r10}% rebate (Lv1 {pct(O_TAKER)})",
    ))

    # ---- BingX futures fees (2026-11-25, 서이오) -------------------------------------------------------
    # Verified 2026-11-25 on BingX's own support centre:
    #  "Perpetual Futures | Fee Schedule" (bingx.com/en/support/articles/360046487573): Taker 0.05%, Maker 0.02%,
    #   "VIP users can enjoy trading fee discount" (no VIP table on that page), funding settled 00:00/08:00/16:00 (UTC+8)
    #   = 16:00/00:00/08:00 UTC, longs pay shorts when positive, rate clamped between -0.3% and 0.3%,
    #   liquidation when Margin Rate <= Maintenance Margin Rate (0.5%) + Taker Fee Rate.
    #  "BingX Tutorial | How to Find My UID?" (articles/11257209092367): web = hover the profile icon top right, UID in dropdown,
    #   copy icon; app = tap 'Profile' icon upper left, UID beside avatar, copy icon.
    #  bingx.com/support/costs showed no fee table in fetched HTML — not used.
    B_MAKER, B_TAKER = 0.02, 0.05
    B_FEE = "https://bingx.com/en/support/articles/360046487573-perpetual-futures-fee-schedule"
    B_UID = "https://bingx.com/en/support/articles/11257209092367"
    bg = V["bingx"]
    assert (bg["maker"], bg["taker"]) == (B_MAKER, B_TAKER), "BingX fee in VENUES no longer matches the verified guide numbers"
    r11 = bg["rebate"]
    signup11 = link(bg, "guide-bingx-fees")
    def s11(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos11, n11 = 10000, 20
    habits11 = [("Market in, market out", B_TAKER * 2), ("Limit in, market out", B_MAKER + B_TAKER), ("Limit in, limit out", B_MAKER * 2)]
    rows11 = "".join(
        f"<tr><td>{h}</td><td>{s11(pos11 * rt / 100)}</td><td>{s11(pos11 * rt / 100 * n11)}</td>"
        f"<td>+{s11(pos11 * rt / 100 * n11 * r11 / 100)}</td><td>{s11(pos11 * rt / 100 * n11 * (1 - r11 / 100))}</td></tr>"
        for h, rt in habits11)
    mo11 = pos11 * B_TAKER / 100 * 2 * n11
    fund11 = pos11 * 0.01 / 100
    body11 = f"""
<h2>The short version</h2>
<p>BingX's published rate for perpetual futures is <b>{pct(B_MAKER)} for maker orders</b> (orders that rest on the book) and <b>{pct(B_TAKER)} for taker orders</b> (orders that fill straight away). Those are the numbers on BingX's own fee schedule page, which also says VIP users get a discount on top. Everyone else pays the two rates above.</p>
<p>Percentages that small are easy to wave away, so this page turns them into dollars: what one trade costs, what a normal month costs for three different order habits, how funding is different from a trading fee, and what is left to pay after a {r11}% fee rebate through {config['brand']}. Short version of the last part: the taker rate you effectively pay drops to <b>{pct(net(B_TAKER, r11))}</b>.</p>
<p class="src">Source: <a href="{B_FEE}" target="_blank" rel="noopener">BingX: Perpetual Futures | Fee Schedule</a>, checked 25 Nov 2026. The rate on your logged-in BingX account always takes precedence over anything written here, including this page.</p>

<h2>How the fee on a BingX futures trade adds up</h2>
<p>Perpetual futures fees are worked out on the value of the position, not on the margin you put down. A {s11(1000)} margin at 10× leverage controls a {s11(pos11)} position, and the fee is charged on the {s11(pos11)}. Leverage does not change the rate. It changes how big a position the same deposit can open, and the fee grows with the position.</p>
<p>You pay twice: once when you open and once when you close. So a round trip on a {s11(pos11)} position with market orders both ways costs {s11(pos11 * B_TAKER / 100)} to open and {s11(pos11 * B_TAKER / 100)} to close, {s11(pos11 * B_TAKER / 100 * 2)} in total. If the price barely moves, that {s11(pos11 * B_TAKER / 100 * 2)} is the whole result of the trade, and it comes out of your margin.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>One round trip ({s11(pos11)})</th><th>{n11} round trips</th><th>{r11}% rebate back</th><th>Net month</th></tr></thead>
  <tbody>{rows11}</tbody>
</table></div>
<p class="src">BingX standard rates {pct(B_MAKER)} maker / {pct(B_TAKER)} taker (checked 25 Nov 2026). Funding and VIP discounts not included. The table is plain arithmetic on those two rates, not a forecast of anyone's trading.</p>
<p>The habit matters more than anything else on the page. Swapping market orders for resting limit orders on both legs cuts the monthly bill from {s11(mo11)} to {s11(pos11 * B_MAKER / 100 * 2 * n11)} before any rebate. Most traders land somewhere in the middle row: patient on the way in, a market order or a triggered stop on the way out. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> goes through when a limit order still counts as a taker fill.</p>

<h2>VIP discounts</h2>
<p>BingX's fee schedule says VIP users can get a trading fee discount and points to its separate fee page for the levels. We have not reproduced those thresholds here because we could not confirm the current table on BingX's own pages on the day we checked. If you trade a few thousand dollars at a time, the standard {pct(B_MAKER)} / {pct(B_TAKER)} is the rate to plan around. If your volume is large, read the live VIP table on BingX after you log in and compare it with a rebate, since the two are calculated differently.</p>

<h2>Funding is not a trading fee</h2>
<p>Holding a perpetual futures position through certain times also means paying or receiving funding. BingX settles funding three times a day, at 00:00, 08:00 and 16:00 in UTC+8 (that is 16:00, 00:00 and 08:00 UTC), and only on positions that are open at that moment. When the funding rate is positive, longs pay shorts; when it is negative, shorts pay longs. BingX's formula caps the rate between −0.3% and 0.3% per settlement.</p>
<p>The payment is the rate times your position value. As a purely illustrative figure, a rate of 0.01% on a {s11(pos11)} position would be {s11(fund11)} for that settlement. The live rate on the contract page is the only one that counts, and it changes. Because funding moves between traders and does not go to BingX as a fee, no rebate applies to it. Our <a href="how-funding-fees-work.html">funding fees guide</a> explains why the rate moves the way it does.</p>
<p><b>One more cost to know about.</b> BingX's fee page lists liquidation as happening when your margin rate falls to the maintenance margin rate (0.5%) plus the taker fee rate. In plain terms, the fee to close the position is already counted in where liquidation sits, which is one more reason to keep leverage low enough that a single move cannot reach it.</p>
<p class="src">Funding and liquidation wording from <a href="{B_FEE}" target="_blank" rel="noopener">BingX: Perpetual Futures | Fee Schedule</a>, checked 25 Nov 2026.</p>

<h2>Where BingX sits against other exchanges</h2>
<p>A {pct(B_TAKER)} taker rate matches OKX's entry level and is a little under the {pct(V['bitget']['taker'])} Bitget charges on its standard tier. Maker orders cost {pct(B_MAKER)} at all three. After the {config['brand']} rebate, BingX's effective taker rate is {pct(net(B_TAKER, r11))}. If you want to compare every venue we list by the fee that is left after the rebate, use the <a href="../index.html#venues">exchange ranking</a> or put your own size and trade count into the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>
<p>A cheaper fee is not a reason to move. If you already trade somewhere and know the platform, a basis point is rarely worth the switch. Moving more of your entries to limit orders saves more on any exchange.</p>

<h2>How to sign up and claim the {r11}% rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new BingX account through our link</b><p><a href="{signup11}" target="_blank" rel="sponsored nofollow noopener">Sign up to BingX ({r11}% back)</a>. The referral is attached by the link, so there is nothing to type. It only works for a new account, not one you already have.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if BingX asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>Website: hover over the profile icon in the top-right corner; the UID is in the dropdown with a copy icon next to it. App: tap the Profile icon in the upper-left corner; the UID is beside your avatar, with a copy icon on the right.</p></div></li>
  <li><div><b>Send "BingX + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your BingX futures fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">UID steps from <a href="{B_UID}" target="_blank" rel="noopener">BingX Tutorial: How to Find My UID?</a>, checked 25 Nov 2026. More on the account: <a href="../exchanges/bingx.html">BingX referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces your costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">BingX decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from BingX and shares part of it with you as the rebate.</p>
</div>
"""
    faqs11 = [
        ("What are BingX's futures trading fees?",
         f"BingX's fee schedule for perpetual futures lists {pct(B_MAKER)} for maker orders and {pct(B_TAKER)} for taker orders, checked 25 November 2026. The fee is charged on the position value when you open and again when you close. VIP users can get a discount, and the rate shown in your logged-in account always applies."),
        ("How do I get a discount on BingX futures fees?",
         f"Use limit orders that rest on the book to pay the maker rate instead of the taker rate, reach a VIP level, or open a new account through a fee-rebate partner. Through {config['brand']}, {r11}% of the BingX futures fees you pay comes back in USDT every Monday, which brings the effective taker rate to {pct(net(B_TAKER, r11))}."),
        ("Is the BingX funding fee covered by the rebate?",
         "No. Funding is paid between long and short holders, settled at 00:00, 08:00 and 16:00 UTC+8 on open positions, and it does not go to BingX as a trading fee. Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="bingx-futures-fees",
        venue=bg,
        title=f"BingX Futures Fees 2026: Maker, Taker, Funding & a {r11}% Rebate | {config['brand']}",
        h1="BingX futures fees, <em>in plain dollars.</em>",
        crumb="BingX futures fees",
        desc=(f"BingX futures fees are {pct(B_MAKER)} maker / {pct(B_TAKER)} taker. What a trade and a month cost, "
              f"how funding works, and how a {r11}% rebate cuts taker to {pct(net(B_TAKER, r11))}."),
        lede=(f"{pct(B_MAKER)} maker and {pct(B_TAKER)} taker, charged on the whole position, twice per trade. "
              f"Here is what that comes to in a normal month, where funding fits, and how to get {r11}% of it back."),
        published="2026-11-25", modified="2026-11-25", checked="25 Nov 2026",
        keyword="bingx futures fees",
        body=body11, faqs=faqs11, signup=signup11,
        side_big=pct(net(B_TAKER, r11)), side_label=f"BingX taker you effectively pay after the {r11}% rebate (standard {pct(B_TAKER)})",
    ))

    # ---- BingX vs Bitget futures fees (2026-11-25 오후, 서이오) ------------------------------------------
    # No new numbers. Reuses only what is verified above on each exchange's own pages:
    #  BingX 0.02% / 0.05%, funding 00:00/08:00/16:00 UTC+8, rate clamped -0.3%..0.3% (fee schedule, checked 2026-11-25);
    #  BingX UID steps (tutorial, checked 2026-11-25).
    #  Bitget standard futures 0.02% / 0.06%, funding every 8 hours (Trading Fees FAQ, checked 2026-11-03);
    #  Bitget UID steps (support article dated 2026-01-30, checked 2026-11-19).
    #  blofin.com / gate.com official pages could not be fetched in this run, so those topics stay on hold.
    xb, xg = V["bingx"], V["bitget"]
    assert (xb["maker"], xb["taker"]) == (B_MAKER, B_TAKER), "BingX fee in VENUES no longer matches the verified guide numbers"
    assert (xg["maker"], xg["taker"]) == (MAKER, TAKER), "Bitget fee in VENUES no longer matches the verified guide numbers"
    rb12, rg12 = xb["rebate"], xg["rebate"]
    sign_b12, sign_g12 = link(xb, "guide-bingx-vs-bitget"), link(xg, "guide-bingx-vs-bitget")
    def s12(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos12, n12 = 10000, 20
    habits12 = [("Market in, market out", B_TAKER * 2, TAKER * 2), ("Limit in, market out", B_MAKER + B_TAKER, MAKER + TAKER), ("Limit in, limit out", B_MAKER * 2, MAKER * 2)]
    def mo12(rt): return pos12 * rt / 100 * n12
    rows12 = "".join(
        f"<tr><td>{h}</td><td>{s12(mo12(b))}</td><td>{s12(mo12(g))}</td><td>{s12(mo12(b) * (1 - rb12 / 100))}</td><td>{s12(mo12(g) * (1 - rg12 / 100))}</td></tr>"
        for h, b, g in habits12)
    gap_raw12 = mo12(TAKER * 2) - mo12(B_TAKER * 2)
    gap_net12 = mo12(TAKER * 2) * (1 - rg12 / 100) - mo12(B_TAKER * 2) * (1 - rb12 / 100)
    body12 = f"""
<h2>The short version</h2>
<p>On a standard account, the two exchanges charge the same for maker orders, <b>{pct(B_MAKER)}</b>, and differ by one basis point on taker orders: <b>{pct(B_TAKER)} on BingX</b> against <b>{pct(TAKER)} on Bitget</b>. Both rates are charged on the full position value, once when you open and once when you close.</p>
<p>That one basis point only matters if you use market orders a lot. For a trader who opens and closes a {s12(pos12)} position {n12} times a month with market orders both ways, it comes to {s12(gap_raw12)} a month. With limit orders on both legs, there is no difference at all. After a {config['brand']} rebate ({rb12}% on BingX, {rg12}% on Bitget), the effective taker rate is <b>{pct(net(B_TAKER, rb12))}</b> on BingX and <b>{pct(net(TAKER, rg12))}</b> on Bitget.</p>
<p class="src">Sources: <a href="{B_FEE}" target="_blank" rel="noopener">BingX: Perpetual Futures | Fee Schedule</a>, checked 25 Nov 2026 · <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a>, checked 3 Nov 2026. Both exchanges offer lower VIP rates for large accounts. The rate on your logged-in fee page always takes precedence over this page.</p>

<h2>The rates side by side</h2>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Standard account</th><th>BingX</th><th>Bitget</th></tr></thead>
  <tbody>
    <tr><td>Maker (order rests on the book)</td><td>{pct(B_MAKER)}</td><td>{pct(MAKER)}</td></tr>
    <tr><td>Taker (order fills straight away)</td><td>{pct(B_TAKER)}</td><td>{pct(TAKER)}</td></tr>
    <tr><td>{config['brand']} rebate</td><td>{rb12}%</td><td>{rg12}%</td></tr>
    <tr><td>Maker after rebate</td><td>{pct(net(B_MAKER, rb12))}</td><td>{pct(net(MAKER, rg12))}</td></tr>
    <tr><td><b>Taker after rebate</b></td><td>{pct(net(B_TAKER, rb12))}</td><td>{pct(net(TAKER, rg12))}</td></tr>
  </tbody>
</table></div>
<p class="src">Perpetual futures, standard (non-VIP) rates. BingX checked 25 Nov 2026, Bitget checked 3 Nov 2026, each on the exchange's own help pages. Rebate rates are {config['brand']}'s current shares and are paid weekly in USDT.</p>
<p>A taker fill is any order that takes liquidity already on the book: a market order, a stop that triggers as a market order, or a limit order priced through the market so it fills on arrival. A maker fill is a limit order that sits on the book until someone else trades against it. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> goes through the edge cases.</p>

<h2>What a month costs on each</h2>
<p>Rates this small only make sense in dollars. Here is one trader, a {s12(pos12)} position (margin times leverage, so {s12(1000)} at 10×), opened and closed {n12} times in a month, under three order habits. The first two columns are the fees you pay when you trade. The last two are what is left after the weekly rebate comes back.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>BingX fees</th><th>Bitget fees</th><th>BingX net</th><th>Bitget net</th></tr></thead>
  <tbody>{rows12}</tbody>
</table></div>
<p class="src">Arithmetic on the standard rates above ({n12} round trips of {s12(pos12)}). Funding, VIP discounts and slippage not included. This is not a forecast of anyone's trading results.</p>
<p>Three things stand out. First, the order habit moves the bill far more than the choice of exchange: on either venue, going from market orders on both legs to limit orders on both legs cuts the monthly fees by more than half. Second, the gap between the two exchanges is widest for market-order traders, {s12(gap_raw12)} a month before rebates and {s12(gap_net12)} after. Third, for someone who already works with resting limit orders on both sides, the two are effectively the same price; the rebate share decides it, and that is only a few dollars.</p>
<p>Your own numbers will differ. Put your position size and trade count into the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a> to see both venues, and the rest of our list, in one view.</p>

<h2>Funding works differently on each</h2>
<p>Funding is not a trading fee, and it is not where either exchange makes money. It is a payment between traders who hold long and short positions at settlement time, designed to keep the perpetual price close to the spot price. When the rate is positive, longs pay shorts; when it is negative, shorts pay longs. It is charged on position value, so it grows with leverage just as trading fees do.</p>
<p><b>BingX</b> settles funding three times a day, at 00:00, 08:00 and 16:00 UTC+8 (16:00, 00:00 and 08:00 UTC), and its fee schedule says the rate is clamped between −0.3% and 0.3% per settlement. <b>Bitget</b>'s fees FAQ describes funding as exchanged every 8 hours. On both, only positions open at the settlement moment pay or receive anything, and the live rate on the contract page is the only one that counts.</p>
<p>No rebate applies to funding on either exchange, because neither keeps it as a fee. If you hold positions for days, funding can add up to more than your trading fees, and it can go in your favour as easily as against you. Our <a href="how-funding-fees-work.html">funding fees guide</a> explains why the rate moves.</p>

<h2>Which one should you pick?</h2>
<p>On fees alone, BingX is slightly cheaper for anyone who uses market orders, and the two are level for patient limit-order traders. That is the whole fee story, and it is a small one. Things that matter more:</p>
<ul>
  <li><b>Where you live.</b> Each exchange decides which countries it serves. Read the terms for your country before you open anything.</li>
  <li><b>The contracts you trade.</b> Check that the pairs, leverage limits and order types you rely on exist on the platform you choose.</li>
  <li><b>What you already know.</b> If you trade on one of them already and know the interface, a basis point is rarely a reason to move. Changing how you place orders saves more.</li>
  <li><b>Account age.</b> A fee rebate through a referral link only works on a <b>new</b> account. An account you opened earlier without our link cannot be added afterwards.</li>
</ul>
<p>If you are comparing more widely, the <a href="../index.html#venues">exchange ranking</a> sorts every venue we list by the taker fee left after the rebate. For one exchange in depth, read <a href="bingx-futures-fees.html">BingX futures fees explained</a> or <a href="bitget-futures-fees.html">Bitget futures fees explained</a>, and <a href="okx-vs-bitget-futures-fees.html">OKX vs Bitget</a> if OKX is also on your list.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p><a href="{sign_b12}" target="_blank" rel="sponsored nofollow noopener">BingX ({rb12}% back)</a> or <a href="{sign_g12}" target="_blank" rel="sponsored nofollow noopener">Bitget ({rg12}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>BingX website: hover over the profile icon at the top right; the UID is in the dropdown with a copy icon. BingX app: tap the Profile icon at the upper left; the UID is beside your avatar. Bitget website: hover over the profile icon at the top right and click the UID to copy it. Bitget app: tap the profile icon at the top left of the Home page, then Profile.</p></div></li>
  <li><div><b>Send "exchange name + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">UID steps from <a href="{B_UID}" target="_blank" rel="noopener">BingX Tutorial: How to Find My UID?</a> (checked 25 Nov 2026) and <a href="{UID_URL}" target="_blank" rel="noopener">Bitget: How to Check Your Bitget Account UID</a> (checked 19 Nov 2026). More on each account: <a href="../exchanges/bingx.html">BingX referral page</a> · <a href="../exchanges/bitget.html">Bitget referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces your costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">BingX and Bitget each decide which countries they serve, so check the terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from both exchanges and shares part of it with you as the rebate.</p>
</div>
"""
    faqs12 = [
        ("Is BingX or Bitget cheaper for futures?",
         f"Maker orders cost {pct(B_MAKER)} on both. Taker orders cost {pct(B_TAKER)} on BingX and {pct(TAKER)} on Bitget on a standard account, so BingX is slightly cheaper if you mostly use market orders. Rates checked on each exchange's own help pages (BingX 25 Nov 2026, Bitget 3 Nov 2026); your logged-in fee page always applies."),
        ("What do BingX and Bitget cost after a rebate?",
         f"Through {config['brand']}, {rb12}% of BingX futures fees and {rg12}% of Bitget futures fees come back in USDT every Monday. That brings the effective taker rate to {pct(net(B_TAKER, rb12))} on BingX and {pct(net(TAKER, rg12))} on Bitget. You pay the normal fee when you trade; the rebate is paid afterwards, and only on a new account opened through our link."),
        ("Is funding the same on BingX and Bitget?",
         "No rebate applies to funding on either, because it is paid between long and short holders, not to the exchange. BingX settles at 00:00, 08:00 and 16:00 UTC+8 with the rate clamped between -0.3% and 0.3%; Bitget exchanges funding every 8 hours. Check the live rate on the contract page before holding a position through settlement."),
    ]
    out.append(dict(
        slug="bingx-vs-bitget-futures-fees",
        venue=xb,
        title=f"BingX vs Bitget Futures Fees 2026: Maker, Taker & Rebates Compared | {config['brand']}",
        h1="BingX vs Bitget futures fees, <em>one basis point apart.</em>",
        crumb="BingX vs Bitget futures fees",
        desc=(f"BingX vs Bitget futures fees: both {pct(B_MAKER)} maker, taker {pct(B_TAKER)} vs {pct(TAKER)}. Monthly cost in dollars "
              f"for three order habits, funding rules, and what each costs after a rebate."),
        lede=(f"Maker fees are a tie at {pct(B_MAKER)}. Taker fees are {pct(B_TAKER)} on BingX and {pct(TAKER)} on Bitget. "
              f"Here is what that gap is worth in a month, how funding differs, and what is left after a rebate."),
        published="2026-11-25", modified="2026-11-25", checked="25 Nov 2026 (BingX) · 3 Nov 2026 (Bitget)",
        keyword="bingx vs bitget fees",
        body=body12, faqs=faqs12, signup=sign_b12,
        side_big=pct(net(B_TAKER, rb12)), side_label=f"BingX taker you effectively pay after the {rb12}% rebate (Bitget: {pct(net(TAKER, rg12))})",
    ))


    # ---- Bitunix futures fees (2026-11-26, 서이오) ---------------------------------------------------
    # Verified 2026-11-26 on Bitunix's own pages:
    #  U_FEE (Bitunix blog "Bitunix Fees 2026", update time 2026/09/07): futures VIP 0 0.02% maker / 0.06% taker,
    #    VIP 1 0.02/0.05, VIP 2 0.016/0.05, VIP 3 0.014/0.04; spot VIP 0 0.08/0.10; "Trading Fee = Trading Amount x Fee Rate",
    #    "$10,000 futures position with a 0.06% taker fee ... $6"; opening and closing fees applied on entry and exit;
    #    VIP from 30-day spot volume, 30-day futures volume or account balance (meet one) - VIP 1: 100,000 / 1,000,000 / 1,000 USDT.
    #  U_TERMS (Bitunix academy, futures page terms, update time 2026/09/22): funding typically every 8 hours,
    #    UTC+8 00:00/08:00/16:00, some low-liquidity pairs hourly; positive = longs pay shorts; 10,000 x 0.0074% = 0.74 USDT.
    #  No official Bitunix UID article found -> generic "open your profile" wording only (same as the referral page).
    U_FEE = "https://www.bitunix.com/hub/blog/bitunix-features/bitunix-fees-spot-futures-vip-trading-discounts"
    U_TERMS = "https://www.bitunix.com/hub/academy/trading-guide/futures-independent-trading-quick-start/futures-essential-course-understand-the-nouns-on-bitunix-futures-trading-page-in-one-article-web"
    U_MAKER, U_TAKER = 0.02, 0.06
    xu = V["bitunix"]
    assert (xu["maker"], xu["taker"]) == (U_MAKER, U_TAKER), "Bitunix fee in VENUES no longer matches the verified guide numbers"
    ru = xu["rebate"]
    sign_u = link(xu, "guide-bitunix-fees")
    def s13(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos13, n13 = 10000, 20
    habits13 = [("Market in, market out", U_TAKER * 2), ("Limit in, market out", U_MAKER + U_TAKER), ("Limit in, limit out", U_MAKER * 2)]
    rows13 = "".join(
        f"<tr><td>{h}</td><td>{s13(pos13 * rt / 100)}</td><td>{s13(pos13 * rt / 100 * n13)}</td><td>{s13(pos13 * rt / 100 * n13 * (1 - ru / 100))}</td></tr>"
        for h, rt in habits13)
    vip13 = [("VIP 0 (standard)", 0.02, 0.06), ("VIP 1", 0.02, 0.05), ("VIP 2", 0.016, 0.05), ("VIP 3", 0.014, 0.04)]
    viprows13 = "".join(f"<tr><td>{t}</td><td>{pct(m)}</td><td>{pct(k)}</td></tr>" for t, m, k in vip13)
    one_taker13 = pos13 * U_TAKER / 100
    body13 = f"""
<h2>The short version</h2>
<p>A standard (VIP 0) Bitunix account pays <b>{pct(U_MAKER)} maker</b> and <b>{pct(U_TAKER)} taker</b> on perpetual futures. The fee is worked out on the full position value, not on your margin, and it is charged each time an order fills: once when you open, once when you close.</p>
<p>In dollars, a {s13(pos13)} position opened with a market order costs {s13(one_taker13)} in fees on the way in, and the same again on the way out. Through {config['brand']}, {ru}% of the futures fees you pay comes back in USDT every Monday, which brings the effective taker rate down to <b>{pct(net(U_TAKER, ru))}</b> and the maker rate to {pct(net(U_MAKER, ru))}.</p>
<p class="src">Source: <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix: Bitunix Fees 2026, Spot, Futures and VIP Rates</a> (page dated 7 Sep 2026), checked 26 Nov 2026. The rate shown in your own order panel always takes precedence over this page.</p>

<h2>How Bitunix works out the fee</h2>
<p>Bitunix publishes the formula plainly: <b>trading fee = trading amount × fee rate</b>. The trading amount is the notional value of the order, meaning margin times leverage. That is why leverage matters so much for costs. If you post {s13(1000)} of margin at 10×, you are trading a {s13(pos13)} position, and the fee is charged on the {s13(pos13)}.</p>
<p>Whether you pay the maker or the taker rate depends on how the order fills, not on whether you are buying or selling:</p>
<ul>
  <li><b>Taker ({pct(U_TAKER)})</b>: market orders, stop orders that trigger as market orders, and limit orders priced through the market so they fill on arrival.</li>
  <li><b>Maker ({pct(U_MAKER)})</b>: a limit order that rests on the order book until someone else trades against it.</li>
</ul>
<p>The maker rate is a third of the taker rate here, which is a wider gap than on some other venues. If you can be patient with entries and take-profits, limit orders do most of the saving. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> covers the edge cases, such as post-only orders and partial fills.</p>

<h2>What a month of trading costs</h2>
<p>Here is one trader with a {s13(pos13)} position, opened and closed {n13} times in a month, under three order habits. The last column is what remains after the weekly {ru}% rebate is paid back.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Per round trip</th><th>Month ({n13} trips)</th><th>After {ru}% rebate</th></tr></thead>
  <tbody>{rows13}</tbody>
</table></div>
<p class="src">Arithmetic on the VIP 0 rates above. Funding, slippage and VIP discounts not included. This illustrates costs only and is not a forecast of anyone's trading results.</p>
<p>The habit matters more than anything else on this page. Going from market orders on both legs to limit orders on both legs cuts the bill by two thirds, before any rebate. The rebate then takes a further {ru}% off whatever you did pay. Try your own size and trade count in the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>VIP tiers, and the one most people miss</h2>
<p>Bitunix runs a VIP programme with lower futures rates as you move up. The first four tiers, from the same Bitunix fee page:</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Tier</th><th>Futures maker</th><th>Futures taker</th></tr></thead>
  <tbody>{viprows13}</tbody>
</table></div>
<p class="src">From <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix's fee page</a> (dated 7 Sep 2026), checked 26 Nov 2026. Higher tiers go lower still; see the page for the full table.</p>
<p>According to that page, a tier is reached by meeting <b>any one</b> of three conditions: 30-day spot volume, 30-day futures volume, or account balance. For VIP 1, those are 100,000 USDT of spot volume, 1,000,000 USDT of futures volume, or a 1,000 USDT balance. The balance route is the one smaller traders tend to overlook, because it does not depend on trading more. Check the current requirements on Bitunix's VIP page before relying on it, as programmes change.</p>
<p>A note on how this interacts with a rebate: our rebate is a share of the fees you actually pay. If your VIP rate drops, you pay less, and the rebate in dollars is smaller too, but your total cost is still lower. The two do not cancel each other out.</p>

<h2>Funding is separate from trading fees</h2>
<p>Funding is the payment between long and short holders that keeps a perpetual contract's price close to spot. Bitunix's guide to its futures page says it is typically settled every 8 hours, at 00:00, 08:00 and 16:00 UTC+8 (16:00, 00:00 and 08:00 UTC), and that some low-liquidity pairs may settle every hour. When the rate is positive, longs pay shorts; when it is negative, shorts pay longs.</p>
<p>It is calculated on position value, the same way as trading fees. Bitunix's own example: a 10,000 USDT position at a 0.0074% rate pays or receives 0.74 USDT at settlement. Only positions open at the settlement moment are affected.</p>
<p>Funding does not go to Bitunix as a fee, so no rebate applies to it, ours or anyone else's. If you hold positions for days, it can add up to more than your trading fees, in either direction. Our <a href="how-funding-fees-work.html">funding fees guide</a> explains why the rate moves.</p>
<p class="src">Source: <a href="{U_TERMS}" target="_blank" rel="noopener">Bitunix Academy: the terms on Bitunix's futures trading page</a> (page dated 22 Sep 2026), checked 26 Nov 2026.</p>

<h2>How Bitunix compares</h2>
<p>At VIP 0, Bitunix's {pct(U_MAKER)} / {pct(U_TAKER)} is the same headline rate as a standard Bitget account and one basis point above BingX on the taker side. Headline rates are close across most large venues, so the rebate share often decides the cost you are left with. At {ru}%, Bitunix's effective taker rate of {pct(net(U_TAKER, ru))} is among the lowest on our list. The <a href="../index.html#venues">exchange ranking</a> sorts every venue by the fee left after the rebate, and our guides to <a href="bitget-futures-fees.html">Bitget</a> and <a href="bingx-futures-fees.html">BingX</a> fees go into each in detail.</p>
<p>Fees are one factor. Whether the exchange serves your country, the pairs and order types you need, and how comfortable you are with the platform matter more.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p><a href="{sign_u}" target="_blank" rel="sponsored nofollow noopener">Sign up to Bitunix ({ru}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account; an existing account cannot be added later.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication and complete identity verification if Bitunix asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>In Bitunix, open your profile. Your UID is the account number shown there.</p></div></li>
  <li><div><b>Send "Bitunix + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">More on the account and rebate: <a href="../exchanges/bitunix.html">Bitunix referral page</a> · <a href="how-fee-rebates-work.html">How futures fee rebates work</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces your costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Bitunix decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from Bitunix and shares part of it with you as the rebate.</p>
</div>
"""
    faqs13 = [
        ("What are Bitunix futures fees?",
         f"A standard (VIP 0) account pays {pct(U_MAKER)} maker and {pct(U_TAKER)} taker on perpetual futures, charged on the full position value when an order fills, so once to open and once to close. A {s13(pos13)} market order costs {s13(one_taker13)}. Rates from Bitunix's own fee page, checked 26 November 2026; your order panel always shows the rate that applies to you."),
        ("What does Bitunix cost after a rebate?",
         f"Through {config['brand']}, {ru}% of your Bitunix futures fees comes back in USDT every Monday, which makes the effective taker rate {pct(net(U_TAKER, ru))} and maker {pct(net(U_MAKER, ru))}. You pay the normal fee when you trade and the rebate is paid afterwards. It only works on a new account opened through our link."),
        ("How often is Bitunix funding charged?",
         "Typically every 8 hours, at 00:00, 08:00 and 16:00 UTC+8, according to Bitunix's guide to its futures page; some low-liquidity pairs may settle hourly. Funding is paid between long and short holders, not to Bitunix, so no rebate applies to it. Check the live rate on the contract page before holding through settlement."),
    ]
    out.append(dict(
        slug="bitunix-futures-fees",
        venue=xu,
        title=f"Bitunix Futures Fees 2026: Maker, Taker, VIP & a {ru}% Rebate | {config['brand']}",
        h1="Bitunix futures fees, <em>worked out in dollars.</em>",
        crumb="Bitunix futures fees",
        desc=(f"Bitunix futures fees are {pct(U_MAKER)} maker / {pct(U_TAKER)} taker at VIP 0. What a trade and a month cost, "
              f"the VIP tiers, funding, and how a {ru}% rebate cuts taker to {pct(net(U_TAKER, ru))}."),
        lede=(f"{pct(U_MAKER)} maker and {pct(U_TAKER)} taker on a standard account, charged on the whole position, twice per trade. "
              f"Here is what that means in a month, the VIP tier most people miss, and how to get {ru}% of it back."),
        published="2026-11-26", modified="2026-11-26", checked="26 Nov 2026",
        keyword="bitunix fees",
        body=body13, faqs=faqs13, signup=sign_u,
        side_big=pct(net(U_TAKER, ru)), side_label=f"Bitunix taker you effectively pay after the {ru}% rebate (standard {pct(U_TAKER)})",
    ))

    # ---- Gate futures fees (2026-11-26 오후, 서이오) ----------------------------------------------------
    # Verified 2026-11-26 on Gate's own pages:
    #  G_FEES (Gate Learn "Gate.com Fees Explained", last updated 2026-11-04): "At VIP0, the Perpetual Futures maker fee is 0.020%
    #    and the taker fee is 0.050%"; fees charged when positions are opened, closed or reduced, cancelled/unfilled orders no fee;
    #    funding settled every 8 hours; example 0.5 BTC x $120,000 = $60,000 -> taker $30 / maker $12; fees can be paid in GT.
    #  G_CALC (Gate Help Center "Futures Trading Fee Calculation", dated 2022-04-11): Trading Fee = Position Value x rate,
    #    "regardless of leverage", deducted from the position margin.
    #  G_VIP (Gate Learn "Gate VIP Trading Fees Discounts Explained", last updated 2026-11-04): tiers set by assets,
    #    14-day average GT holding and 30-day volume; VIP 1 thresholds 2,000 USD / 50 GT / 60,000 USD. (Whether one or all is
    #    needed is not stated -> text does not say "any one".) Futures VIP table is an image -> no VIP futures rates used.
    #  G_TRADFI (Gate announcement 101365, 2026-08-26): from 1 Sep 2026 USDT-M TradFi perps (stocks, metals, indices, forex,
    #    commodities) get a separate fee schedule; VIP 0 there is also 0.0200% / 0.0500%.
    #  G_FUND (Gate Help Center "Futures Funding Rate and Funding Fee Overview"): 8-hour contracts settle 00:00/08:00/16:00 UTC,
    #    4-hour contracts every 4 hours; positive = longs pay shorts; exchange charges no fee; fee = position value x rate;
    #    example 95,000 USDT x 0.02% = 19 USDT; interval can switch to 1 hour when the rate hits its limit.
    #  G_UID (Gate Help Center "How to Find my Gate UID", dated 2025-03-13): web = avatar top right, UID in first row of
    #    'Personal Information Overview'; app = avatar top left -> tap the top -> 'User Center'.
    G_FEES = "https://www.gate.com/learn/articles/gatecom-fees-explained"
    G_CALC = "https://www.gate.com/help/futures/futures_logic/22079"
    G_VIP = "https://www.gate.com/learn/articles/gate-vip-trading-fees-discounts-explained"
    G_TRADFI = "https://www.gate.com/announcements/article/101365"
    G_FUND = "https://www.gate.com/help/futures/futures-logic/27569/funding-rate-and-funding"
    G_UID = "https://www.gate.com/help/guide/functional_guidelines/43847"
    G_MAKER, G_TAKER = 0.02, 0.05
    xg = V["gate"]
    assert (xg["maker"], xg["taker"]) == (G_MAKER, G_TAKER), "Gate fee in VENUES no longer matches the verified guide numbers"
    rg = xg["rebate"]
    sign_g = link(xg, "guide-gate-fees")
    def s14(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos14, n14 = 10000, 20
    habits14 = [("Market in, market out", G_TAKER * 2), ("Limit in, market out", G_MAKER + G_TAKER), ("Limit in, limit out", G_MAKER * 2)]
    rows14 = "".join(
        f"<tr><td>{h}</td><td>{s14(pos14 * rt / 100)}</td><td>{s14(pos14 * rt / 100 * n14)}</td><td>{s14(pos14 * rt / 100 * n14 * (1 - rg / 100))}</td></tr>"
        for h, rt in habits14)
    one_taker14 = pos14 * G_TAKER / 100
    body14 = f"""
<h2>The short version</h2>
<p>At VIP 0, the level every new account starts on, Gate charges <b>{pct(G_MAKER)} maker</b> and <b>{pct(G_TAKER)} taker</b> on USDT-margined perpetual futures. The fee is taken on the full position value each time you open, reduce or close a position. An order you cancel, or one that never fills, costs nothing.</p>
<p>Put into dollars, a {s14(pos14)} position opened with a market order costs {s14(one_taker14)} going in and the same coming out. Through {config['brand']}, {rg}% of the futures fees you pay is returned in USDT every Monday, so the taker rate you end up paying is <b>{pct(net(G_TAKER, rg))}</b> and the maker rate {pct(net(G_MAKER, rg))}.</p>
<p class="src">Source: <a href="{G_FEES}" target="_blank" rel="noopener">Gate Learn: Gate.com Fees Explained</a> (last updated 4 Nov 2026), checked 26 Nov 2026. The rate in your own order panel is the one that applies to you.</p>

<h2>How Gate calculates a futures fee</h2>
<p>Gate's help centre gives the formula as <b>trading fee = position value × fee rate</b>, and adds that it applies regardless of leverage. The fee comes out of your position margin. So if you put up {s14(1000)} and trade at 10×, the fee is worked out on a {s14(pos14)} position, not on the {s14(1000)} you deposited. Higher leverage does not change the rate, but it does make every percentage point of fee bite harder against the margin you actually have at risk.</p>
<p>Gate's own worked example uses a 0.5 BTC position at $120,000, a position value of $60,000. At the VIP 0 taker rate that is $30 in fees; as a maker, $12. Which rate you pay depends only on how the order fills:</p>
<ul>
  <li><b>Taker ({pct(G_TAKER)})</b>: market orders, and limit orders priced so they match immediately against resting orders.</li>
  <li><b>Maker ({pct(G_MAKER)})</b>: limit orders that sit on the book and are filled later by someone else.</li>
</ul>
<p class="src">Sources: <a href="{G_CALC}" target="_blank" rel="noopener">Gate Help Center: Futures Trading Fee Calculation</a> and the fees article above, checked 26 Nov 2026. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> covers post-only orders and partial fills.</p>

<h2>What a month of trading costs</h2>
<p>Take one trader running a {s14(pos14)} position, opened and closed {n14} times in a month. Here is the bill under three order habits, and what is left after the weekly {rg}% rebate:</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Per round trip</th><th>Month ({n14} trips)</th><th>After {rg}% rebate</th></tr></thead>
  <tbody>{rows14}</tbody>
</table></div>
<p class="src">Arithmetic on the VIP 0 rates above. Funding, slippage, GT and VIP discounts not included. It shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>The gap between the top and bottom rows is bigger than the rebate itself. Switching both legs from market to limit orders cuts the monthly bill from {s14(pos14 * G_TAKER * 2 / 100 * n14)} to {s14(pos14 * G_MAKER * 2 / 100 * n14)}, before anything is paid back. Limit orders are not always practical, especially for stop-losses, but for entries and planned take-profits they are the cheapest habit to build. Run your own numbers in the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>VIP tiers and paying fees in GT</h2>
<p>Gate's VIP programme lowers fees as an account grows. Its VIP explainer measures each tier against three yardsticks: total assets, the 14-day average of GT (Gate's own token) held, and 30-day trading volume. For VIP 1 it lists 2,000 USD of assets, 50 GT, or 60,000 USD of 30-day volume. We have not reproduced the futures rates for each tier because Gate publishes that table as an image; check the live table on Gate's fee page before you plan around a tier.</p>
<p>The same fees article notes that fees can be paid in GT and that GT rates are often lower than the standard rate at the same tier. Whether that is worth it depends on whether you want to hold GT at all, since its price moves like any other token.</p>
<p>Two smaller points worth knowing. Since 1 September 2026, Gate's TradFi perpetuals (contracts on stocks, metals, indices, forex and commodities) have their own fee schedule; at VIP 0 it is the same {pct(G_MAKER)} / {pct(G_TAKER)}. And a rebate interacts with VIP in a simple way: our {rg}% is a share of the fee you actually pay, so a lower VIP rate means a smaller rebate in dollars but a lower total cost.</p>
<p class="src">Sources: <a href="{G_VIP}" target="_blank" rel="noopener">Gate Learn: Gate VIP Trading Fees Discounts Explained</a> (last updated 4 Nov 2026) and <a href="{G_TRADFI}" target="_blank" rel="noopener">Gate: USDT-M Perpetual Futures Fee Updates</a> (26 Aug 2026), checked 26 Nov 2026.</p>

<h2>Funding is a separate cost</h2>
<p>Funding is the payment between long and short holders that keeps a perpetual contract near the spot price. On Gate, most contracts settle every 8 hours, at 00:00, 08:00 and 16:00 UTC; some settle every 4 hours, and the contract information page shows which. When the rate is positive, longs pay shorts; when it is negative, shorts pay longs. Gate's help centre is explicit that the exchange takes no cut.</p>
<p>The calculation mirrors the trading fee: <b>funding fee = position value × funding rate</b>. Gate's example is a 95,000 USDT long at a 0.02% rate, which pays 19 USDT for that interval. If a rate hits its upper or lower limit at settlement, Gate can switch that market to hourly settlement, so funding can run faster in a crowded trade.</p>
<p>Because funding is not a fee to Gate, no rebate covers it. For trades held over several days it can outweigh the trading fee in either direction. Our <a href="how-funding-fees-work.html">funding fees guide</a> explains why the rate moves.</p>
<p class="src">Source: <a href="{G_FUND}" target="_blank" rel="noopener">Gate Help Center: Futures Funding Rate and Funding Fee Overview</a>, checked 26 Nov 2026.</p>

<h2>How Gate compares</h2>
<p>Gate's VIP 0 rate of {pct(G_MAKER)} / {pct(G_TAKER)} matches OKX's Lv1 and BingX's standard rate, and is one basis point cheaper on the taker side than a standard Bitget or Bitunix account. With headline rates this close, the share of fees you get back usually decides the real cost. At {rg}%, Gate's effective taker rate of {pct(net(G_TAKER, rg))} sits among the lower rates on our list. The <a href="../index.html#venues">exchange ranking</a> sorts every venue by the fee left after the rebate, and our guides to <a href="okx-futures-fees.html">OKX</a> and <a href="bingx-futures-fees.html">BingX</a> fees cover the two with the same headline rate.</p>
<p>Fees are only one input. Whether Gate serves your country, whether it lists the pairs you trade, and how you feel about the platform should come first.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p><a href="{sign_g}" target="_blank" rel="sponsored nofollow noopener">Sign up to Gate ({rg}% back)</a>. The referral rides on the link, so there is nothing to type. It only works for a new account; an existing one cannot be linked afterwards.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication and complete identity verification if Gate requires it where you live.</p></div></li>
  <li><div><b>Find your UID</b><p>On the website, click the avatar in the top right; the UID is the first line under Personal Information Overview. In the app, tap the avatar in the top left, then the top of your profile, and the UID is on the User Center page (<a href="{G_UID}" target="_blank" rel="noopener">Gate's guide</a>).</p></div></li>
  <li><div><b>Send "Gate + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key; we will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the following week.</p></div></li>
</ol>
<p class="src">More on the account and rebate: <a href="../exchanges/gate.html">Gate referral page</a> · <a href="how-fee-rebates-work.html">How futures fee rebates work</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose money fast and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not turn a losing strategy into a winning one, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Gate decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from Gate and shares part of it with you as the rebate.</p>
</div>
"""
    faqs14 = [
        ("What are Gate futures fees?",
         f"At VIP 0, Gate charges {pct(G_MAKER)} maker and {pct(G_TAKER)} taker on USDT-margined perpetual futures, on the full position value each time you open, reduce or close. Cancelled or unfilled orders cost nothing. A {s14(pos14)} market order costs {s14(one_taker14)}. Rates from Gate's own fees article, checked 26 November 2026."),
        ("What does Gate cost after a rebate?",
         f"Through {config['brand']}, {rg}% of your Gate futures trading fees is paid back in USDT every Monday, which brings the effective taker rate to {pct(net(G_TAKER, rg))} and maker to {pct(net(G_MAKER, rg))}. You pay the normal fee when you trade and the rebate follows. It only applies to a new account opened through our link."),
        ("When is Gate funding charged?",
         "Most Gate perpetuals settle funding every 8 hours, at 00:00, 08:00 and 16:00 UTC; some settle every 4 hours, and a market can move to hourly settlement if its rate hits the limit. Funding passes between longs and shorts and Gate takes no fee on it, so no rebate applies."),
    ]
    out.append(dict(
        slug="gate-futures-fees",
        venue=xg,
        title=f"Gate Futures Fees 2026: Maker, Taker, VIP, Funding & a {rg}% Rebate | {config['brand']}",
        h1="Gate futures fees, <em>in plain dollars.</em>",
        crumb="Gate futures fees",
        desc=(f"Gate futures fees are {pct(G_MAKER)} maker / {pct(G_TAKER)} taker at VIP 0. What a trade and a month cost, "
              f"VIP and GT discounts, funding times, and how a {rg}% rebate cuts taker to {pct(net(G_TAKER, rg))}."),
        lede=(f"{pct(G_MAKER)} maker and {pct(G_TAKER)} taker for a new account, charged on the whole position when you open and close. "
              f"Here is what that adds up to over a month, where VIP and GT fit in, and how to get {rg}% back."),
        published="2026-11-26", modified="2026-11-26", checked="26 Nov 2026",
        keyword="gate futures fees",
        body=body14, faqs=faqs14, signup=sign_g,
        side_big=pct(net(G_TAKER, rg)), side_label=f"Gate taker you effectively pay after the {rg}% rebate (VIP 0 {pct(G_TAKER)})",
    ))

    # ---- BingX UID (2026-11-27, 서이오) ------------------------------------------------------------------
    # Target query: "bingx uid". No new fee numbers — reuses the BingX block above (fee schedule checked 2026-11-25).
    # UID steps re-read 2026-11-27 on BingX's own tutorial (articles/11257209092367, dated 2023-08-29):
    #  web = log in, hover the profile icon top right, UID in the dropdown, copy icon on the right;
    #  app = log in, tap the 'Profile' icon upper left, UID beside the avatar, copy icon on the right.
    xu = V["bingx"]
    assert (xu["maker"], xu["taker"]) == (B_MAKER, B_TAKER), "BingX fee in VENUES no longer matches the verified guide numbers"
    r15 = xu["rebate"]
    sign15 = link(xu, "guide-bingx-uid")
    def s15(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    size15, trips15 = 8000, 25
    habits15 = [("Market in, market out", B_TAKER * 2), ("Limit in, market out", B_MAKER + B_TAKER), ("Limit in, limit out", B_MAKER * 2)]
    rows15 = "".join(
        f"<tr><td>{h}</td><td>{s15(size15 * rt / 100)}</td><td>{s15(size15 * rt / 100 * trips15)}</td>"
        f"<td>+{s15(size15 * rt / 100 * trips15 * r15 / 100)}</td><td>{s15(size15 * rt / 100 * trips15 * (1 - r15 / 100))}</td></tr>"
        for h, rt in habits15)
    mid15 = size15 * (B_MAKER + B_TAKER) / 100 * trips15
    body15 = f"""
<h2>The short version</h2>
<p>Your BingX UID is the user ID number that identifies your account. On the BingX website, log in and move your cursor over the <b>profile icon in the top-right corner</b>; the UID is shown in the dropdown, with a copy icon to its right. In the BingX app, tap the <b>Profile icon in the upper-left corner</b>; the UID sits right beside your avatar, again with a copy icon on the right.</p>
<p>That is the whole lookup, and it takes under a minute. The rest of this page covers the questions people usually have when a fee-rebate service asks for that number: why it is needed, what is safe to send with it, why an older account does not qualify, and what the rebate is actually worth at BingX's published futures rates.</p>
<p class="src">Source: <a href="{B_UID}" target="_blank" rel="noopener">BingX Tutorial: How to Find My UID?</a> (BingX support centre), checked 27 Nov 2026. BingX updates its interface from time to time, so if an icon has moved on your version, that article is the reference.</p>

<h2>How to find your BingX UID on the website</h2>
<ol class="gd-steps">
  <li><div><b>Log in on the BingX website</b><p>Use the account you actually trade futures on. If you have more than one, check which one you are in before copying anything.</p></div></li>
  <li><div><b>Hover over the profile icon at the top right</b><p>A dropdown menu opens. Your UID is listed there.</p></div></li>
  <li><div><b>Click the copy icon next to it</b><p>It sits to the right of the number. Copying is safer than retyping a long ID by hand.</p></div></li>
</ol>

<h2>How to find your BingX UID in the app</h2>
<ol class="gd-steps">
  <li><div><b>Open the BingX app and log in</b><p>Same rule as on the web: make sure it is the account you want the rebate on.</p></div></li>
  <li><div><b>Tap the Profile icon in the upper-left corner</b><p>This opens your account page.</p></div></li>
  <li><div><b>Copy the number beside your avatar</b><p>Tap the copy icon on the right of the UID, then paste it into a note to check it.</p></div></li>
</ol>
<p style="margin-top:20px">Read the pasted number once against the screen before you send it. A single wrong digit points to someone else's account, and a rebate cannot be matched to your trades until the number is right.</p>

<h2>Why a rebate service needs your UID</h2>
<p>When someone opens a BingX account through a referral link, BingX records the new account under the referrer and shares part of the trading fees that account goes on to pay. A rebate service such as {config['brand']} hands a slice of that share back to the trader. The UID is what connects the two sides: it lets us find your account in the referral report and work out how much of last week's fees to send back. Our guide to <a href="how-fee-rebates-work.html">how fee rebates work</a> explains where the money comes from in more detail.</p>
<p>This is also why the most common question has a disappointing answer. The referral is fixed at the moment the account is created. A BingX account you opened earlier, without our link, is not in our referral report, so sending its UID will not start a rebate. The rebate on this page is for a <b>new</b> BingX account opened through the sign-up button here.</p>

<h2>What is safe to send, and what never is</h2>
<p>A UID tells someone which account you mean. It does not let them into it. Logging in, placing trades and withdrawing all need your password, your two-factor codes or an API key. Sharing a UID to claim a rebate or to get help from support is routine; everything else stays with you.</p>
<ul>
  <li><b>Send:</b> the exchange name and the number, for example "BingX 1234567890" with your own UID in place of the example.</li>
  <li><b>Never send:</b> passwords, 2FA or email verification codes, API keys, seed phrases, or screenshots that show any of them.</li>
  <li><b>Be wary of:</b> anyone who contacts you first, or who asks for your UID together with anything else. We only reply to conversations you start, and we never ask for login details.</li>
</ul>

<h2>What the rebate is worth on BingX</h2>
<p>BingX's fee schedule lists <b>{pct(B_MAKER)} for maker orders</b> and <b>{pct(B_TAKER)} for taker orders</b> on perpetual futures for standard accounts, with a discount for VIP users. The fee is charged on the full position value, not on your margin, once when you open and again when you close. A {s15(1600)} margin at 5× leverage is an {s15(size15)} position, and the fee is worked out on the {s15(size15)}.</p>
<p>Here is one trader who opens and closes that {s15(size15)} position {trips15} times in a month, under three order habits, and what comes back through {config['brand']}'s {r15}% rebate on BingX.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Per round trip</th><th>Fees for {trips15}</th><th>Rebate {r15}%</th><th>Net cost</th></tr></thead>
  <tbody>{rows15}</tbody>
</table></div>
<p class="src">BingX standard perpetual futures rates {pct(B_MAKER)} / {pct(B_TAKER)} from <a href="{B_FEE}" target="_blank" rel="noopener">BingX: Perpetual Futures | Fee Schedule</a>, checked 25 Nov 2026. Funding and VIP discounts not included. The table is arithmetic on those two rates, not a forecast of anyone's trading. The rate on your logged-in account always applies.</p>
<p>Most people trade like the middle row: patient on the way in, a market order or a triggered stop on the way out. On that habit, {s15(mid15)} of monthly fees returns {s15(mid15 * r15 / 100)}. In rate terms the rebate brings the taker fee you effectively pay from {pct(B_TAKER)} to <b>{pct(net(B_TAKER, r15))}</b>, and the maker fee from {pct(B_MAKER)} to {pct(net(B_MAKER, r15))}. You still pay BingX's normal fee when you trade; the rebate arrives afterwards, in USDT, every Monday.</p>
<p>One cost the rebate does not touch is funding. BingX settles it at 00:00, 08:00 and 16:00 UTC+8 on positions open at that moment, and it passes between long and short holders rather than going to BingX as a fee, so there is nothing to share back. For the full fee picture, read <a href="bingx-futures-fees.html">BingX futures fees explained</a>; to weigh BingX against another venue, see <a href="bingx-vs-bitget-futures-fees.html">BingX vs Bitget futures fees</a> or try your own numbers in the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the {r15}% rebate on BingX</h2>
<ol class="gd-steps">
  <li><div><b>Open a new BingX account through our link</b><p><a href="{sign15}" target="_blank" rel="sponsored nofollow noopener">Sign up to BingX ({r15}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if BingX asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>Website: hover over the profile icon at the top right and use the copy icon in the dropdown. App: tap the Profile icon at the upper left and copy the number beside your avatar.</p></div></li>
  <li><div><b>Send "BingX + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your BingX futures fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p style="margin-top:20px">Still choosing an exchange? The <a href="../index.html#venues">exchange ranking</a> sorts every venue we list by the taker fee left after the rebate. If you use OKX or Bitget instead, the same lookup is covered in <a href="okx-uid.html">how to find your OKX UID</a> and <a href="bitget-uid.html">how to find your Bitget UID</a>. For the account itself, see our <a href="../exchanges/bingx.html">BingX referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A fee rebate lowers your costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">BingX decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from BingX and shares part of it with you as the rebate.</p>
</div>
"""
    faqs15 = [
        ("Where do I find my BingX UID?",
         "On the BingX website, log in and hover over the profile icon in the top-right corner; the UID is in the dropdown with a copy icon beside it. In the app, tap the Profile icon in the upper-left corner; the UID is next to your avatar. These steps are from BingX's own tutorial, checked 27 November 2026."),
        ("Is it safe to share my BingX UID?",
         "A UID only identifies your account; on its own it does not let anyone log in, trade or withdraw. Sharing it to claim a rebate or get support is normal. Never share your password, 2FA or email codes, API keys or seed phrase with anyone, including a rebate service."),
        ("Can I get a rebate on a BingX account I already have?",
         f"Not through {config['brand']}. The referral is attached when an account is created, so the rebate only works for a new BingX account opened through our link. On that account, {r15}% of the futures fees you pay comes back in USDT every Monday."),
    ]
    out.append(dict(
        slug="bingx-uid",
        venue=xu,
        title=f"How to Find Your BingX UID (App & Web) and Claim a {r15}% Fee Rebate | {config['brand']}",
        h1="Your BingX UID: <em>where it is, and what it gets you.</em>",
        crumb="Find your BingX UID",
        desc=(f"Find your BingX UID on the website or in the app in under a minute, what is safe to send with it, "
              f"and how it gets {r15}% of your BingX futures fees back every week."),
        lede=("Website: hover over the profile icon at the top right. App: tap Profile at the upper left, next to your avatar. "
              f"Here is why a rebate service needs the number, what never to send with it, and what {r15}% back is worth."),
        published="2026-11-27", modified="2026-11-27", checked="25 Nov 2026",
        keyword="bingx uid",
        body=body15, faqs=faqs15, signup=sign15,
        side_big=pct(net(B_TAKER, r15)), side_label=f"BingX taker you effectively pay after the {r15}% rebate (standard {pct(B_TAKER)})",
    ))


    # ---- BTCC futures fees (2026-11-29, 서이오) ----------------------------------------------------------
    # Target query: "btcc futures fees" / "btcc fees". Fee rows read 2026-11-29 on BTCC's own VIP page
    # (btcc.com/en-US/fees, 'Fee rates' tab, USDT values; levels refresh daily 17:00 UTC):
    #  V0 0 / 0 / 0            futures taker 0.055% maker 0.03%   spot 0.3% / 0.2%
    #  V1 200 assets OR 500,000 futures OR 100,000 spot (30d)      futures 0.05% / 0.025%
    #  V2 15,000 OR 7,500,000 OR 700,000                           futures 0.045% / 0.022%
    #  V7 3,000,000 OR 1,000,000,000 OR 60,000,000                 futures 0.015% / 0.01%
    # Fee on full position value, funding every 8 hours: BTCC Academy articles (2026-07-23, 2026-06-03).
    # NOTE: VENUES btcc maker/taker (0.025/0.045) is not used here — it does not match the V0 row (logged in ops).
    xc = V["btcc"]
    rc = xc["rebate"]
    sign16 = link(xc, "guide-btcc-fees")
    C_FEE = "https://www.btcc.com/en-US/fees"
    C_ACAD = "https://www.btcc.com/en-US/academy/btcc-guide/binance-vs-btcc-fee-comparison"
    C_ACAD2 = "https://www.btcc.com/en-US/academy/btcc-guide/about-btcc-fees-guide"
    C_TIERS = [("VIP 0", "0", "0", 0.055, 0.03), ("VIP 1", "200", "500,000", 0.05, 0.025), ("VIP 2", "15,000", "7,500,000", 0.045, 0.022)]
    C0_T, C0_M = 0.055, 0.03
    def s16(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos16, trips16 = 5000, 20
    tier_rows16 = "".join(f"<tr><td>{lv}</td><td>{a}</td><td>{fv}</td><td>{pct(m)}</td><td>{pct(t)}</td></tr>" for lv, a, fv, t, m in C_TIERS)
    cost_rows16 = "".join(
        f"<tr><td>{lv}</td><td>{s16(pos16 * (m + t) / 100)}</td><td>{s16(pos16 * (m + t) / 100 * trips16)}</td>"
        f"<td>+{s16(pos16 * (m + t) / 100 * trips16 * rc / 100)}</td><td>{s16(pos16 * (m + t) / 100 * trips16 * (1 - rc / 100))}</td></tr>"
        for lv, a, fv, t, m in C_TIERS)
    t1_16, m1_16 = pos16 * C0_T / 100, pos16 * C0_M / 100
    mo0_16 = pos16 * (C0_T + C0_M) / 100 * trips16
    vol16 = pos16 * 2 * trips16
    body16 = f"""
<h2>The short version</h2>
<p>A brand-new BTCC account sits at <b>VIP 0</b>, where USDT-margined perpetual futures cost <b>{pct(C0_M)} for maker orders and {pct(C0_T)} for taker orders</b>. The first step down is cheap to reach: BTCC moves an account to VIP 1, at {pct(0.025)} maker and {pct(0.05)} taker, once its estimated total value is 200 USDT, or once it has traded 500,000 USDT of futures in the last 30 days. Those are the rows on BTCC's own VIP fee table, which we read on 29 November 2026.</p>
<p>This guide turns those percentages into dollars: what one trade costs, what a normal month costs at the first three VIP levels, where funding fits, and how much of the bill comes back through {config['brand']}'s {rc}% rebate on BTCC.</p>
<p class="src">Source: <a href="{C_FEE}" target="_blank" rel="noopener">BTCC VIP requirements and fee rates</a> (btcc.com, "Fee rates" tab), checked 29 Nov 2026. BTCC says VIP levels and fee rates are updated and take effect at 17:00 UTC every day, so the rate on your logged-in account is the one that applies.</p>

<h2>BTCC futures fee tiers that matter for most traders</h2>
<p>BTCC's table runs from VIP 0 to VIP 7. A level is reached by meeting <b>any one</b> of three conditions: account value, 30-day futures volume or 30-day spot volume. The first three levels are the ones a retail trader is realistically choosing between.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Level</th><th>Account value (USDT)</th><th>or 30-day futures volume</th><th>Maker</th><th>Taker</th></tr></thead>
  <tbody>{tier_rows16}</tbody>
</table></div>
<p class="src">From <a href="{C_FEE}" target="_blank" rel="noopener">BTCC's VIP page</a>, checked 29 Nov 2026. The 30-day spot-volume route (100,000 USDT for VIP 1, 700,000 for VIP 2) is left out for space. At the top of the table, VIP 7 lists {pct(0.01)} maker and {pct(0.015)} taker. Spot trading has its own rate of 0.2% maker and 0.3% taker at these levels.</p>
<p>The detail worth noticing is the account-value route. Plenty of traders never trade half a million dollars a month, but many keep 200 USDT or more on the exchange. If you do, BTCC's own rules put you at VIP 1 rather than VIP 0, and the taker rate drops from {pct(C0_T)} to {pct(0.05)}. Rate lists on comparison sites, our own exchange ranking included, do not always show the same tier, so treat BTCC's table as the reference.</p>

<h2>How the fee is calculated</h2>
<p>BTCC charges futures fees on the full position value, not on the margin you post. Its own academy puts it plainly: a $10,000 BTC position opened at 20x may need only $500 of collateral, but the trading fee is still worked out on the whole $10,000. Leverage does not change the rate. It changes how large a position the same margin can open, which is why fees feel heavy at high leverage.</p>
<p>Take a {s16(pos16)} position, for example {s16(500)} of margin at 10x. At VIP 0 a taker fill costs {s16(pos16)} × {pct(C0_T)} = <b>{s16(t1_16)}</b>, and a maker fill costs {s16(pos16)} × {pct(C0_M)} = <b>{s16(m1_16)}</b>. You pay on each fill, once to open and once to close, so entering with a resting limit order and leaving with a market order costs {s16(t1_16 + m1_16)} for the round trip.</p>
<p class="src">Fee basis from <a href="{C_ACAD}" target="_blank" rel="noopener">BTCC Academy: Binance vs. BTCC fee comparison</a> (updated 23 Jul 2026), checked 29 Nov 2026. The dollar figures are our arithmetic on the VIP 0 rates above.</p>

<h2>What a month costs, before and after the rebate</h2>
<p>Here is one trader who opens and closes that {s16(pos16)} position {trips16} times in a month, limit order in and market order out, at each of the first three levels. That is {s16(vol16)} of futures volume, under the 500,000 threshold, so for this trader the level depends on account value.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Level</th><th>Per round trip</th><th>Fees for {trips16}</th><th>Rebate {rc}%</th><th>Net cost</th></tr></thead>
  <tbody>{cost_rows16}</tbody>
</table></div>
<p class="src">Rates from <a href="{C_FEE}" target="_blank" rel="noopener">BTCC's VIP fee table</a>, checked 29 Nov 2026. Funding is not included. This is arithmetic on published rates, not a forecast of anyone's trading.</p>
<p>At VIP 0, {s16(mo0_16)} of monthly fees returns {s16(mo0_16 * rc / 100)}. In rate terms the {rc}% rebate brings the VIP 0 taker fee you effectively pay from {pct(C0_T)} to <b>{pct(net(C0_T, rc))}</b>, and maker from {pct(C0_M)} to {pct(net(C0_M, rc))}. At VIP 1 the effective taker rate is {pct(net(0.05, rc))}. You still pay BTCC's normal fee when you trade; the rebate is paid back afterwards, in USDT, every Monday. To try your own size and trade count, use the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>Funding is a separate cost</h2>
<p>Perpetual futures also carry funding payments. BTCC describes them as a small charge that long and short positions pay each other every eight hours, and notes that the exchange does not keep them. Depending on which side of the market you are on and the sign of the rate, you either pay or receive.</p>
<p>Because funding passes from trader to trader, there is no commission on it and no rebate applies. If you hold positions across several funding times, check the current rate on the contract page before opening; for short-term trades, the trading fee is usually the bigger and more predictable line. Our explainer on <a href="how-funding-fees-work.html">how funding fees work</a> walks through the formula.</p>
<p class="src">Sources: <a href="{C_ACAD2}" target="_blank" rel="noopener">BTCC Academy: About BTCC fees</a> (updated 3 Jun 2026) and the fee comparison article above, both checked 29 Nov 2026.</p>

<h2>Ways to pay less on BTCC</h2>
<ul>
  <li><b>Check which level you are on.</b> If your account holds 200 USDT or more, BTCC's table places it at VIP 1. Levels refresh daily at 17:00 UTC.</li>
  <li><b>Make instead of take where you can.</b> At VIP 0 a resting limit order costs {pct(C0_M)} against {pct(C0_T)} for a market order. Stops and fast exits will still be taker fills, so most traders pay a mix. Our guide to <a href="maker-vs-taker-fees.html">maker vs taker fees</a> explains why.</li>
  <li><b>Read promotion terms before counting on them.</b> BTCC lists campaigns such as reduced fees on featured pairs. They cover selected markets for a limited time, so check the live terms rather than assuming every trade qualifies.</li>
  <li><b>Get part of every fee back.</b> Open a new account through a rebate partner. Through {config['brand']}, {rc}% of your BTCC futures fees is returned each week, on top of whatever VIP level you reach.</li>
</ul>

<h2>How to sign up and claim the {rc}% rebate on BTCC</h2>
<ol class="gd-steps">
  <li><div><b>Open a new BTCC account through our link</b><p><a href="{sign16}" target="_blank" rel="sponsored nofollow noopener">Sign up to BTCC ({rc}% back)</a>. The referral is attached by the link, so there is nothing to type. It only works for a new account.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if BTCC asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>Open your account profile in the BTCC app or on the website. The UID is the account number shown there.</p></div></li>
  <li><div><b>Send "BTCC + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your BTCC futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p style="margin-top:20px">Comparing venues first? The <a href="../index.html#venues">exchange ranking</a> sorts every exchange we list by the taker fee left after the rebate, and our <a href="how-fee-rebates-work.html">rebate explainer</a> shows where the money comes from. For the account itself, see the <a href="../exchanges/btcc.html">BTCC referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">BTCC decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from BTCC and shares part of it with you as the rebate.</p>
</div>
"""
    faqs16 = [
        ("What are BTCC futures fees?",
         f"On BTCC's own VIP table (checked 29 November 2026), a VIP 0 account pays {pct(C0_M)} maker and {pct(C0_T)} taker on perpetual futures. VIP 1 pays {pct(0.025)} maker and {pct(0.05)} taker, and VIP 2 pays {pct(0.022)} and {pct(0.045)}. The fee is charged on the full position value, not your margin."),
        ("How do I reach VIP 1 on BTCC?",
         "BTCC's table lists three routes, and meeting any one is enough: an estimated account value of 200 USDT, 500,000 USDT of futures volume in the last 30 days, or 100,000 USDT of spot volume in the last 30 days. Levels and rates are updated daily at 17:00 UTC."),
        ("What does BTCC cost after a rebate?",
         f"Through {config['brand']}, {rc}% of your BTCC futures trading fees is paid back in USDT every Monday. That brings the VIP 0 taker rate you effectively pay to {pct(net(C0_T, rc))} and VIP 1 to {pct(net(0.05, rc))}. Funding is not rebated, and the rebate only applies to a new account opened through our link."),
    ]
    out.append(dict(
        slug="btcc-futures-fees",
        venue=xc,
        title=f"BTCC Futures Fees 2026: VIP Maker/Taker Rates, Funding & a {rc}% Rebate | {config['brand']}",
        h1="BTCC futures fees, <em>tier by tier.</em>",
        crumb="BTCC futures fees",
        desc=(f"BTCC futures fees start at {pct(C0_M)} maker / {pct(C0_T)} taker (VIP 0) and drop to {pct(0.05)} taker at VIP 1 from 200 USDT. "
              f"Dollar examples, funding, and how a {rc}% rebate cuts taker to {pct(net(C0_T, rc))}."),
        lede=(f"{pct(C0_M)} maker and {pct(C0_T)} taker for a new account, {pct(0.05)} taker once you hold 200 USDT. "
              f"Here is what that means per trade and per month, and how to get {rc}% of it back."),
        published="2026-11-29", modified="2026-11-29", checked="29 Nov 2026",
        keyword="btcc futures fees",
        body=body16, faqs=faqs16, signup=sign16,
        side_big=pct(net(C0_T, rc)), side_label=f"BTCC VIP 0 taker you effectively pay after the {rc}% rebate (standard {pct(C0_T)})",
    ))

    # ---- BTCC vs Bitunix futures fees (2026-11-29, 서이오) ------------------------------------------------
    # Target query: "btcc vs bitunix" / "btcc vs bitunix fees". No new numbers: every rate below is the one
    # already verified on each exchange's own page and used in its single-exchange guide:
    #  BTCC  (C_FEE, checked 2026-11-29): VIP0 0.03/0.055, VIP1 0.025/0.05 (200 USDT value OR 500k futures 30d), VIP2 0.022/0.045 (15k / 7.5M)
    #  Bitunix (U_FEE, page 2026-09-07, checked 2026-11-26): VIP0 0.02/0.06, VIP1 0.02/0.05 (1,000 USDT balance OR 1M futures 30d), VIP2 0.016/0.05
    # VENUES btcc (0.025/0.045) is not used for the same reason as the BTCC guide.
    xu17 = V["bitunix"]
    ru17, rc17 = xu17["rebate"], xc["rebate"]
    sign17c = link(xc, "guide-btcc-vs-bitunix")
    sign17u = link(xu17, "guide-btcc-vs-bitunix")
    CM0, CT0, CM1, CT1 = 0.03, 0.055, 0.025, 0.05
    UM0, UT0, UM1, UT1 = 0.02, 0.06, 0.02, 0.05
    def s17(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p17(x):
        return pct(round(x, 4))
    pos17, n17 = 10000, 20
    hab17 = [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]
    def leg17(m, t, k):  # k = number of maker legs in a round trip
        return m * k + t * (2 - k)
    rows17 = ""
    for h, k in hab17:
        c, u = leg17(CM0, CT0, k), leg17(UM0, UT0, k)
        cf, uf = pos17 * c / 100 * n17, pos17 * u / 100 * n17
        rows17 += (f"<tr><td>{h}</td><td>{s17(cf)}</td><td>{s17(cf * (1 - rc17 / 100))}</td>"
                   f"<td>{s17(uf)}</td><td>{s17(uf * (1 - ru17 / 100))}</td></tr>")
    # maker share at which the two venues cost the same per fill (before and after rebate), VIP 0
    be_gross = (UT0 - CT0) / ((UT0 - UM0) - (CT0 - CM0))
    cn_t, cn_m, un_t, un_m = net(CT0, rc17), net(CM0, rc17), net(UT0, ru17), net(UM0, ru17)
    be_net = (un_t - cn_t) / ((un_t - un_m) - (cn_t - cn_m))
    tier17 = [("VIP 0", "new account", p17(CM0), p17(CT0), "new account", p17(UM0), p17(UT0)),
              ("VIP 1", "200 USDT account value, or 500,000 USDT futures volume (30 days)", p17(CM1), p17(CT1),
               "1,000 USDT balance, or 1,000,000 USDT futures volume (30 days)", p17(UM1), p17(UT1))]
    tierrows17 = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c} / {d}</td><td>{e}</td><td>{f} / {g}</td></tr>" for a, b, c, d, e, f, g in tier17)
    mo_c_mm = pos17 * leg17(CM0, CT0, 0) / 100 * n17
    mo_u_mm = pos17 * leg17(UM0, UT0, 0) / 100 * n17
    mo_c_ll = pos17 * leg17(CM0, CT0, 2) / 100 * n17
    mo_u_ll = pos17 * leg17(UM0, UT0, 2) / 100 * n17
    body17 = f"""
<h2>The short version</h2>
<p>BTCC and Bitunix are two of the higher-rebate exchanges on our list, and on paper their entry fees look almost the same. They are not the same in practice, because each one is cheap on a different side of the order book. At VIP 0, <b>BTCC charges less for taker orders</b> ({p17(CT0)} against {p17(UT0)}) and <b>Bitunix charges less for maker orders</b> ({p17(UM0)} against {p17(CM0)}).</p>
<p>So the cheaper exchange depends on how you trade. If you mostly use market orders and stops, BTCC usually costs less. If most of your fills are resting limit orders, Bitunix usually does. After {config['brand']}'s rebates ({rc17}% on BTCC, {ru17}% on Bitunix), the crossover sits at roughly <b>{be_net * 100:.0f}% maker fills</b>. Below that BTCC is cheaper, above it Bitunix is.</p>
<p class="src">Rates from <a href="{C_FEE}" target="_blank" rel="noopener">BTCC's VIP fee table</a> (checked 29 Nov 2026) and <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix: Bitunix Fees 2026</a> (page dated 7 Sep 2026, checked 26 Nov 2026). The rate in your own logged-in account always takes precedence.</p>

<h2>Entry-level fees side by side</h2>
<p>Both exchanges charge futures fees on the full position value, once when an order opens a position and once when an order closes it. Both also run VIP programmes where you qualify by meeting <b>any one</b> of several conditions, and both let you qualify on account balance alone, without trading more. The thresholds differ, though.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Level</th><th>BTCC: how to reach</th><th>BTCC maker / taker</th><th>Bitunix: how to reach</th><th>Bitunix maker / taker</th></tr></thead>
  <tbody>{tierrows17}</tbody>
</table></div>
<p class="src">BTCC: <a href="{C_FEE}" target="_blank" rel="noopener">VIP requirements and fee rates</a>, checked 29 Nov 2026 (levels refresh daily at 17:00 UTC). Bitunix: <a href="{U_FEE}" target="_blank" rel="noopener">fee and VIP page</a>, checked 26 Nov 2026. A spot-volume route exists on both and is left out here.</p>
<p>Two details stand out. First, BTCC's VIP 1 opens at a 200 USDT account value, which many traders already hold, while Bitunix asks for a 1,000 USDT balance. Second, at VIP 1 the taker rate on both is {p17(CT1)}, and the gap moves entirely to the maker side: {p17(CM1)} on BTCC against {p17(UM1)} on Bitunix. Comparison tables elsewhere, our own exchange ranking included, do not always show the same tier, so use each exchange's own table as the reference.</p>

<h2>One month of trading on each</h2>
<p>Here is the same trader on both venues at VIP 0: a {s17(pos17)} position, for example {s17(1000)} of margin at 10×, opened and closed {n17} times in a month. Three order habits, with fees before and after the {config['brand']} rebate on each exchange.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>BTCC fees</th><th>BTCC after {rc17}%</th><th>Bitunix fees</th><th>Bitunix after {ru17}%</th></tr></thead>
  <tbody>{rows17}</tbody>
</table></div>
<p class="src">Arithmetic on the VIP 0 rates above. Funding, slippage and promotions are not included. This shows costs only and is not a forecast of anyone's trading.</p>
<p>Read across a row and the pattern is clear. With market orders both ways, BTCC's bill is {s17(mo_c_mm)} against {s17(mo_u_mm)} on Bitunix, and BTCC stays cheaper after the rebate too. With limit orders both ways, it flips: {s17(mo_c_ll)} on BTCC against {s17(mo_u_ll)} on Bitunix. The middle row, limit in and market out, is where most traders actually land, and there the two end up close.</p>

<h2>Where the crossover sits</h2>
<p>Most people do not trade purely with one order type, so it helps to think in terms of the share of fills that are maker. Before any rebate, the two exchanges cost the same per fill when about {be_gross * 100:.0f}% of your fills are maker; above that, Bitunix's cheaper maker rate wins. After the rebates, the effective rates are:</p>
<ul>
  <li><b>BTCC, VIP 0, after {rc17}%:</b> {p17(cn_m)} maker, {p17(cn_t)} taker.</li>
  <li><b>Bitunix, VIP 0, after {ru17}%:</b> {p17(un_m)} maker, {p17(un_t)} taker.</li>
</ul>
<p>Because BTCC's rebate share is larger, the crossover moves up to about {be_net * 100:.0f}% maker fills. If you are honest with yourself about how often your stop-losses, breakout entries and quick exits hit the market, you will know which side of that line you are on. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders count as which, and the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a> lets you put in your own size and trade count.</p>

<h2>Funding works the same way on both</h2>
<p>Perpetual futures on both exchanges carry funding, a payment that passes between long and short holders and is not a fee to the exchange. BTCC describes it as settled every eight hours. Bitunix says it is typically settled every 8 hours, at 00:00, 08:00 and 16:00 UTC+8, with some low-liquidity pairs settling hourly. On both, the amount is your position value times the live rate, and you pay or receive depending on which side you hold and the sign of the rate.</p>
<p>Because funding does not go to the exchange, no rebate applies to it on either venue. For trades held across several settlements, the funding rate on the contract page can matter more than the gap in trading fees. Our guide to <a href="how-funding-fees-work.html">how funding fees work</a> goes through the formula.</p>
<p class="src">Funding: <a href="{C_ACAD2}" target="_blank" rel="noopener">BTCC Academy: About BTCC fees</a> (checked 29 Nov 2026) and <a href="{U_TERMS}" target="_blank" rel="noopener">Bitunix Academy: futures page terms</a> (checked 26 Nov 2026).</p>

<h2>Fees are not the only thing to compare</h2>
<p>The gap between these two exchanges is a few cents per {s17(1000)} traded. That matters if you trade often, but it should not outweigh whether the exchange serves your country, has the pairs and order types you use, and feels reliable to you. If you already trade on one of them and know the platform, a small fee difference is rarely worth moving for. Changing your order habit saves more on either venue.</p>
<p>For the full picture on each, read our <a href="btcc-futures-fees.html">BTCC futures fees guide</a> and <a href="bitunix-futures-fees.html">Bitunix futures fees guide</a>, or see every venue we list sorted by the taker fee left after the rebate in the <a href="../index.html#venues">exchange ranking</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p><a href="{sign17c}" target="_blank" rel="sponsored nofollow noopener">Sign up to BTCC ({rc17}% back)</a> or <a href="{sign17u}" target="_blank" rel="sponsored nofollow noopener">sign up to Bitunix ({ru17}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account, not one you already have.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>Open your profile in the app or on the website. The UID is the account number shown there.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "BTCC + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">More on each account: <a href="../exchanges/btcc.html">BTCC referral page</a> · <a href="../exchanges/bitunix.html">Bitunix referral page</a> · <a href="how-fee-rebates-work.html">How futures fee rebates work</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">BTCC and Bitunix each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs17 = [
        ("Is BTCC or Bitunix cheaper for futures?",
         f"It depends on your order mix. At VIP 0, BTCC charges {p17(CM0)} maker and {p17(CT0)} taker, and Bitunix charges {p17(UM0)} maker and {p17(UT0)} taker. Mostly market orders: BTCC is cheaper. Mostly resting limit orders: Bitunix is cheaper. After {config['brand']}'s rebates ({rc17}% and {ru17}%), the two cost the same at roughly {be_net * 100:.0f}% maker fills."),
        ("What balance do I need for VIP 1 on BTCC and Bitunix?",
         "On BTCC's table, VIP 1 is reached with a 200 USDT account value or 500,000 USDT of futures volume in 30 days. On Bitunix's page, it is a 1,000 USDT balance or 1,000,000 USDT of futures volume in 30 days. Meeting any one condition is enough on both. Check the live tables, as programmes change."),
        ("Can I get a rebate on both exchanges?",
         f"Yes, if you open a new account on each through our links and send each UID on Telegram. Through {config['brand']}, {rc17}% of your BTCC futures fees and {ru17}% of your Bitunix futures fees come back in USDT every Monday. Funding is not rebated, and existing accounts cannot be added."),
    ]
    out.append(dict(
        slug="btcc-vs-bitunix-futures-fees",
        venue=xc,
        title=f"BTCC vs Bitunix Futures Fees 2026: Maker, Taker, VIP & Rebates | {config['brand']}",
        h1="BTCC vs Bitunix: <em>which is cheaper depends on your orders.</em>",
        crumb="BTCC vs Bitunix fees",
        desc=(f"BTCC vs Bitunix futures fees: BTCC is cheaper for takers ({p17(CT0)} vs {p17(UT0)}), Bitunix for makers ({p17(UM0)} vs {p17(CM0)}). "
              f"Monthly dollar examples, VIP 1 thresholds and where the crossover sits after {rc17}% / {ru17}% rebates."),
        lede=(f"BTCC is cheaper when you take, Bitunix when you make. Here is the same month of trading on both, "
              f"the balance each needs for VIP 1, and the order mix where one overtakes the other."),
        published="2026-11-29", modified="2026-11-29", checked="29 Nov 2026 (BTCC) · 26 Nov 2026 (Bitunix)",
        keyword="btcc vs bitunix",
        body=body17, faqs=faqs17, signup=sign17c,
        side_big=p17(cn_t), side_label=f"BTCC VIP 0 taker you effectively pay after the {rc17}% rebate (Bitunix: {p17(un_t)})",
    ))



    # ---- Bitunix vs BingX futures fees (2026-11-30, 서이오) ------------------------------------------------
    # Target query: "bitunix vs bingx" / "bitunix vs bingx fees" (SERP 11/30: thin comparison blogs only).
    # No new numbers. Reuses only rates verified on each exchange's own pages and already used above:
    #  BingX (B_FEE, checked 2026-11-25): 0.02/0.05, funding 00/08/16 UTC+8, rate clamped -0.3%..0.3%; UID steps (B_UID, 2026-11-27).
    #  Bitunix (U_FEE dated 2026-09-07, checked 2026-11-26): VIP0 0.02/0.06, VIP1 0.02/0.05 (1,000 USDT balance OR 1M futures 30d);
    #   funding (U_TERMS): typically 8h at 00/08/16 UTC+8, some low-liquidity pairs hourly.
    #  BingX VIP thresholds not verified -> not stated. No official Bitunix UID article -> generic wording.
    xb18, xu18 = V["bingx"], V["bitunix"]
    rb18, ru18 = xb18["rebate"], xu18["rebate"]
    sign18u = link(xu18, "guide-bitunix-vs-bingx")
    sign18b = link(xb18, "guide-bitunix-vs-bingx")
    def s18(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos18, n18 = 10000, 20
    def leg18(m, t, k):  # k = maker legs in a round trip
        return m * k + t * (2 - k)
    hab18 = [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]
    rows18 = ""
    for h, k in hab18:
        u, b = pos18 * leg18(U_MAKER, U_TAKER, k) / 100 * n18, pos18 * leg18(B_MAKER, B_TAKER, k) / 100 * n18
        rows18 += (f"<tr><td>{h}</td><td>{s18(u)}</td><td>{s18(u * (1 - ru18 / 100))}</td>"
                   f"<td>{s18(b)}</td><td>{s18(b * (1 - rb18 / 100))}</td></tr>")
    un_t, un_m, bn_t, bn_m = net(U_TAKER, ru18), net(U_MAKER, ru18), net(B_TAKER, rb18), net(B_MAKER, rb18)
    u_fill_t, b_fill_t = pos18 * U_TAKER / 100, pos18 * B_TAKER / 100        # one $10k taker fill, list price
    u_fill_tn, b_fill_tn = u_fill_t * (1 - ru18 / 100), b_fill_t * (1 - rb18 / 100)
    flip18 = un_t <= bn_t  # with current rebates Bitunix's net taker is at or below BingX's
    mo_u_mm, mo_b_mm = pos18 * U_TAKER * 2 / 100 * n18, pos18 * B_TAKER * 2 / 100 * n18
    u1_t = 0.05  # Bitunix VIP 1 taker
    lead18 = (f"after the rebates, Bitunix comes out marginally cheaper on both sides: {pct(un_m)} maker and {pct(un_t)} taker, against {pct(bn_m)} and {pct(bn_t)} on BingX"
              if flip18 and un_m <= bn_m else
              f"after the rebates the effective rates are {pct(un_m)} / {pct(un_t)} on Bitunix and {pct(bn_m)} / {pct(bn_t)} on BingX")
    body18 = f"""
<h2>The short version</h2>
<p>On the published fee schedules, BingX is the cheaper of the two. Both charge <b>{pct(B_MAKER)} for maker orders</b> on perpetual futures at the standard level, but BingX charges <b>{pct(B_TAKER)} for taker orders</b> where Bitunix charges <b>{pct(U_TAKER)}</b>. If you pay list price, BingX never costs more than Bitunix, whatever your order mix.</p>
<p>The picture changes once a fee rebate is involved, because the rebate shares are not the same. Through {config['brand']}, {ru18}% of your Bitunix futures fees come back each week, and {rb18}% of your BingX fees. With those shares, {lead18}. The gap is small. What matters more is that the exchange you would have dismissed on the headline rate ends up level with, or a touch below, the other.</p>
<p class="src">Rates from <a href="{B_FEE}" target="_blank" rel="noopener">BingX: Perpetual Futures | Fee Schedule</a> (checked 25 Nov 2026) and <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix: Bitunix Fees 2026</a> (page dated 7 Sep 2026, checked 26 Nov 2026). The rate in your own logged-in account always takes precedence over this page.</p>

<h2>Standard fees side by side</h2>
<p>Both exchanges charge futures fees on the full position value, not on your margin, and both charge on every fill: once when an order opens the position and once when an order closes it. A {s18(1000)} margin at 10× is a {s18(pos18)} position, and the fee is worked out on the {s18(pos18)}.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Standard account</th><th>Maker</th><th>Taker</th><th>Taker after rebate</th></tr></thead>
  <tbody>
    <tr><td>Bitunix (VIP 0, {ru18}% back)</td><td>{pct(U_MAKER)}</td><td>{pct(U_TAKER)}</td><td>{pct(un_t)}</td></tr>
    <tr><td>BingX (standard, {rb18}% back)</td><td>{pct(B_MAKER)}</td><td>{pct(B_TAKER)}</td><td>{pct(bn_t)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for each exchange.</p>
<p>In dollars, one {s18(pos18)} taker fill costs {s18(u_fill_t)} on Bitunix and {s18(b_fill_t)} on BingX. After the weekly rebate, those become {s18(u_fill_tn)} and {s18(b_fill_tn)}. That is the whole story in one line: a dollar apart on the fee schedule, a few cents apart after the rebate.</p>

<h2>One month of trading on each</h2>
<p>Here is the same trader on both exchanges at the standard level: a {s18(pos18)} position, opened and closed {n18} times in a month, under three order habits.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Bitunix fees</th><th>Bitunix after {ru18}%</th><th>BingX fees</th><th>BingX after {rb18}%</th></tr></thead>
  <tbody>{rows18}</tbody>
</table></div>
<p class="src">Arithmetic on the standard rates above. Funding, slippage, VIP discounts and promotions are not included. This shows costs only and is not a forecast of anyone's trading.</p>
<p>The rows tell you two things. First, the order habit moves the bill far more than the choice of exchange. Going from market orders on both legs to limit orders on both legs cuts the monthly cost by more than half on either venue, before any rebate. Second, the more of your fills are taker, the more the list-price gap shows: {s18(mo_u_mm)} against {s18(mo_b_mm)} a month with market orders both ways. With limit orders both ways, the list price is identical and only the rebate share separates them. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders count as which, including when a limit order still fills as taker.</p>

<h2>VIP levels: where we can compare and where we cannot</h2>
<p>Bitunix publishes its VIP table on the same fee page. VIP 1 keeps the {pct(U_MAKER)} maker rate and lowers taker to {pct(u1_t)}, and you reach it by meeting <b>any one</b> of three conditions: 1,000,000 USDT of futures volume in 30 days, 100,000 USDT of spot volume in 30 days, or a <b>1,000 USDT account balance</b>. The balance route means a trader who keeps a four-figure balance there can pay {pct(u1_t)} taker without trading more, which after the {ru18}% rebate is {pct(net(u1_t, ru18))}.</p>
<p>BingX's fee schedule says VIP users receive a discount and points to a separate page for the levels. We could not confirm the current BingX VIP thresholds on BingX's own pages, so we do not compare tiers here. If you expect to trade in large size, read the live VIP table in your BingX account and set it against the rebate, since the two are calculated differently and do not cancel out.</p>
<p class="src">Bitunix VIP figures from <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix's fee and VIP page</a> (dated 7 Sep 2026), checked 26 Nov 2026. Programmes change; check before relying on a tier.</p>

<h2>Funding runs on the same clock</h2>
<p>Perpetual futures on both exchanges carry funding, a payment between long and short holders that keeps the contract near the spot price. Both settle at 00:00, 08:00 and 16:00 UTC+8, which is 16:00, 00:00 and 08:00 UTC. Bitunix adds that some low-liquidity pairs may settle every hour. BingX's fee schedule caps the rate between −0.3% and 0.3% per settlement. On both, the payment is your position value times the live rate, and when the rate is positive, longs pay shorts.</p>
<p>Funding does not go to the exchange as a fee, so no rebate applies to it on either venue. For positions held across several settlements, the funding rate on the contract page can outweigh the difference in trading fees, in either direction. Our <a href="how-funding-fees-work.html">funding fees guide</a> goes through the formula.</p>
<p class="src">Funding: <a href="{B_FEE}" target="_blank" rel="noopener">BingX fee schedule</a> (checked 25 Nov 2026) and <a href="{U_TERMS}" target="_blank" rel="noopener">Bitunix Academy: futures page terms</a> (checked 26 Nov 2026).</p>

<h2>So which one?</h2>
<p>If you are choosing on fees alone and will claim a rebate, the two are close enough that the fee should not be the deciding factor. Mostly taker and no rebate: BingX. Patient limit-order trader: list prices match, and the larger rebate share tilts it toward Bitunix. Holding a 1,000 USDT balance anyway: Bitunix's VIP 1 is within easy reach.</p>
<p>Beyond fees, check that the exchange serves your country, lists the pairs you trade, and offers the order types you rely on. If you already know one of these platforms well, a few cents per trade is rarely worth moving for. For each exchange in depth, read our <a href="bitunix-futures-fees.html">Bitunix futures fees guide</a> and <a href="bingx-futures-fees.html">BingX futures fees guide</a>, or see every venue sorted by the taker fee left after the rebate in the <a href="../index.html#venues">exchange ranking</a>. The <a href="../tools/futures-fee-calculator.html">futures fee calculator</a> takes your own size and trade count.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p><a href="{sign18u}" target="_blank" rel="sponsored nofollow noopener">Sign up to Bitunix ({ru18}% back)</a> or <a href="{sign18b}" target="_blank" rel="sponsored nofollow noopener">sign up to BingX ({rb18}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account, not one you already have.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>BingX website: hover over the profile icon in the top-right corner; the UID is in the dropdown with a copy icon. BingX app: tap the Profile icon in the upper-left corner; the UID is beside your avatar. Bitunix: open your profile in the app or on the website; the UID is the account number shown there.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "Bitunix + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">BingX UID steps from <a href="{B_UID}" target="_blank" rel="noopener">BingX Tutorial: How to Find My UID?</a>, checked 27 Nov 2026. More: <a href="../exchanges/bitunix.html">Bitunix referral page</a> · <a href="../exchanges/bingx.html">BingX referral page</a> · <a href="bingx-uid.html">How to find your BingX UID</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Bitunix and BingX each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs18 = [
        ("Is Bitunix or BingX cheaper for futures trading?",
         f"On the published schedules, BingX: both charge {pct(B_MAKER)} maker, and BingX charges {pct(B_TAKER)} taker against {pct(U_TAKER)} on Bitunix. After {config['brand']}'s rebates ({ru18}% on Bitunix, {rb18}% on BingX), the effective rates are {pct(un_m)} / {pct(un_t)} on Bitunix and {pct(bn_m)} / {pct(bn_t)} on BingX, so the two are within a few cents per {s18(pos18)} traded."),
        ("Do Bitunix and BingX charge fees on margin or on position size?",
         f"On position size. Both charge the fee on the full notional value of each fill, once to open and once to close. A {s18(1000)} margin at 10× is a {s18(pos18)} position, so one taker fill costs {s18(u_fill_t)} on Bitunix and {s18(b_fill_t)} on BingX at standard rates."),
        ("Is funding included in the rebate on Bitunix or BingX?",
         "No. Funding is paid between long and short holders, settled at 00:00, 08:00 and 16:00 UTC+8 on both exchanges (some low-liquidity Bitunix pairs settle hourly). It does not go to the exchange as a fee, so only trading fees are rebated."),
    ]
    out.append(dict(
        slug="bitunix-vs-bingx-futures-fees",
        venue=xu18,
        title=f"Bitunix vs BingX Futures Fees 2026: Maker, Taker, VIP & Rebates | {config['brand']}",
        h1="Bitunix vs BingX: <em>cheaper on paper isn't cheaper after rebates.</em>",
        crumb="Bitunix vs BingX fees",
        desc=(f"Bitunix vs BingX futures fees: same {pct(B_MAKER)} maker, taker {pct(U_TAKER)} vs {pct(B_TAKER)}. "
              f"Monthly dollar examples, Bitunix VIP 1 from a 1,000 USDT balance, and effective rates after {ru18}% / {rb18}% rebates."),
        lede=(f"BingX has the lower taker rate on its fee schedule. Bitunix pays back a bigger share. "
              f"Here is the same month of trading on both, before and after the rebate, and where VIP levels change the answer."),
        published="2026-11-30", modified="2026-11-30", checked="26 Nov 2026 (Bitunix) · 25 Nov 2026 (BingX)",
        keyword="bitunix vs bingx",
        body=body18, faqs=faqs18, signup=sign18u,
        side_big=pct(un_t), side_label=f"Bitunix VIP 0 taker you effectively pay after the {ru18}% rebate (BingX: {pct(bn_t)})",
    ))


    # ---- Gate UID (2026-11-30 오후, 서이오) ----------------------------------------------------------------
    # Target query: "gate uid" / "gate.io uid" (SERP 11/30: Gate help page + Gate blog + a third-party docs page only).
    # No new fee numbers — reuses the Gate block above (G_FEES, VIP 0 0.02/0.05, checked 2026-11-26; G_FUND 8h 00/08/16 UTC).
    # UID facts re-read 2026-11-30 on Gate's own pages:
    #  G_UID (Help Center, dated 2025-03-13): web = avatar top right -> UID in first row of 'Personal Information Overview';
    #    app = avatar top left -> personal homepage -> tap the top -> 'User Center' shows UID. No copy icon mentioned (not claimed).
    #    "required when contacting customer service or handling account security matters";
    #    "UID is sensitive information, please do not disclose it to unofficial channels".
    #  G_UIDBLOG (Gate Blog "What Is UID?", updated 2026-04-01): numeric, assigned in registration order, unchangeable.
    G_UIDBLOG = "https://www.gate.com/blog/what-is-uid"
    xg19 = V["gate"]
    assert (xg19["maker"], xg19["taker"]) == (G_MAKER, G_TAKER), "Gate fee in VENUES no longer matches the verified guide numbers"
    r19 = xg19["rebate"]
    sign19 = link(xg19, "guide-gate-uid")
    def s19(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    size19, trips19 = 6000, 30
    habits19 = [("Market in, market out", G_TAKER * 2), ("Limit in, market out", G_MAKER + G_TAKER), ("Limit in, limit out", G_MAKER * 2)]
    rows19 = "".join(
        f"<tr><td>{h}</td><td>{s19(size19 * rt / 100)}</td><td>{s19(size19 * rt / 100 * trips19)}</td>"
        f"<td>+{s19(size19 * rt / 100 * trips19 * r19 / 100)}</td><td>{s19(size19 * rt / 100 * trips19 * (1 - r19 / 100))}</td></tr>"
        for h, rt in habits19)
    mid19 = size19 * (G_MAKER + G_TAKER) / 100 * trips19
    body19 = f"""
<h2>The short version</h2>
<p>Your Gate UID is the number that identifies your Gate account. On the Gate website, log in and click the <b>avatar in the top-right corner</b> of the navigation bar; the UID is the <b>first row of the Personal Information Overview</b>. In the Gate app, tap the <b>avatar in the top-left corner</b>, tap the top of your personal page, and the UID is shown on the <b>User Center</b> page.</p>
<p>Gate's own blog describes the UID as a number assigned automatically when you register, in order of registration time, and says it cannot be changed. So once you have found it, it stays the same for the life of the account. The rest of this page covers what Gate says about sharing it, why a rebate service asks for it, why an older account does not qualify, and what the rebate is worth at Gate's published futures rates.</p>
<p class="src">Sources: <a href="{G_UID}" target="_blank" rel="noopener">Gate Help Center: How to Find my Gate UID</a> (dated 13 Mar 2025) and <a href="{G_UIDBLOG}" target="_blank" rel="noopener">Gate Blog: What Is UID?</a> (updated 1 Apr 2026), both checked 30 Nov 2026. Gate changes its layout from time to time; if a button has moved in your version, the help article is the reference.</p>

<h2>How to find your Gate UID on the website</h2>
<ol class="gd-steps">
  <li><div><b>Log in at gate.com</b><p>Use the account you trade futures on. If you run more than one Gate account, check which one you are logged into before you copy anything.</p></div></li>
  <li><div><b>Click the avatar at the top right</b><p>It sits at the right-hand end of the navigation bar. Clicking it opens your account overview.</p></div></li>
  <li><div><b>Read the first row of Personal Information Overview</b><p>That row holds your UID, a string of digits. Select it and copy it rather than retyping it by hand.</p></div></li>
</ol>

<h2>How to find your Gate UID in the app</h2>
<ol class="gd-steps">
  <li><div><b>Open the Gate app and log in</b><p>Same rule as on the web: make sure it is the account you want the rebate on.</p></div></li>
  <li><div><b>Tap the avatar in the top-left corner</b><p>This takes you to your personal homepage.</p></div></li>
  <li><div><b>Tap the top of the page</b><p>That opens your profile and settings details.</p></div></li>
  <li><div><b>Find the UID on the User Center page</b><p>Copy it, paste it into a note, and read it back once against the screen.</p></div></li>
</ol>
<p style="margin-top:20px">That last check matters more than it sounds. A single wrong digit points to someone else's account, and a rebate cannot be matched to your trades until the number is right.</p>

<h2>Gate calls the UID sensitive. Here is what that means</h2>
<p>Gate's help article says two things about the UID that are worth reading together. It is "required when contacting customer service or handling account security matters", and it is "sensitive information" that you should not disclose to unofficial channels. Neither statement says the UID is a password. It is an account number: it tells someone which account you mean, but it does not let them log in, place a trade or move funds. Those all need your password, your two-factor codes or an API key.</p>
<p>The caution is about who you give it to. Scammers often open a conversation by quoting a UID to sound official, or ask for it and then follow up asking for a code. So the sensible rule is to share your UID only with a party you chose to contact, for a reason you understand, and to treat anyone who asks for it together with anything else as a red flag.</p>
<ul>
  <li><b>Fine to send to a service you chose:</b> the exchange name and the number, for example "Gate 12345678" with your own UID in place of the example.</li>
  <li><b>Never send to anyone:</b> passwords, 2FA or email verification codes, API keys, seed phrases, or screenshots that show any of them.</li>
  <li><b>Be wary of:</b> people who message you first. {config['brand']} only replies to conversations you start, from <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, and never asks for login details.</li>
</ul>

<h2>Why a rebate service needs your UID</h2>
<p>When an account is opened through a referral link, Gate records it under the referrer and shares part of the trading fees that account pays. A rebate service such as {config['brand']} hands a slice of that share back to the trader. The UID is the link between the two: it is how we find your account in the referral report and work out last week's rebate. Our guide to <a href="how-fee-rebates-work.html">how fee rebates work</a> explains where the money comes from.</p>
<p>It is also why the most common question has a disappointing answer. The referral is fixed when the account is created. A Gate account you opened earlier, without our link, is not in our referral report, and because a UID cannot be changed or reassigned, there is no way to move it across. The rebate here is for a <b>new</b> Gate account opened through the sign-up button on this page.</p>

<h2>What the rebate is worth on Gate</h2>
<p>At VIP 0, where every new account starts, Gate charges <b>{pct(G_MAKER)} maker</b> and <b>{pct(G_TAKER)} taker</b> on USDT-margined perpetual futures. The fee is worked out on the full position value, not on your margin, each time a position is opened, reduced or closed; cancelled or unfilled orders cost nothing. A {s19(600)} margin at 10× is a {s19(size19)} position, and the fee is charged on the {s19(size19)}.</p>
<p>Here is one trader who opens and closes that {s19(size19)} position {trips19} times in a month, under three order habits, and what comes back through {config['brand']}'s {r19}% rebate on Gate.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Per round trip</th><th>Fees for {trips19}</th><th>Rebate {r19}%</th><th>Net cost</th></tr></thead>
  <tbody>{rows19}</tbody>
</table></div>
<p class="src">Gate VIP 0 perpetual futures rates {pct(G_MAKER)} / {pct(G_TAKER)} from <a href="{G_FEES}" target="_blank" rel="noopener">Gate Learn: Gate.com Fees Explained</a> (last updated 4 Nov 2026), checked 26 Nov 2026. Funding, GT payment discounts and VIP tiers not included. The table is arithmetic on those two rates, not a forecast of anyone's trading. The rate in your own order panel always applies.</p>
<p>Most traders sit somewhere near the middle row: a limit order to get in, a market order or triggered stop to get out. On that habit, {s19(mid19)} of monthly fees returns {s19(mid19 * r19 / 100)}. In rate terms, the rebate takes the taker fee you effectively pay from {pct(G_TAKER)} to <b>{pct(net(G_TAKER, r19))}</b>, and the maker fee from {pct(G_MAKER)} to {pct(net(G_MAKER, r19))}. You still pay Gate's normal fee when you trade; the rebate arrives afterwards, in USDT, every Monday.</p>
<p>Funding is the one cost a rebate never touches. On most Gate contracts it settles every 8 hours, at 00:00, 08:00 and 16:00 UTC, and it passes between long and short holders rather than going to Gate, so there is nothing to share back. For the full picture, read <a href="gate-futures-fees.html">Gate futures fees explained</a>, or try your own size in the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the {r19}% rebate on Gate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new Gate account through our link</b><p><a href="{sign19}" target="_blank" rel="sponsored nofollow noopener">Sign up to Gate ({r19}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if Gate asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>Website: click the avatar at the top right; it is the first row of Personal Information Overview. App: avatar at the top left, tap the top of the page, then read it on User Center.</p></div></li>
  <li><div><b>Send "Gate + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your Gate futures fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p style="margin-top:20px">Still choosing an exchange? The <a href="../index.html#venues">exchange ranking</a> sorts every venue we list by the taker fee left after the rebate. On another exchange, the same lookup is covered in <a href="okx-uid.html">how to find your OKX UID</a>, <a href="bitget-uid.html">your Bitget UID</a> and <a href="bingx-uid.html">your BingX UID</a>. For the account itself, see our <a href="../exchanges/gate.html">Gate referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A fee rebate lowers your costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Gate decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from Gate and shares part of it with you as the rebate.</p>
</div>
"""
    faqs19 = [
        ("Where do I find my Gate UID?",
         "On the Gate website, log in and click the avatar in the top-right corner; the UID is the first row of Personal Information Overview. In the app, tap the avatar in the top-left corner, tap the top of your personal page, and the UID is on the User Center page. These steps are from Gate's own help centre, checked 30 November 2026."),
        ("Is it safe to share my Gate UID?",
         "Gate calls the UID sensitive information and asks users not to disclose it to unofficial channels. On its own it identifies your account but does not let anyone log in, trade or withdraw, so giving it to a service you chose to contact, such as support or a rebate service, is routine. Never share your password, 2FA or email codes, API keys or seed phrase with anyone."),
        ("Can I change my Gate UID or get a rebate on an old account?",
         f"No to both. Gate says a UID is assigned at registration and cannot be changed, and a referral is attached only when an account is created. The {config['brand']} rebate therefore works only on a new Gate account opened through our link; on that account, {r19}% of the futures fees you pay comes back in USDT every Monday."),
    ]
    out.append(dict(
        slug="gate-uid",
        venue=xg19,
        title=f"How to Find Your Gate UID (App & Web) and Claim a {r19}% Fee Rebate | {config['brand']}",
        h1="Your Gate UID: <em>where to find it, and who to give it to.</em>",
        crumb="Find your Gate UID",
        desc=(f"Find your Gate.com UID on the website or app in under a minute, what Gate says about sharing it, "
              f"and how it gets {r19}% of your Gate futures fees back every week."),
        lede=("Website: click the avatar at the top right, then read the first row of Personal Information Overview. "
              f"App: avatar at the top left, then User Center. Here is what Gate says about sharing it, and what {r19}% back is worth."),
        published="2026-11-30", modified="2026-11-30", checked="30 Nov 2026 (UID steps) · 26 Nov 2026 (fees)",
        keyword="gate uid",
        body=body19, faqs=faqs19, signup=sign19,
        side_big=pct(net(G_TAKER, r19)), side_label=f"Gate VIP 0 taker you effectively pay after the {r19}% rebate (standard {pct(G_TAKER)})",
    ))



    # ---- OKX vs BingX futures fees (2026-12-01, 서이오) ---------------------------------------------------
    # Target query: "okx vs bingx" / "okx vs bingx fees" (SERP 12/1: OKX Learn generic comparison + coinperps + blogs).
    # All facts re-read 2026-12-01 on each exchange's own pages:
    #  OKX_CALC (updated 2026-08-26): "If the fee level is lv1, then the taker fee rate is 0.05%, and the maker fee rate is 0.02%";
    #    fee = contract value x contracts x price x rate; liquidation fee charged at the taker rate.
    #  OKX_VIPN "Advance Notice: Adjustments to VIP Tier Thresholds and Futures Fee Rates" (published 2026-03-24, effective 2026-04-08):
    #    Regular row 0.0200% maker / 0.0500% taker before and after; Regular volume trigger <5,000,000 USD (was <10,000,000).
    #    VIP 1/2 new rates garbled in extraction -> NOT stated.
    #  OKX_RULES (en-us, updated 2026-09-09): VIP by asset amount or 30-day volume, best level applies; forced liquidation at current taker rate.
    #  OKX_FUND (updated 2026-10-28): every 8h at 00:00/08:00/16:00 UTC by default, can be 1/2/4h; interest rate 0.01%; no service fee.
    #  B_FEE (BingX, re-read 2026-12-01): taker 0.05% / maker 0.02%; funding 00/08/16 UTC+8; clamp -0.3%..0.3%; interest 0;
    #    "Funding fees do not go to the exchange"; MMR 0.5%, liquidation when margin rate <= MMR + taker fee rate. VIP thresholds not stated.
    OKX_VIPN = "https://www.okx.com/en-us/help/advance-notice-adjustment-to-vip-tier-and-future-fees"
    OKX_RULES_US = "https://www.okx.com/en-us/help/trading-fee-rules-faq"
    xo20, xb20 = V["okx"], V["bingx"]
    assert (xo20["maker"], xo20["taker"]) == (O_MAKER, O_TAKER), "OKX fee in VENUES no longer matches the verified guide numbers"
    assert (xb20["maker"], xb20["taker"]) == (B_MAKER, B_TAKER), "BingX fee in VENUES no longer matches the verified guide numbers"
    ro20, rb20 = xo20["rebate"], xb20["rebate"]
    sign20o = link(xo20, "guide-okx-vs-bingx")
    sign20b = link(xb20, "guide-okx-vs-bingx")
    def s20(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p20(x):
        return pct(round(x, 4)) if round(x, 4) * 1000 == int(round(x, 4) * 1000) else (f"{round(x, 4):.4f}".rstrip("0") + "%")
    pos20, n20 = 10000, 20
    def leg20(m, t, k):  # k = maker legs in a round trip
        return m * k + t * (2 - k)
    hab20 = [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]
    rows20 = ""
    for h, k in hab20:
        o_, b_ = pos20 * leg20(O_MAKER, O_TAKER, k) / 100 * n20, pos20 * leg20(B_MAKER, B_TAKER, k) / 100 * n20
        rows20 += (f"<tr><td>{h}</td><td>{s20(o_)}</td><td>{s20(o_ * (1 - ro20 / 100))}</td>"
                   f"<td>{s20(b_ * (1 - rb20 / 100))}</td><td>{s20(o_ * (1 - ro20 / 100) - b_ * (1 - rb20 / 100))}</td></tr>")
    on_t, on_m = O_TAKER * (1 - ro20 / 100), O_MAKER * (1 - ro20 / 100)
    bn20_t, bn20_m = B_TAKER * (1 - rb20 / 100), B_MAKER * (1 - rb20 / 100)
    fill20 = pos20 * O_TAKER / 100                       # one $10k taker fill at list price (same on both)
    fo20, fb20 = fill20 * (1 - ro20 / 100), fill20 * (1 - rb20 / 100)
    mo20 = pos20 * leg20(O_MAKER, O_TAKER, 1) / 100 * n20  # middle habit, list price
    cheaper20 = "BingX" if bn20_t < on_t else ("OKX" if on_t < bn20_t else None)
    body20 = f"""
<h2>The short version</h2>
<p>At the level every new account starts on, OKX and BingX charge exactly the same for USDT-margined perpetual futures: <b>{pct(O_MAKER)} for maker orders and {pct(O_TAKER)} for taker orders</b>. OKX calls this level Lv1, or Regular; BingX simply lists it as its standard rate. Same position, same order type, same fee, to the cent.</p>
<p>So the fee schedule does not separate them. Three other things do: the share of fees a rebate service returns, how funding is calculated, and what happens to fees when a position is liquidated. Through {config['brand']}, {ro20}% of your OKX futures fees and {rb20}% of your BingX fees come back each week, which puts the taker rate you effectively pay at <b>{p20(on_t)} on OKX</b> and <b>{p20(bn20_t)} on BingX</b>. On a {s20(pos20)} taker fill, that is {s20(fo20)} against {s20(fb20)}.</p>
<p class="src">Sources: <a href="{OKX_CALC}" target="_blank" rel="noopener">OKX: How are futures trading fees calculated?</a> (updated 26 Aug 2026) and <a href="{B_FEE}" target="_blank" rel="noopener">BingX: Perpetual Futures | Fee Schedule</a>, both re-read on 1 Dec 2026. OKX runs regional entities with their own terms, and both exchanges can change rates, so the fee shown in your own logged-in account always applies.</p>

<h2>Standard fees side by side</h2>
<p>Both exchanges work the fee out on the full position value, not on the margin you put up, and both charge it on every fill: once when you open and again when you close. A {s20(1000)} margin at 10× leverage is a {s20(pos20)} position, and the fee is charged on the {s20(pos20)}. OKX's help centre spells the formula out as contract value × number of contracts × price × fee rate, which for a USDT perpetual comes to the same thing.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Entry level, USDT perpetuals</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Taker after rebate</th></tr></thead>
  <tbody>
    <tr><td>OKX (Lv1 / Regular)</td><td>{pct(O_MAKER)}</td><td>{pct(O_TAKER)}</td><td>{ro20}%</td><td>{p20(on_t)}</td></tr>
    <tr><td>BingX (standard)</td><td>{pct(B_MAKER)}</td><td>{pct(B_TAKER)}</td><td>{rb20}%</td><td>{p20(bn20_t)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). The rebate shares are {config['brand']}'s current terms for each exchange; the published rates were checked on 1 Dec 2026.</p>
<p>One detail on OKX's side is worth knowing. In March 2026 OKX published a notice changing its VIP thresholds and some VIP futures rates from 8 April 2026. The Regular row in that notice shows {pct(O_MAKER)} maker and {pct(O_TAKER)} taker both before and after the change, so the entry rate was not touched. If you read an older comparison quoting different OKX numbers, it is probably describing a VIP level, not the rate a new account pays.</p>

<h2>One month of trading on each</h2>
<p>Here is the same trader on both exchanges at the entry level: a {s20(pos20)} position, opened and closed {n20} times in a month, under three order habits. Because the list prices are identical, the list-price bill is one column; the difference comes only from the rebate.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Fees on either</th><th>OKX after {ro20}%</th><th>BingX after {rb20}%</th><th>Difference</th></tr></thead>
  <tbody>{rows20}</tbody>
</table></div>
<p class="src">Arithmetic on the entry rates above. Funding, slippage, VIP discounts and promotions are not included. This shows costs only and is not a forecast of anyone's trading.</p>
<p>Read the table from the left before you read it from the right. Moving from market orders on both legs to limit orders on both legs cuts the monthly bill by more than half on either exchange, which is a far bigger saving than anything in the last column. A trader on the middle habit, a limit order in and a market order or triggered stop out, pays {s20(mo20)} a month at list price on either venue. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders count as which, including when a limit order still fills as taker.</p>

<h2>VIP levels</h2>
<p>OKX's trading fee rules say VIP levels are set by your asset balance <b>or</b> your trading volume over the past 30 days, and that you get whichever of the two gives the better rate. The March 2026 notice draws the Regular line at under $5 million of 30-day futures volume. That threshold is set for large accounts: someone trading the {s20(pos20)} position above, {n20} times a month, does {s20(pos20 * 2 * n20)} of volume and stays on the entry rate.</p>
<p>BingX's fee schedule says VIP users receive a trading fee discount but does not list the levels on that page. We could not confirm current BingX VIP thresholds on BingX's own pages, so we do not compare tiers here. If you expect to trade in size, compare the live VIP table in each account with the rebate, since a VIP discount and a rebate are calculated separately.</p>
<p class="src">OKX VIP rules from the <a href="{OKX_RULES_US}" target="_blank" rel="noopener">OKX Trading Fee Rules FAQ</a> (updated 9 Sep 2026) and the <a href="{OKX_VIPN}" target="_blank" rel="noopener">OKX VIP threshold notice</a> (published 24 Mar 2026), both checked 1 Dec 2026.</p>

<h2>Funding: same three moments, different formula</h2>
<p>Perpetual futures on both exchanges carry funding, a payment between long and short holders that keeps the contract price near the spot price. On the default schedule the two settle at the same moments. OKX exchanges funding every 8 hours at 00:00, 08:00 and 16:00 UTC. BingX settles at 00:00, 08:00 and 16:00 in UTC+8, which is 16:00, 00:00 and 08:00 UTC. If you hold a position across one of those times, you pay or receive funding on either exchange.</p>
<p>The formulas are not the same, though. OKX's funding page includes an interest-rate component of 0.01% and says a contract's interval can change to every 1, 2 or 4 hours, with the cap and floor adjustable in real time. BingX's fee schedule sets the interest component at zero and clamps the rate between −0.3% and 0.3% per settlement for its perpetual pairs, and BingX also posts notices when it changes the settlement frequency of a particular pair. Both exchanges say they take nothing from funding: OKX says it does not collect or retain any of it, and BingX says funding fees do not go to the exchange.</p>
<p>Because funding is not a fee to the exchange, no rebate applies to it on either venue. For a position held for days, the live funding rate on the contract page can matter more than the rebate gap in the table above, in either direction. Our <a href="how-funding-fees-work.html">funding fees guide</a> works through the arithmetic.</p>
<p class="src">Funding: <a href="{OKX_FUND}" target="_blank" rel="noopener">OKX: Perpetual funding fee mechanism</a> (updated 28 Oct 2026) and the <a href="{B_FEE}" target="_blank" rel="noopener">BingX fee schedule</a>, both checked 1 Dec 2026.</p>

<h2>Liquidation and fees</h2>
<p>Fees also show up when a trade goes badly. OKX's fee rules say a forced liquidation is charged at the taker rate of your current level, on top of the loss on the position. BingX builds the taker rate into its liquidation trigger instead: its schedule says a position is liquidated when the margin rate falls to the 0.5% maintenance margin rate plus the taker fee rate. Either way, the practical lesson is the same. High leverage leaves very little room between your entry and the point where fees and losses close the position, and a rebate does nothing to widen it.</p>

<h2>So which one?</h2>
<p>On fees alone, these two are as close as two exchanges get. With no rebate, they cost exactly the same. With {config['brand']}'s rebates, {"<b>" + cheaper20 + "</b> comes out slightly cheaper, by " + s20(abs(fo20 - fb20)) + " per " + s20(pos20) + " taker fill" if cheaper20 else "they still cost the same"}. That is too small to be the deciding factor for most traders.</p>
<p>So decide on the things that differ more: whether the exchange serves your country, whether it lists the pairs you trade, the order types and tools you rely on, and which app you find easier to use under pressure. If you already know one of them well, there is no fee reason to switch. For each exchange in depth, read our <a href="okx-futures-fees.html">OKX futures fees guide</a> and <a href="bingx-futures-fees.html">BingX futures fees guide</a>, see every venue sorted by the taker fee left after the rebate in the <a href="../index.html#venues">exchange ranking</a>, or put your own size into the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p><a href="{sign20o}" target="_blank" rel="sponsored nofollow noopener">Sign up to OKX ({ro20}% back)</a> or <a href="{sign20b}" target="_blank" rel="sponsored nofollow noopener">sign up to BingX ({rb20}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account, not one you already have.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>OKX website: hover over the profile option, or open Profile &gt; Personal info and use the copy button. OKX app: open the menu, then User Center. BingX website: hover over the profile icon at the top right; the UID is in the dropdown. BingX app: tap the Profile icon at the upper left; the UID is beside your avatar.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "BingX + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">UID steps in more detail: <a href="okx-uid.html">How to find your OKX UID</a> · <a href="bingx-uid.html">How to find your BingX UID</a>. Account pages: <a href="../exchanges/okx.html">OKX referral page</a> · <a href="../exchanges/bingx.html">BingX referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">OKX and BingX each decide which countries they serve, and OKX operates through regional entities with different products, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs20 = [
        ("Is OKX or BingX cheaper for futures trading?",
         f"At the entry level they charge the same: {pct(O_MAKER)} maker and {pct(O_TAKER)} taker on USDT perpetuals (checked 1 December 2026 on each exchange's own pages). With {config['brand']}'s rebates, {ro20}% on OKX and {rb20}% on BingX, the effective taker rate is {p20(on_t)} on OKX and {p20(bn20_t)} on BingX, a difference of {s20(abs(fo20 - fb20))} per {s20(pos20)} taker fill."),
        ("Do OKX and BingX settle funding at the same time?",
         "On the default schedule, yes. OKX settles every 8 hours at 00:00, 08:00 and 16:00 UTC, and BingX at 00:00, 08:00 and 16:00 UTC+8, which are the same three moments. Some contracts on either exchange can move to a shorter interval. Funding is paid between traders, not to the exchange, so no rebate applies to it."),
        ("Can I get the rebate on an OKX or BingX account I already have?",
         f"No. The referral is attached when an account is created, so the {config['brand']} rebate applies only to a new account opened through our link. On that account, {ro20}% of your OKX futures fees or {rb20}% of your BingX futures fees come back in USDT every Monday."),
    ]
    out.append(dict(
        slug="okx-vs-bingx-futures-fees",
        venue=xb20 if cheaper20 == "BingX" else xo20,
        title=f"OKX vs BingX Futures Fees 2026: Same Rates, Different Rebates | {config['brand']}",
        h1="OKX vs BingX: <em>identical fee schedules, so what actually differs?</em>",
        crumb="OKX vs BingX fees",
        desc=(f"OKX vs BingX futures fees compared: both {pct(O_MAKER)} maker / {pct(O_TAKER)} taker at entry level. "
              f"Monthly dollar examples, funding and liquidation rules, and effective rates after {ro20}% / {rb20}% rebates."),
        lede=(f"Both charge {pct(O_MAKER)} maker and {pct(O_TAKER)} taker on USDT perpetuals at the entry level. "
              "Here is where they still differ: the rebate, the funding formula, liquidation fees and VIP rules."),
        published="2026-12-01", modified="2026-12-01", checked="1 Dec 2026",
        keyword="okx vs bingx",
        body=body20, faqs=faqs20, signup=sign20b if cheaper20 == "BingX" else sign20o,
        side_big=p20(bn20_t if cheaper20 == "BingX" else on_t),
        side_label=(f"BingX taker you effectively pay after the {rb20}% rebate (OKX: {p20(on_t)})" if cheaper20 == "BingX"
                    else f"OKX taker you effectively pay after the {ro20}% rebate (BingX: {p20(bn20_t)})"),
    ))

    # ---- OKX vs Gate (2026-12-01, 서이오) -----------------------------------------------------------------
    # Target query: "okx vs gate" / "gate.io vs okx" (12/1 SERP: dev.to, coinperps, tradingview, g2, thin comparison blogs).
    # No new fee numbers. Gate: G_FEES (Gate Learn, last updated 2026-11-04) re-read 2026-12-01: VIP0 perpetual maker 0.020% /
    #   taker 0.050%, charged when positions are opened, closed or reduced, cancelled/unfilled orders free; GT fee payment gives
    #   extra discounts (no futures GT rate stated -> none used); funding every 8 hours between longs and shorts, separate from fees.
    #   G_CALC / G_FUND / G_TRADFI facts from the 2026-11-26 check (date shown as such in the text): fee = position value x rate
    #   regardless of leverage, taken from position margin; 8h contracts 00/08/16 UTC, 4h contracts every 4h, can switch to 1h when
    #   the rate hits its limit, Gate charges no funding fee; TradFi USDT-M perps on their own schedule from 1 Sep 2026, VIP0 also 0.02/0.05.
    #   Gate funding/VIP/TradFi pages could not be re-opened on 12/1 (fetch blocked) -> older check date kept in the text.
    # OKX: same block as okx-vs-bingx (all re-read 2026-12-01).
    xo21, xg21 = V["okx"], V["gate"]
    assert (xo21["maker"], xo21["taker"]) == (O_MAKER, O_TAKER), "OKX fee in VENUES no longer matches the verified guide numbers"
    assert (xg21["maker"], xg21["taker"]) == (G_MAKER, G_TAKER), "Gate fee in VENUES no longer matches the verified guide numbers"
    ro21, rg21 = xo21["rebate"], xg21["rebate"]
    sign21o = link(xo21, "guide-okx-vs-gate")
    sign21g = link(xg21, "guide-okx-vs-gate")
    def s21(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p21(x):
        return pct(round(x, 4)) if round(x, 4) * 1000 == int(round(x, 4) * 1000) else (f"{round(x, 4):.4f}".rstrip("0") + "%")
    pos21, n21 = 6000, 30
    def leg21(m, t, k):
        return m * k + t * (2 - k)
    rows21 = ""
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        o_, g_ = pos21 * leg21(O_MAKER, O_TAKER, k) / 100 * n21, pos21 * leg21(G_MAKER, G_TAKER, k) / 100 * n21
        rows21 += (f"<tr><td>{h}</td><td>{s21(o_)}</td><td>{s21(o_ * (1 - ro21 / 100))}</td>"
                   f"<td>{s21(g_ * (1 - rg21 / 100))}</td><td>{s21(o_ * (1 - ro21 / 100) - g_ * (1 - rg21 / 100))}</td></tr>")
    on21_t, on21_m = O_TAKER * (1 - ro21 / 100), O_MAKER * (1 - ro21 / 100)
    gn21_t, gn21_m = G_TAKER * (1 - rg21 / 100), G_MAKER * (1 - rg21 / 100)
    fill21 = 10000 * O_TAKER / 100
    fo21, fg21 = fill21 * (1 - ro21 / 100), fill21 * (1 - rg21 / 100)
    mid21 = pos21 * leg21(O_MAKER, O_TAKER, 1) / 100 * n21
    cheaper21 = "Gate" if gn21_t < on21_t else ("OKX" if on21_t < gn21_t else None)
    body21 = f"""
<h2>The short version</h2>
<p>For a new account trading USDT-margined perpetual futures, OKX and Gate publish the same price: <b>{pct(O_MAKER)} for a maker order and {pct(O_TAKER)} for a taker order</b>. OKX calls this entry level Lv1 or Regular, Gate calls it VIP 0. A {s21(10000)} position filled at market costs {s21(fill21)} on either exchange, going in and again coming out.</p>
<p>That means the published fee table cannot pick a winner. What separates the two for a typical trader is the share of fees a rebate returns, a few rules about funding, and the products each exchange lists. Through {config['brand']}, {ro21}% of your OKX futures fees and {rg21}% of your Gate futures fees come back in USDT each Monday. After that, the taker rate you effectively pay is <b>{p21(on21_t)} on OKX</b> and <b>{p21(gn21_t)} on Gate</b>, or {s21(fo21)} against {s21(fg21)} on a {s21(10000)} taker fill.</p>
<p class="src">Sources: <a href="{OKX_CALC}" target="_blank" rel="noopener">OKX: How are futures trading fees calculated?</a> (updated 26 Aug 2026) and <a href="{G_FEES}" target="_blank" rel="noopener">Gate Learn: Gate.com Fees Explained</a> (last updated 4 Nov 2026), both read on 1 Dec 2026. Either exchange can change its rates, and OKX runs regional entities with their own terms, so the fee shown in your logged-in order panel is the one that applies.</p>

<h2>Entry-level fees side by side</h2>
<p>Both exchanges charge the fee on the full position value, not on the margin you put up. Gate's help centre says so directly: the fee is position value multiplied by the rate, regardless of leverage, and it is taken from the position margin. OKX writes the same thing as contract value × number of contracts × price × fee rate. So {s21(1200)} of margin at 5× leverage is a {s21(pos21)} position, and the fee is worked out on the {s21(pos21)}.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Entry level, USDT perpetuals</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Taker after rebate</th></tr></thead>
  <tbody>
    <tr><td>OKX (Lv1 / Regular)</td><td>{pct(O_MAKER)}</td><td>{pct(O_TAKER)}</td><td>{ro21}%</td><td>{p21(on21_t)}</td></tr>
    <tr><td>Gate (VIP 0)</td><td>{pct(G_MAKER)}</td><td>{pct(G_TAKER)}</td><td>{rg21}%</td><td>{p21(gn21_t)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Maker after rebate: {p21(on21_m)} on OKX, {p21(gn21_m)} on Gate. Gate fee calculation from the <a href="{G_CALC}" target="_blank" rel="noopener">Gate help centre</a>, checked 26 Nov 2026.</p>
<p>Two Gate details are worth knowing. Its fee article says the fee is charged when a position is opened, closed or reduced, and an order that is cancelled or never fills costs nothing. And a <a href="{G_TRADFI}" target="_blank" rel="noopener">Gate announcement</a> (checked 26 Nov 2026) says that since 1 September 2026, its USDT-margined perpetuals on traditional assets such as stocks, metals and indices sit on their own fee schedule, which also starts at {pct(G_MAKER)} / {pct(G_TAKER)} at VIP 0. On OKX, the March 2026 VIP notice left the Regular row at {pct(O_MAKER)} / {pct(O_TAKER)}, so an older article quoting other OKX numbers is usually describing a VIP level.</p>

<h2>A month of trading on each</h2>
<p>Take a trader who opens and closes a {s21(pos21)} position {n21} times a month, which is roughly one trade a day. The list-price bill is identical on both exchanges, so it gets one column; the gap comes only from the rebate.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Fees on either</th><th>OKX after {ro21}%</th><th>Gate after {rg21}%</th><th>Difference</th></tr></thead>
  <tbody>{rows21}</tbody>
</table></div>
<p class="src">Arithmetic on the entry rates above. Funding, slippage, VIP or GT discounts and promotions are not included. This shows costs only and is not a forecast of anyone's trading.</p>
<p>The largest number on this page is not in the last column. Switching from market orders on both legs to limit orders on both legs cuts the monthly bill by more than half on either exchange. Most traders end up on the middle row, patient on entry and a market order or triggered stop on exit, which costs {s21(mid21)} a month at list price before any rebate. The <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders count as which, including when a limit order still fills as taker.</p>

<h2>VIP levels and fee discounts</h2>
<p>OKX sets VIP levels by your asset balance or your 30-day trading volume, whichever gives the better rate, and its March 2026 notice puts the Regular line at under $5 million of 30-day futures volume. The trader in the table above does {s21(pos21 * 2 * n21)} a month, far inside the entry level.</p>
<p>Gate's levels draw on assets, GT holdings and trading volume, and Gate also lets you pay fees in its GT token for an extra discount. Gate's fee article does not publish a futures rate for that GT option, so we do not put a number on it here. If you hold GT anyway, check the rate in your account settings before and after switching the option on; a GT discount and a rebate are calculated separately.</p>
<p class="src">OKX VIP rules from the <a href="{OKX_RULES_US}" target="_blank" rel="noopener">OKX Trading Fee Rules FAQ</a> (updated 9 Sep 2026) and <a href="{OKX_VIPN}" target="_blank" rel="noopener">VIP threshold notice</a> (24 Mar 2026), read 1 Dec 2026. Gate GT fee option from <a href="{G_FEES}" target="_blank" rel="noopener">Gate Learn</a>, read 1 Dec 2026.</p>

<h2>Funding on OKX and Gate</h2>
<p>Funding is the payment between long and short holders that keeps a perpetual contract close to the spot price. On the default schedule, both exchanges settle at 00:00, 08:00 and 16:00 UTC. Gate also runs some contracts on a 4-hour cycle, and says a contract can move to hourly settlement when its rate hits the limit. OKX says intervals can be 1, 2 or 4 hours on some contracts, and its formula includes a 0.01% interest-rate component.</p>
<p>Both exchanges say they keep none of it: the payment goes from one side of the market to the other. That is also why no rebate applies to funding on either venue. For a position held for days, the live funding rate on the contract page can matter more than the rebate gap in the table above. The <a href="how-funding-fees-work.html">funding fees guide</a> shows the arithmetic.</p>
<p class="src">Funding: <a href="{OKX_FUND}" target="_blank" rel="noopener">OKX perpetual funding fee mechanism</a> (updated 28 Oct 2026, read 1 Dec 2026) and <a href="{G_FUND}" target="_blank" rel="noopener">Gate: Futures Funding Rate and Funding Fee Overview</a> (checked 26 Nov 2026).</p>

<h2>So which one?</h2>
<p>With no rebate, these two cost exactly the same at the entry level. With {config['brand']}'s rebates, {"<b>" + cheaper21 + "</b> is slightly cheaper, by " + s21(abs(fo21 - fg21)) + " per " + s21(10000) + " taker fill" if cheaper21 else "they still cost the same"}. That gap is real but small, and it should rarely decide the question on its own.</p>
<p>What usually decides it: whether the exchange serves your country, whether it lists the contracts you trade (Gate is known for a long tail of altcoin perpetuals; OKX for deep BTC and ETH books plus options in the same account), and which app you trust when a position moves against you. If you already know one of them well, there is no fee reason to move. For more depth, read our <a href="okx-futures-fees.html">OKX futures fees guide</a> and <a href="gate-futures-fees.html">Gate futures fees guide</a>, see <a href="okx-vs-bitget-futures-fees.html">OKX vs Bitget</a> and <a href="okx-vs-bingx-futures-fees.html">OKX vs BingX</a>, or compare every venue in the <a href="../index.html#venues">exchange ranking</a> and the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p><a href="{sign21o}" target="_blank" rel="sponsored nofollow noopener">Sign up to OKX ({ro21}% back)</a> or <a href="{sign21g}" target="_blank" rel="sponsored nofollow noopener">sign up to Gate ({rg21}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>OKX website: hover over the profile option, or open Profile &gt; Personal info and use the copy button; app: open the menu, then User Center. Gate website: click your avatar at the top right, the UID is the first row of Personal Information Overview; app: tap your avatar at the top left, then the top of the page to open User Center.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "Gate + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">UID steps in more detail: <a href="okx-uid.html">How to find your OKX UID</a> · <a href="gate-uid.html">How to find your Gate UID</a>. Account pages: <a href="../exchanges/okx.html">OKX referral page</a> · <a href="../exchanges/gate.html">Gate referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">OKX and Gate each decide which countries they serve, and OKX operates through regional entities with different products, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs21 = [
        ("Is OKX or Gate cheaper for futures trading?",
         f"At the entry level they charge the same: {pct(O_MAKER)} maker and {pct(O_TAKER)} taker on USDT perpetuals (read on 1 December 2026 on each exchange's own pages). With {config['brand']}'s rebates, {ro21}% on OKX and {rg21}% on Gate, the effective taker rate is {p21(on21_t)} on OKX and {p21(gn21_t)} on Gate, a difference of {s21(abs(fo21 - fg21))} per {s21(10000)} taker fill."),
        ("Does leverage change the fee on OKX or Gate?",
         "Not the rate. Both exchanges charge the fee on the full position value, so higher leverage on the same margin means a bigger position and a bigger fee in dollars. Gate's help centre states the fee applies regardless of leverage and is taken from the position margin."),
        ("Can I get the rebate on an OKX or Gate account I already have?",
         f"No. The referral is attached when an account is created, so the {config['brand']} rebate applies only to a new account opened through our link. On that account, {ro21}% of your OKX futures fees or {rg21}% of your Gate futures fees come back in USDT every Monday."),
    ]
    out.append(dict(
        slug="okx-vs-gate-futures-fees",
        venue=xg21 if cheaper21 == "Gate" else xo21,
        title=f"OKX vs Gate Futures Fees 2026: Same 0.02%/0.05%, Different Rebates | {config['brand']}",
        h1="OKX vs Gate: <em>the same fee table, a different bill.</em>",
        crumb="OKX vs Gate fees",
        desc=(f"OKX vs Gate futures fees: both {pct(O_MAKER)} maker / {pct(O_TAKER)} taker at entry level. "
              f"A month of trades in dollars, VIP and GT discounts, funding rules, and effective rates after {ro21}% / {rg21}% rebates."),
        lede=(f"Both charge {pct(O_MAKER)} maker and {pct(O_TAKER)} taker on USDT perpetuals for a new account. "
              "Here is what still differs: the rebate, VIP and GT discounts, and how funding settles."),
        published="2026-12-01", modified="2026-12-01", checked="1 Dec 2026",
        keyword="okx vs gate",
        body=body21, faqs=faqs21, signup=sign21g if cheaper21 == "Gate" else sign21o,
        side_big=p21(gn21_t if cheaper21 == "Gate" else on21_t),
        side_label=(f"Gate taker you effectively pay after the {rg21}% rebate (OKX: {p21(on21_t)})" if cheaper21 == "Gate"
                    else f"OKX taker you effectively pay after the {ro21}% rebate (Gate: {p21(gn21_t)})"),
    ))

    # ---- BTCC vs OKX futures fees (2026-12-02, 서이오) ----------------------------------------------------
    # Target query: "btcc vs okx" / "btcc vs okx fees" (12/2 SERP: tradingview broker-compare pages, tradersunion, OKX Learn
    # generic article — no page doing the dollar maths). No new numbers; 12/2 re-read was blocked (fetch permission), so each
    # figure keeps the date it was actually read:
    #  BTCC (C_FEE, checked 2026-11-29): VIP0 0.03/0.055, VIP1 0.025/0.05 (200 USDT value OR 500k futures 30d), VIP2 0.022/0.045;
    #    levels refresh daily 17:00 UTC; fee on full position value (C_ACAD 2026-07-23); funding every 8h, not kept (C_ACAD2 2026-06-03).
    #  OKX (read 2026-12-01): Lv1 0.02/0.05, liquidation at taker rate (OKX_CALC 2026-08-26, OKX_RULES_US 2026-09-09),
    #    Regular row unchanged by VIPN (2026-03-24), funding 00/08/16 UTC default, 1/2/4h possible, 0.01% interest, no fee (OKX_FUND).
    #  BTCC liquidation fee rule not verified -> not stated.
    xo22, xc22 = V["okx"], V["btcc"]
    assert (xo22["maker"], xo22["taker"]) == (O_MAKER, O_TAKER), "OKX fee in VENUES no longer matches the verified guide numbers"
    assert (xc22["maker"], xc22["taker"]) == (C0_M, C0_T), "BTCC fee in VENUES no longer matches the verified VIP 0 numbers"
    ro22, rc22 = xo22["rebate"], xc22["rebate"]
    sign22o = link(xo22, "guide-btcc-vs-okx")
    sign22c = link(xc22, "guide-btcc-vs-okx")
    C1_M, C1_T = 0.025, 0.05
    def s22(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p22(x):
        return pct(round(x, 4)) if round(x, 4) * 1000 == int(round(x, 4) * 1000) else (f"{round(x, 4):.4f}".rstrip("0") + "%")
    pos22, n22 = 5000, 20
    def leg22(m, t, k):
        return m * k + t * (2 - k)
    rows22 = ""
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        o_ = pos22 * leg22(O_MAKER, O_TAKER, k) / 100 * n22
        c_ = pos22 * leg22(C0_M, C0_T, k) / 100 * n22
        rows22 += (f"<tr><td>{h}</td><td>{s22(o_)}</td><td>{s22(o_ * (1 - ro22 / 100))}</td>"
                   f"<td>{s22(c_)}</td><td>{s22(c_ * (1 - rc22 / 100))}</td></tr>")
    on22_t, on22_m = O_TAKER * (1 - ro22 / 100), O_MAKER * (1 - ro22 / 100)
    cn22_t, cn22_m = C0_T * (1 - rc22 / 100), C0_M * (1 - rc22 / 100)
    c1n22_t, c1n22_m = C1_T * (1 - rc22 / 100), C1_M * (1 - rc22 / 100)
    fill22 = 10000
    fo22, fc22 = fill22 * on22_t / 100, fill22 * cn22_t / 100
    mid_o22 = pos22 * leg22(O_MAKER, O_TAKER, 1) / 100 * n22 * (1 - ro22 / 100)
    mid_c22 = pos22 * leg22(C0_M, C0_T, 1) / 100 * n22 * (1 - rc22 / 100)
    cheaper22 = "BTCC" if cn22_t < on22_t else ("OKX" if on22_t < cn22_t else None)
    body22 = f"""
<h2>The short version</h2>
<p>On the published fee tables, OKX is the cheaper of the two. A new OKX account pays <b>{pct(O_MAKER)} maker and {pct(O_TAKER)} taker</b> on USDT-margined perpetual futures. A new BTCC account starts at VIP 0, which is <b>{pct(C0_M)} maker and {pct(C0_T)} taker</b>. On a {s22(fill22)} market order, that is {s22(fill22 * O_TAKER / 100)} on OKX against {s22(fill22 * C0_T / 100)} on BTCC.</p>
<p>The order flips once a rebate is counted. Through {config['brand']}, {rc22}% of your BTCC futures fees and {ro22}% of your OKX futures fees come back in USDT every Monday. After that, the taker rate you effectively pay is <b>{p22(cn22_t)} on BTCC</b> and <b>{p22(on22_t)} on OKX</b>, or {s22(fc22)} against {s22(fo22)} on the same {s22(fill22)} fill. Maker orders end up level: {p22(cn22_m)} on both.</p>
<p class="src">Sources: <a href="{C_FEE}" target="_blank" rel="noopener">BTCC VIP requirements and fee rates</a> (checked 29 Nov 2026) and <a href="{OKX_CALC}" target="_blank" rel="noopener">OKX: How are futures trading fees calculated?</a> (updated 26 Aug 2026, read 1 Dec 2026). Fee tables change, and OKX runs regional entities with their own terms, so the rate in your logged-in order panel is the one that applies.</p>

<h2>Entry-level fees side by side</h2>
<p>Both exchanges work out the fee on the full position value, not on the margin you post. BTCC's academy gives the example of a {s22(10000)} position opened at 20x with {s22(500)} of collateral: the fee is still charged on {s22(10000)}. OKX writes the same rule as contract value × number of contracts × price × fee rate. Leverage does not change the rate; it only changes how big a position the same margin can open.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>USDT perpetuals</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>OKX (Lv1 / Regular)</td><td>{pct(O_MAKER)}</td><td>{pct(O_TAKER)}</td><td>{ro22}%</td><td>{p22(on22_m)}</td><td>{p22(on22_t)}</td></tr>
    <tr><td>BTCC (VIP 0)</td><td>{pct(C0_M)}</td><td>{pct(C0_T)}</td><td>{rc22}%</td><td>{p22(cn22_m)}</td><td>{p22(cn22_t)}</td></tr>
    <tr><td>BTCC (VIP 1)</td><td>{pct(C1_M)}</td><td>{pct(C1_T)}</td><td>{rc22}%</td><td>{p22(c1n22_m)}</td><td>{p22(c1n22_t)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). BTCC fee basis from <a href="{C_ACAD}" target="_blank" rel="noopener">BTCC Academy</a> (updated 23 Jul 2026, checked 29 Nov 2026).</p>
<p>The BTCC VIP 1 row matters more than it looks. BTCC moves an account to VIP 1 when its estimated value reaches <b>200 USDT</b>, or after 500,000 USDT of futures volume in 30 days; meeting either is enough, and levels refresh daily at 17:00 UTC. A trader who keeps a few hundred dollars on the exchange is therefore on {pct(C1_M)} / {pct(C1_T)}, the same taker rate as OKX's entry level before any rebate. OKX's Regular level covers anyone under $5 million of 30-day futures volume, with the level set by assets or volume, whichever is better for you.</p>
<p class="src">OKX levels from the <a href="{OKX_RULES_US}" target="_blank" rel="noopener">OKX Trading Fee Rules FAQ</a> (updated 9 Sep 2026) and <a href="{OKX_VIPN}" target="_blank" rel="noopener">VIP threshold notice</a> (24 Mar 2026), read 1 Dec 2026.</p>

<h2>A month of trading on each</h2>
<p>Take a trader who opens and closes a {s22(pos22)} position {n22} times a month, for example {s22(500)} of margin at 10x. That is {s22(pos22 * 2 * n22)} of monthly volume, well inside OKX's Regular level and below BTCC's 500,000 volume route, so we use BTCC VIP 0 here to keep the comparison strict.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>OKX list</th><th>OKX after {ro22}%</th><th>BTCC VIP 0 list</th><th>BTCC after {rc22}%</th></tr></thead>
  <tbody>{rows22}</tbody>
</table></div>
<p class="src">Arithmetic on the entry rates above. Funding, slippage, promotions and VIP upgrades are not included. It shows costs only and is not a forecast of anyone's trading.</p>
<p>Three things stand out. Before any rebate, OKX is cheaper on every row. After the rebate, BTCC is cheaper whenever a market order is involved, by {s22(mid_o22 - mid_c22)} a month on the middle row, which is how most people actually trade: patient on the way in, a market order or stop on the way out. And on the bottom row, where both legs are limit orders, the two come out the same. If you trade almost entirely with resting orders, the rebate gap disappears and other things should decide. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders count as which.</p>

<h2>Funding on BTCC and OKX</h2>
<p>Funding is the payment between long and short holders that keeps a perpetual close to the spot price. Both exchanges settle it every eight hours by default. OKX names the times, 00:00, 08:00 and 16:00 UTC, and says some contracts can switch to 1, 2 or 4-hour intervals; its formula includes a 0.01% interest-rate component. BTCC describes funding as a charge longs and shorts pay each other every eight hours.</p>
<p>Both say the exchange keeps none of it, which is also why no rebate applies to funding on either. For trades that last minutes or hours, the trading fee is the bigger, more predictable cost. For positions held over many funding times, check the live rate on the contract page before opening. The <a href="how-funding-fees-work.html">funding fees guide</a> shows the arithmetic.</p>
<p class="src">Funding: <a href="{OKX_FUND}" target="_blank" rel="noopener">OKX perpetual funding fee mechanism</a> (updated 28 Oct 2026, read 1 Dec 2026) and <a href="{C_ACAD2}" target="_blank" rel="noopener">BTCC Academy: About BTCC fees</a> (updated 3 Jun 2026, checked 29 Nov 2026). OKX also says a forced liquidation is charged at the current taker rate.</p>

<h2>So which one?</h2>
<p>If you are not using a rebate, OKX's entry rate is lower than BTCC's VIP 0, and level with BTCC's VIP 1 on taker. With {config['brand']}'s rebates, {"<b>" + cheaper22 + "</b> works out cheaper for taker fills, by " + s22(abs(fo22 - fc22)) + " per " + s22(fill22) if cheaper22 else "the two cost the same for taker fills"}, and the two are level for maker fills.</p>
<p>Fees are rarely the whole decision. OKX is a large venue with deep BTC and ETH books, options and spot in the same account. BTCC is a smaller, futures-focused venue whose VIP table rewards simply keeping a modest balance on the exchange. Check which one serves your country, whether it lists the contracts you trade, and which app you are comfortable using when a position moves fast. For more depth, read the <a href="btcc-futures-fees.html">BTCC futures fees guide</a> and <a href="okx-futures-fees.html">OKX futures fees guide</a>, see <a href="btcc-vs-bitunix-futures-fees.html">BTCC vs Bitunix</a> and <a href="okx-vs-bitget-futures-fees.html">OKX vs Bitget</a>, or compare every venue in the <a href="../index.html#venues">exchange ranking</a> and the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p><a href="{sign22c}" target="_blank" rel="sponsored nofollow noopener">Sign up to BTCC ({rc22}% back)</a> or <a href="{sign22o}" target="_blank" rel="sponsored nofollow noopener">sign up to OKX ({ro22}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>BTCC: open your account profile in the app or on the website; the UID is the account number shown there. OKX website: hover over the profile option, or open Profile &gt; Personal info and use the copy button; app: open the menu, then User Center.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "BTCC + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">More on each account: <a href="../exchanges/btcc.html">BTCC referral page</a> · <a href="../exchanges/okx.html">OKX referral page</a> · <a href="okx-uid.html">How to find your OKX UID</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">BTCC and OKX each decide which countries they serve, and OKX operates through regional entities with different products, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs22 = [
        ("Is BTCC or OKX cheaper for futures trading?",
         f"At list price, OKX: {pct(O_MAKER)} maker / {pct(O_TAKER)} taker for a new account, against {pct(C0_M)} / {pct(C0_T)} at BTCC VIP 0 (BTCC table checked 29 November 2026, OKX read 1 December 2026). After {config['brand']}'s rebates, {rc22}% on BTCC and {ro22}% on OKX, the effective taker rate is {p22(cn22_t)} on BTCC and {p22(on22_t)} on OKX, and maker is {p22(cn22_m)} on both."),
        ("How do I get BTCC VIP 1 fees?",
         f"BTCC's table lists three routes and any one is enough: an estimated account value of 200 USDT, 500,000 USDT of futures volume in 30 days, or 100,000 USDT of spot volume in 30 days. VIP 1 is {pct(C1_M)} maker and {pct(C1_T)} taker, and levels refresh daily at 17:00 UTC."),
        ("Can I get the rebate on a BTCC or OKX account I already have?",
         f"No. The referral is attached when an account is created, so the {config['brand']} rebate applies only to a new account opened through our link. On that account, {rc22}% of your BTCC futures fees or {ro22}% of your OKX futures fees come back in USDT every Monday. Funding payments are not rebated."),
    ]
    out.append(dict(
        slug="btcc-vs-okx-futures-fees",
        venue=xc22 if cheaper22 == "BTCC" else xo22,
        title=f"BTCC vs OKX Futures Fees 2026: List Price vs After-Rebate Cost | {config['brand']}",
        h1="BTCC vs OKX: <em>cheaper on paper is not cheaper on the bill.</em>",
        crumb="BTCC vs OKX fees",
        desc=(f"BTCC vs OKX futures fees: OKX {pct(O_MAKER)}/{pct(O_TAKER)} vs BTCC VIP 0 {pct(C0_M)}/{pct(C0_T)}. "
              f"A month of trades in dollars, BTCC's 200 USDT VIP 1 route, funding, and rates after {rc22}% / {ro22}% rebates."),
        lede=(f"OKX charges less at list price. After a {rc22}% rebate on BTCC and {ro22}% on OKX, the taker fee you actually pay flips. "
              "Here are the numbers, per trade and per month."),
        published="2026-12-02", modified="2026-12-02", checked="29 Nov–1 Dec 2026",
        keyword="btcc vs okx",
        body=body22, faqs=faqs22, signup=sign22c if cheaper22 == "BTCC" else sign22o,
        side_big=p22(cn22_t if cheaper22 == "BTCC" else on22_t),
        side_label=(f"BTCC taker you effectively pay after the {rc22}% rebate (OKX: {p22(on22_t)})" if cheaper22 == "BTCC"
                    else f"OKX taker you effectively pay after the {ro22}% rebate (BTCC: {p22(cn22_t)})"),
    ))

    # ---- Bitget vs Bitunix futures fees (2026-12-02, 서이오) ------------------------------------------------
    # Target query: "bitget vs bitunix" / "bitunix vs bitget" (SERP 12/2: airdropalert, cryptowinrate, iseoptions,
    #  Bitget Academy self-comparison - no dollar-per-month page).
    # No new numbers. 12/2 re-read of both official pages was blocked (fetch permission), so each fact keeps its check date:
    #  Bitget standard futures 0.02% / 0.06%, VIP by volume/assets/BGB, funding every 8 hours (Trading Fees FAQ updated 2026-08-20,
    #   checked 2026-11-03 and 2026-11-23); Bitget UID steps (support article dated 2026-01-30, checked 2026-11-19/23).
    #  Bitunix (U_FEE dated 2026-09-07, checked 2026-11-26): VIP0 0.02/0.06, VIP1 0.02/0.05 by meeting any one of
    #   1,000 USDT balance / 1,000,000 USDT 30d futures / 100,000 USDT 30d spot; funding (U_TERMS, checked 2026-11-26):
    #   typically 8h at 00/08/16 UTC+8, some low-liquidity pairs hourly.
    #  Bitget VIP thresholds and rates not verified -> not stated. No official Bitunix UID article -> generic wording.
    xg23, xu23 = V["bitget"], V["bitunix"]
    assert (xg23["maker"], xg23["taker"]) == (MAKER, TAKER), "Bitget fee in VENUES no longer matches the verified guide numbers"
    assert (xu23["maker"], xu23["taker"]) == (U_MAKER, U_TAKER), "Bitunix fee in VENUES no longer matches the verified guide numbers"
    rg23, ru23 = xg23["rebate"], xu23["rebate"]
    sign23g, sign23u = link(xg23, "guide-bitget-vs-bitunix"), link(xu23, "guide-bitget-vs-bitunix")
    def s23(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos23, n23 = 8000, 25
    def leg23(m, t, k): return m * k + t * (2 - k)  # k = maker legs in a round trip
    hab23 = [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]
    rows23 = ""
    for h, k in hab23:
        g_, u_ = pos23 * leg23(MAKER, TAKER, k) / 100 * n23, pos23 * leg23(U_MAKER, U_TAKER, k) / 100 * n23
        rows23 += (f"<tr><td>{h}</td><td>{s23(g_)}</td><td>{s23(g_ * (1 - rg23 / 100))}</td>"
                   f"<td>{s23(u_)}</td><td>{s23(u_ * (1 - ru23 / 100))}</td></tr>")
    gn_t, gn_m, un23_t, un23_m = net(TAKER, rg23), net(MAKER, rg23), net(U_TAKER, ru23), net(U_MAKER, ru23)
    fill23 = pos23 * TAKER / 100                      # one taker fill, same list price on both
    g_fill_n, u_fill_n = fill23 * (1 - rg23 / 100), fill23 * (1 - ru23 / 100)
    mo23 = pos23 * TAKER * 2 / 100 * n23             # market both ways, list price (same on both)
    save23 = mo23 * (1 - rg23 / 100) - mo23 * (1 - ru23 / 100)
    u1_23 = 0.05                                      # Bitunix VIP 1 taker
    u1n23 = net(u1_23, ru23)
    def p23(x):
        x = round(x, 4)
        return pct(x) if x * 1000 == int(x * 1000) else (f"{x:.4f}".rstrip("0") + "%")
    same_list = (MAKER, TAKER) == (U_MAKER, U_TAKER)
    cheaper23 = "Bitunix" if un23_t < gn_t else ("Bitget" if gn_t < un23_t else None)
    body23 = f"""
<h2>The short version</h2>
<p>{"On a standard account, Bitget and Bitunix charge exactly the same for perpetual futures" if same_list else "The two standard fee schedules are close"}: <b>{pct(MAKER)} for maker orders and {pct(TAKER)} for taker orders</b>{"" if same_list else f" on Bitget, {pct(U_MAKER)} / {pct(U_TAKER)} on Bitunix"}. If you compare the two on the published rates alone, there is nothing to choose between them, which is probably why most "Bitget vs Bitunix" pages end up talking about app design and coin listings instead.</p>
<p>The difference shows up after the fee is paid. Through {config['brand']}, {ru23}% of your Bitunix futures fees come back every week, against {rg23}% on Bitget. That turns an identical {pct(TAKER)} taker rate into an effective <b>{pct(un23_t)} on Bitunix</b> and <b>{pct(gn_t)} on Bitget</b>. Bitunix also has a cheaper VIP 1 tier that you can reach by simply holding 1,000 USDT in the account. Both points are worked through in dollars below.</p>
<p class="src">Rates from the <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a> (updated 20 Aug 2026, checked 23 Nov 2026) and <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix: Bitunix Fees 2026</a> (page dated 7 Sep 2026, checked 26 Nov 2026). The rate shown in your own logged-in account always takes precedence over this page.</p>

<h2>Standard fees side by side</h2>
<p>Both exchanges work out the fee the same way: order value times the fee rate, charged once when you open a position and again when you close it. Order value means the full position, leverage included. A {s23(800)} margin at 10× is a {s23(pos23)} position, and the fee is charged on the {s23(pos23)}.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Standard account</th><th>Maker</th><th>Taker</th><th>Taker after rebate</th></tr></thead>
  <tbody>
    <tr><td>Bitget (standard, {rg23}% back)</td><td>{pct(MAKER)}</td><td>{pct(TAKER)}</td><td>{pct(gn_t)}</td></tr>
    <tr><td>Bitunix (VIP 0, {ru23}% back)</td><td>{pct(U_MAKER)}</td><td>{pct(U_TAKER)}</td><td>{pct(un23_t)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for each exchange.</p>
<p>In dollars, one {s23(pos23)} taker fill costs {s23(fill23)} at list price on either exchange. After the weekly rebate, that is {s23(g_fill_n)} on Bitget and {s23(u_fill_n)} on Bitunix. Maker fills follow the same pattern: {pct(gn_m)} effective on Bitget, {pct(un23_m)} on Bitunix.</p>

<h2>One month of trading on each</h2>
<p>Take one trader with a {s23(pos23)} position, opened and closed {n23} times in a month, and run it through three order habits on both exchanges at the standard level.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Bitget fees</th><th>Bitget after {rg23}%</th><th>Bitunix fees</th><th>Bitunix after {ru23}%</th></tr></thead>
  <tbody>{rows23}</tbody>
</table></div>
<p class="src">Arithmetic on the standard rates above. Funding, slippage, VIP discounts and promotions are not included. This shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>Read across any row and the fee columns match, because the list prices match. The rebate columns do not. With market orders both ways, the month costs {s23(mo23)} in fees on either venue, and the rebate difference alone is worth {s23(save23)}. Read down the rows and you see the bigger lever: going from market orders to limit orders on both legs cuts the bill by two thirds before any rebate, because the maker rate is a third of the taker rate on both exchanges. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders count as which, including when a limit order still fills as a taker.</p>

<h2>VIP levels and the 1,000 USDT shortcut</h2>
<p>Bitunix publishes its VIP table on the same fee page. <b>VIP 1</b> keeps the {pct(U_MAKER)} maker rate and lowers taker to {pct(u1_23)}. You qualify by meeting <b>any one</b> of three conditions: 1,000,000 USDT of futures volume in 30 days, 100,000 USDT of spot volume in 30 days, or a 1,000 USDT account balance. The balance route is the unusual one. A trader who keeps a four-figure balance on Bitunix anyway reaches VIP 1 without trading more, and after the {ru23}% rebate that taker rate becomes {p23(u1n23)}.</p>
<p>Bitget also lowers fees as you move up its VIP levels, which its FAQ says depend on trading volume, assets or BGB holdings. We have not reproduced Bitget's tier thresholds or VIP rates here because we did not confirm the current table on Bitget's own pages for this guide. If you expect to trade in size, open the live VIP page in your Bitget account and compare it with the rebate. The two work differently: a VIP discount lowers the rate you pay, while the rebate returns a share of whatever you did pay, so a lower VIP rate means a smaller rebate in dollars but a lower total cost.</p>
<p class="src">Bitunix VIP figures from <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix's fee and VIP page</a> (dated 7 Sep 2026), checked 26 Nov 2026. Bitget VIP basis from the <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a>, checked 23 Nov 2026. Programmes change; check before relying on a tier.</p>

<h2>Funding is separate on both</h2>
<p>Perpetual futures carry funding, a payment between long and short holders that keeps the contract price close to spot. Bitget's FAQ says funding is exchanged every 8 hours. Bitunix says its funding typically settles every 8 hours, at 00:00, 08:00 and 16:00 UTC+8, and that some low-liquidity pairs may settle every hour. On both, the amount is your position value times the live funding rate; when the rate is positive, longs pay shorts.</p>
<p>Funding goes from trader to trader, not to the exchange, so no rebate applies to it on either venue. If you hold positions across several settlements, check the live rate and countdown on the contract page before you open. Our <a href="how-funding-fees-work.html">funding fees guide</a> walks through the formula.</p>
<p class="src">Funding: <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a> (checked 3 Nov 2026) and <a href="{U_TERMS}" target="_blank" rel="noopener">Bitunix Academy: futures page terms</a> (checked 26 Nov 2026).</p>

<h2>So which one?</h2>
<p>On fees alone, {f"{cheaper23} comes out cheaper once the rebate is counted, on every order habit, because the list prices are identical and the rebate share is larger" if cheaper23 else "the two come out level once the rebate is counted"}. The gap is a few cents per trade, not a reason to abandon a platform you already know well. It matters most for traders who use market orders heavily, since that is where the dollar amounts are largest.</p>
<p>Fees are not the only test. Check that the exchange serves your country, lists the pairs you trade, and supports the order types you rely on, such as post-only limits and reduce-only stops. For each exchange in depth, read our <a href="bitget-futures-fees.html">Bitget futures fees guide</a> and <a href="bitunix-futures-fees.html">Bitunix futures fees guide</a>, or compare every venue by the taker fee left after the rebate in the <a href="../index.html#venues">exchange ranking</a>. The <a href="../tools/futures-fee-calculator.html">futures fee calculator</a> takes your own size and trade count.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p><a href="{sign23u}" target="_blank" rel="sponsored nofollow noopener">Sign up to Bitunix ({ru23}% back)</a> or <a href="{sign23g}" target="_blank" rel="sponsored nofollow noopener">sign up to Bitget ({rg23}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account, not one you already have.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>Bitget website: hover over the profile icon in the top-right corner and click the UID to copy it. Bitget app: tap the profile icon at the top left of the Home page, then Profile. Bitunix: open your profile in the app or on the website; the UID is the account number shown there.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "Bitunix + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">Bitget UID steps from <a href="{UID_URL}" target="_blank" rel="noopener">Bitget: How to Check Your Bitget Account UID</a> (dated 30 Jan 2026), checked 23 Nov 2026. More: <a href="../exchanges/bitunix.html">Bitunix referral page</a> · <a href="../exchanges/bitget.html">Bitget referral page</a> · <a href="bitget-uid.html">How to find your Bitget UID</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Bitget and Bitunix each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs23 = [
        ("Is Bitget or Bitunix cheaper for futures trading?",
         f"At list price they are the same: {pct(MAKER)} maker and {pct(TAKER)} taker on a standard account at both. After {config['brand']}'s rebates ({ru23}% on Bitunix, {rg23}% on Bitget), the effective taker rate is {pct(un23_t)} on Bitunix and {pct(gn_t)} on Bitget, so Bitunix costs less per trade. Rates from each exchange's own fee page, checked November 2026."),
        ("How do I get Bitunix VIP 1 fees?",
         f"Bitunix's fee page lists three ways, and meeting any one is enough: a 1,000 USDT account balance, 1,000,000 USDT of futures volume in 30 days, or 100,000 USDT of spot volume in 30 days. VIP 1 lowers the futures taker rate to {pct(u1_23)} while maker stays {pct(U_MAKER)}."),
        ("Does the rebate cover funding fees on Bitget or Bitunix?",
         "No. Funding is paid between long and short holders, usually every 8 hours on both exchanges (some low-liquidity Bitunix pairs settle hourly). It does not go to the exchange as a fee, so only trading fees are rebated."),
    ]
    out.append(dict(
        slug="bitget-vs-bitunix-futures-fees",
        venue=xu23 if cheaper23 != "Bitget" else xg23,
        title=f"Bitget vs Bitunix Futures Fees 2026: Same List Price, Different Bill | {config['brand']}",
        h1="Bitget vs Bitunix: <em>the same fee, until the rebate.</em>",
        crumb="Bitget vs Bitunix fees",
        desc=(f"Bitget vs Bitunix futures fees: both {pct(MAKER)} maker / {pct(TAKER)} taker at standard level. A month of trades in dollars, "
              f"Bitunix's 1,000 USDT VIP 1 route, funding, and rates after {rg23}% / {ru23}% rebates."),
        lede=(f"Both exchanges list {pct(MAKER)} maker and {pct(TAKER)} taker on a standard account. After a {ru23}% rebate on Bitunix and {rg23}% on Bitget, "
              "the fee you actually pay is not the same. Here is the gap per trade and per month."),
        published="2026-12-02", modified="2026-12-02", checked="3–26 Nov 2026",
        keyword="bitget vs bitunix",
        body=body23, faqs=faqs23, signup=sign23u if cheaper23 != "Bitget" else sign23g,
        side_big=pct(un23_t if cheaper23 != "Bitget" else gn_t),
        side_label=(f"Bitunix taker you effectively pay after the {ru23}% rebate (Bitget: {pct(gn_t)})" if cheaper23 != "Bitget"
                    else f"Bitget taker you effectively pay after the {rg23}% rebate (Bitunix: {pct(un23_t)})"),
    ))

    # ---- BTCC vs BingX futures fees (2026-12-03, 서이오) ------------------------------------------------
    # Target query: "btcc vs bingx" / "bingx vs btcc fees" (12/3 SERP: medium 3-way blog, tradingview/sourceforge broker
    #  compare pages, tradersunion — no page doing the dollar maths after rebates).
    # No new numbers. 12/3 re-read of both official pages was blocked (fetch permission), so each fact keeps its check date:
    #  BTCC (C_FEE, checked 2026-11-29): VIP0 0.03/0.055, VIP1 0.025/0.05 (200 USDT value OR 500k futures 30d), levels refresh
    #   daily 17:00 UTC; fee on full position value (C_ACAD, 2026-07-23); funding every 8h between traders (C_ACAD2, 2026-06-03).
    #  BingX (B_FEE, checked 2026-11-25): 0.02/0.05, VIP discount mentioned without a table, funding 00/08/16 UTC+8,
    #   rate clamped -0.3%..0.3%, liquidation at Margin Rate <= 0.5% MMR + taker rate; UID steps (B_UID, checked 2026-11-27).
    #  BingX VIP thresholds and BTCC liquidation fee rule not verified -> not stated.
    xc24, xb24 = V["btcc"], V["bingx"]
    assert (xc24["maker"], xc24["taker"]) == (C0_M, C0_T), "BTCC fee in VENUES no longer matches the verified VIP 0 numbers"
    assert (xb24["maker"], xb24["taker"]) == (B_MAKER, B_TAKER), "BingX fee in VENUES no longer matches the verified guide numbers"
    rc24, rb24 = xc24["rebate"], xb24["rebate"]
    sign24c, sign24b = link(xc24, "guide-btcc-vs-bingx"), link(xb24, "guide-btcc-vs-bingx")
    def s24(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p24(x):
        x = round(x, 4)
        return pct(x) if x * 1000 == int(x * 1000) else (f"{x:.4f}".rstrip("0") + "%")
    pos24, n24 = 10000, 20
    def leg24(m, t, k): return m * k + t * (2 - k)  # k = maker legs in a round trip
    rows24 = ""
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        c_ = pos24 * leg24(C0_M, C0_T, k) / 100 * n24
        b_ = pos24 * leg24(B_MAKER, B_TAKER, k) / 100 * n24
        rows24 += (f"<tr><td>{h}</td><td>{s24(c_)}</td><td>{s24(c_ * (1 - rc24 / 100))}</td>"
                   f"<td>{s24(b_)}</td><td>{s24(b_ * (1 - rb24 / 100))}</td></tr>")
    cn24_t, cn24_m = net(C0_T, rc24), net(C0_M, rc24)
    c1n24_t, c1n24_m = net(C1_T, rc24), net(C1_M, rc24)
    bn24_t, bn24_m = net(B_TAKER, rb24), net(B_MAKER, rb24)
    # share of maker fills at which the two effective costs meet (after rebates)
    d_t, d_m = bn24_t - cn24_t, cn24_m - bn24_m
    cross24 = d_t / (d_t + d_m) if d_t > 0 and d_m > 0 else None
    fill24 = pos24 * C0_T / 100, pos24 * B_TAKER / 100
    fill24n = pos24 * cn24_t / 100, pos24 * bn24_t / 100
    mid24 = (pos24 * leg24(C0_M, C0_T, 1) / 100 * n24 * (1 - rc24 / 100), pos24 * leg24(B_MAKER, B_TAKER, 1) / 100 * n24 * (1 - rb24 / 100))
    cheaper24 = "BTCC" if cn24_t < bn24_t else ("BingX" if bn24_t < cn24_t else None)
    body24 = f"""
<h2>The short version</h2>
<p>At list price, BingX is the cheaper of the two on every kind of order. A standard BingX account pays <b>{pct(B_MAKER)} maker and {pct(B_TAKER)} taker</b> on perpetual futures. A new BTCC account starts at VIP 0, which is <b>{pct(C0_M)} maker and {pct(C0_T)} taker</b>. On a {s24(pos24)} market order that is {s24(fill24[1])} on BingX against {s24(fill24[0])} on BTCC.</p>
<p>Count the rebate and the picture changes for taker orders. Through {config['brand']}, {rc24}% of your BTCC futures fees and {rb24}% of your BingX futures fees come back in USDT every Monday. The taker rate you effectively pay becomes <b>{p24(cn24_t)} on BTCC</b> and <b>{p24(bn24_t)} on BingX</b>, or {s24(fill24n[0])} against {s24(fill24n[1])} on the same {s24(pos24)} fill. Maker orders stay slightly cheaper on BingX: {p24(bn24_m)} against {p24(cn24_m)}.</p>
<p class="src">Sources: <a href="{C_FEE}" target="_blank" rel="noopener">BTCC VIP requirements and fee rates</a> (checked 29 Nov 2026) and <a href="{B_FEE}" target="_blank" rel="noopener">BingX: Perpetual Futures Fee Schedule</a> (checked 25 Nov 2026). A re-read on 3 Dec 2026 was not possible from our side, so each figure carries the date we actually read it. The rate in your own logged-in order panel always takes precedence.</p>

<h2>Fees side by side, before and after the rebate</h2>
<p>Both exchanges charge the fee on the full position value, not on the margin you post. BTCC's academy uses the example of a {s24(10000)} position opened at 20x with {s24(500)} of collateral, and the fee is still worked out on {s24(10000)}. You pay once when you open and once when you close.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>BingX (standard)</td><td>{pct(B_MAKER)}</td><td>{pct(B_TAKER)}</td><td>{rb24}%</td><td>{p24(bn24_m)}</td><td>{p24(bn24_t)}</td></tr>
    <tr><td>BTCC (VIP 0)</td><td>{pct(C0_M)}</td><td>{pct(C0_T)}</td><td>{rc24}%</td><td>{p24(cn24_m)}</td><td>{p24(cn24_t)}</td></tr>
    <tr><td>BTCC (VIP 1)</td><td>{pct(C1_M)}</td><td>{pct(C1_T)}</td><td>{rc24}%</td><td>{p24(c1n24_m)}</td><td>{p24(c1n24_t)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms. BTCC fee basis from <a href="{C_ACAD}" target="_blank" rel="noopener">BTCC Academy</a> (updated 23 Jul 2026, checked 29 Nov 2026).</p>
<p>Look at the BTCC VIP 1 row. BTCC moves an account to VIP 1 once its estimated value reaches <b>200 USDT</b>, or after 500,000 USDT of futures volume in 30 days; either one is enough, and levels refresh daily at 17:00 UTC. At VIP 1 the list taker rate is {pct(C1_T)}, the same as BingX's standard rate, and after the rebate it is {p24(c1n24_t)} taker and {p24(c1n24_m)} maker, below BingX on both. BingX says VIP users get a trading fee discount, but its fee schedule page does not show the tiers, so we have not quoted any BingX VIP rate here.</p>

<h2>One month of trading on each</h2>
<p>Take a trader who opens and closes a {s24(pos24)} position {n24} times in a month, for example {s24(1000)} of margin at 10x. That is {s24(pos24 * 2 * n24)} of monthly volume, under BTCC's 500,000 volume route, so the table uses BTCC VIP 0 to keep the comparison strict. A trader holding 200 USDT or more on BTCC would pay less than shown.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>BTCC list</th><th>BTCC after {rc24}%</th><th>BingX list</th><th>BingX after {rb24}%</th></tr></thead>
  <tbody>{rows24}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, VIP discounts and promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>Read the list columns and BingX wins every row. Read the after-rebate columns and BTCC wins whenever a market order is involved, by {s24(mid24[1] - mid24[0])} a month on the middle row, which is how many people actually trade: a resting limit order to get in, a market order or stop to get out. On the bottom row, with limit orders on both legs, BingX stays a little cheaper.</p>
{f'<p>Where is the tipping point? With these rates and rebates, BTCC costs less until about <b>{cross24 * 100:.0f}% of your fills are maker fills</b>. Only a trader who almost never takes liquidity would pay less on BingX. If you are not sure of your own mix, look at last month\'s trade history: every stop-loss, liquidation and market close counts as a taker fill. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders count as which.</p>' if cross24 else ''}

<h2>Funding and liquidation</h2>
<p>Funding is the payment between long and short holders that keeps a perpetual close to the spot price. BingX settles it at 00:00, 08:00 and 16:00 UTC+8, which is 16:00, 00:00 and 08:00 UTC, and caps the rate between −0.3% and 0.3% per period. When the rate is positive, longs pay shorts. BTCC describes funding as a payment between longs and shorts every eight hours. On both, the money goes from trader to trader, not to the exchange, so no rebate applies to it. If you hold through several settlements, check the live rate and countdown on the contract page first; our <a href="how-funding-fees-work.html">funding fees guide</a> walks through the formula.</p>
<p>The taker rate also shows up in BingX's liquidation rule. Its fee schedule says a position is liquidated when the margin rate falls to the maintenance margin rate of 0.5% plus the taker fee rate. That is one more reason the taker rate is worth knowing even if you mostly use limit orders. We did not confirm BTCC's liquidation fee rule for this guide, so we leave it out rather than guess.</p>
<p class="src">Funding and liquidation: <a href="{B_FEE}" target="_blank" rel="noopener">BingX fee schedule</a> (checked 25 Nov 2026) and <a href="{C_ACAD2}" target="_blank" rel="noopener">BTCC Academy: About BTCC fees</a> (updated 3 Jun 2026, checked 29 Nov 2026).</p>

<h2>So which one?</h2>
<p>Without a rebate, BingX is the cheaper venue on paper, and level with BTCC VIP 1 on taker. With {config['brand']}'s rebates, {"<b>" + cheaper24 + "</b> costs less on taker fills, by " + s24(abs(fill24n[1] - fill24n[0])) + " per " + s24(pos24) if cheaper24 else "the two cost the same on taker fills"}, while BingX keeps a small edge on maker fills. For most mixed traders that makes BTCC the cheaper bill; for a strict limit-order trader the gap is a few cents either way.</p>
<p>Fees are one test among several. Check that the exchange serves your country, lists the contracts you trade, and supports the order types you rely on, such as post-only limits and reduce-only stops. For each exchange in depth, read the <a href="btcc-futures-fees.html">BTCC futures fees guide</a> and the <a href="bingx-futures-fees.html">BingX futures fees guide</a>, see <a href="btcc-vs-okx-futures-fees.html">BTCC vs OKX</a> and <a href="bitunix-vs-bingx-futures-fees.html">Bitunix vs BingX</a>, or compare every venue in the <a href="../index.html#venues">exchange ranking</a>. The <a href="../tools/futures-fee-calculator.html">futures fee calculator</a> takes your own size and trade count.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p><a href="{sign24c}" target="_blank" rel="sponsored nofollow noopener">Sign up to BTCC ({rc24}% back)</a> or <a href="{sign24b}" target="_blank" rel="sponsored nofollow noopener">sign up to BingX ({rb24}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account, not one you already have.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>BingX website: move the cursor over the profile icon in the top-right corner; the UID is in the dropdown with a copy icon. BingX app: tap the Profile icon in the upper-left corner; the UID is beside your avatar. BTCC: open your account profile in the app or on the website; the UID is the account number shown there.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "BTCC + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">BingX UID steps from <a href="{B_UID}" target="_blank" rel="noopener">BingX Tutorial: How to Find My UID?</a>, checked 27 Nov 2026. More: <a href="../exchanges/btcc.html">BTCC referral page</a> · <a href="../exchanges/bingx.html">BingX referral page</a> · <a href="bingx-uid.html">How to find your BingX UID</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">BTCC and BingX each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs24 = [
        ("Is BTCC or BingX cheaper for futures trading?",
         f"At list price BingX is cheaper: {pct(B_MAKER)} maker and {pct(B_TAKER)} taker, against {pct(C0_M)} and {pct(C0_T)} on a new BTCC account (VIP 0). After {config['brand']}'s rebates ({rc24}% on BTCC, {rb24}% on BingX), the effective taker rate is {p24(cn24_t)} on BTCC and {p24(bn24_t)} on BingX, so BTCC costs less on market orders while BingX stays slightly cheaper on limit orders ({p24(bn24_m)} vs {p24(cn24_m)}). Rates from each exchange's own fee page, checked November 2026."),
        ("How do I get BTCC VIP 1 fees?",
         f"BTCC's VIP table moves an account to VIP 1 once its estimated value reaches 200 USDT, or after 500,000 USDT of futures volume in 30 days. Either one is enough, and levels refresh daily at 17:00 UTC. VIP 1 pays {pct(C1_M)} maker and {pct(C1_T)} taker."),
        ("Does the rebate cover funding fees on BTCC or BingX?",
         "No. Funding is paid between long and short holders, every 8 hours on both exchanges, and does not go to the exchange as a fee. Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="btcc-vs-bingx-futures-fees",
        venue=xc24 if cheaper24 != "BingX" else xb24,
        title=f"BTCC vs BingX Futures Fees 2026: Maker, Taker & After-Rebate Cost | {config['brand']}",
        h1="BTCC vs BingX: <em>BingX is cheaper, until you count the rebate.</em>",
        crumb="BTCC vs BingX fees",
        desc=(f"BTCC vs BingX futures fees: BingX {pct(B_MAKER)}/{pct(B_TAKER)} vs BTCC VIP 0 {pct(C0_M)}/{pct(C0_T)}. "
              f"A month of trades in dollars, BTCC's 200 USDT VIP 1 route, funding, and rates after {rc24}% / {rb24}% rebates."),
        lede=(f"BingX charges less at list price on every order. After a {rc24}% rebate on BTCC and {rb24}% on BingX, "
              "market orders cost less on BTCC while limit orders stay a touch cheaper on BingX. Here is the gap per trade and per month."),
        published="2026-12-03", modified="2026-12-03", checked="25–29 Nov 2026",
        keyword="btcc vs bingx",
        body=body24, faqs=faqs24, signup=sign24c if cheaper24 != "BingX" else sign24b,
        side_big=p24(cn24_t if cheaper24 != "BingX" else bn24_t),
        side_label=(f"BTCC VIP 0 taker you effectively pay after the {rc24}% rebate (BingX: {p24(bn24_t)})" if cheaper24 != "BingX"
                    else f"BingX taker you effectively pay after the {rb24}% rebate (BTCC: {p24(cn24_t)})"),
    ))

    # ---- Bitget vs BTCC futures fees (2026-12-03 오후, 서이오) ------------------------------------------
    # Target query: "bitget vs btcc" / "btcc vs bitget fees" (12/3 SERP: Bitget Academy self-pages, coinstats/mitrade
    #  syndicated news piece, OKX Learn generic — no page doing the dollar maths after rebates).
    # No new numbers. 12/3 re-read of both official pages was blocked (fetch permission), so each fact keeps its check date:
    #  Bitget (FAQ_URL, updated 20 Aug 2026, checked 23 Nov 2026): standard 0.02/0.06, VIP by volume/assets/BGB, funding every 8h;
    #   UID steps (UID_URL, dated 30 Jan 2026, checked 23 Nov 2026).
    #  BTCC (C_FEE, checked 29 Nov 2026): VIP0 0.03/0.055, VIP1 0.025/0.05 (200 USDT OR 500k futures 30d), refresh 17:00 UTC;
    #   fee on full position value (C_ACAD); funding every 8h between traders (C_ACAD2).
    #  Bitget VIP rates and BTCC liquidation rule not verified -> not stated.
    xg25, xc25 = V["bitget"], V["btcc"]
    assert (xg25["maker"], xg25["taker"]) == (MAKER, TAKER), "Bitget fee in VENUES no longer matches the verified guide numbers"
    assert (xc25["maker"], xc25["taker"]) == (C0_M, C0_T), "BTCC fee in VENUES no longer matches the verified VIP 0 numbers"
    rg25, rc25 = xg25["rebate"], xc25["rebate"]
    sign25g, sign25c = link(xg25, "guide-bitget-vs-btcc"), link(xc25, "guide-bitget-vs-btcc")
    def s25(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p25(x):
        x = round(x, 4)
        return pct(x) if x * 1000 == int(x * 1000) else (f"{x:.4f}".rstrip("0") + "%")
    pos25, n25 = 5000, 30
    def leg25(m, t, k): return m * k + t * (2 - k)  # k = maker legs in a round trip
    rows25, month25 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        g_ = pos25 * leg25(MAKER, TAKER, k) / 100 * n25
        c_ = pos25 * leg25(C0_M, C0_T, k) / 100 * n25
        month25.append((g_, g_ * (1 - rg25 / 100), c_, c_ * (1 - rc25 / 100)))
        rows25 += (f"<tr><td>{h}</td><td>{s25(g_)}</td><td>{s25(g_ * (1 - rg25 / 100))}</td>"
                   f"<td>{s25(c_)}</td><td>{s25(c_ * (1 - rc25 / 100))}</td></tr>")
    gn25_t, gn25_m = net(TAKER, rg25), net(MAKER, rg25)
    cn25_t, cn25_m = net(C0_T, rc25), net(C0_M, rc25)
    c1n25_t, c1n25_m = net(C1_T, rc25), net(C1_M, rc25)
    # list-price tipping point: share of maker fills at which Bitget and BTCC VIP 0 cost the same
    dt25, dm25 = TAKER - C0_T, C0_M - MAKER
    cross25 = dt25 / (dt25 + dm25) if dt25 > 0 and dm25 > 0 else None
    fill25 = pos25 * TAKER / 100, pos25 * C0_T / 100
    fill25n = pos25 * gn25_t / 100, pos25 * cn25_t / 100
    same_m25 = abs(gn25_m - cn25_m) < 1e-9
    cheaper25 = "BTCC" if cn25_t < gn25_t else ("Bitget" if gn25_t < cn25_t else None)
    body25 = f"""
<h2>The short version</h2>
<p>Bitget and BTCC split the list prices between them. A standard Bitget account pays <b>{pct(MAKER)} maker and {pct(TAKER)} taker</b> on USDT-margined perpetual futures. A new BTCC account starts at VIP 0, which is <b>{pct(C0_M)} maker and {pct(C0_T)} taker</b>. So Bitget is cheaper for limit orders that rest on the book, and BTCC is cheaper for market orders. On a {s25(pos25)} market order the fee is {s25(fill25[0])} on Bitget and {s25(fill25[1])} on BTCC.</p>
<p>The rebate settles the question. Through {config['brand']}, {rc25}% of your BTCC futures fees and {rg25}% of your Bitget futures fees come back in USDT every Monday. After that, the taker rate you effectively pay is <b>{p25(cn25_t)} on BTCC</b> against <b>{p25(gn25_t)} on Bitget</b>, and the maker rate is {p25(cn25_m)} on BTCC against {p25(gn25_m)} on Bitget{" — exactly level" if same_m25 else ""}. Bitget's list-price advantage on maker orders disappears, and BTCC's advantage on taker orders gets wider.</p>
<p class="src">Sources: <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a> (updated 20 Aug 2026, checked 23 Nov 2026) and <a href="{C_FEE}" target="_blank" rel="noopener">BTCC VIP requirements and fee rates</a> (checked 29 Nov 2026). We could not re-open either page on 3 Dec 2026, so each figure carries the date we actually read it. The rate in your own logged-in order panel always takes precedence.</p>

<h2>Fees side by side, before and after the rebate</h2>
<p>Both exchanges charge the fee on the full position value, not on the margin you put up, and they charge it twice: once to open, once to close. BTCC's academy gives the example of a {s25(10000)} position opened at 20x with {s25(500)} of collateral; the fee is still worked out on {s25(10000)}. Bitget's FAQ describes the same order-value basis.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>Bitget (standard)</td><td>{pct(MAKER)}</td><td>{pct(TAKER)}</td><td>{rg25}%</td><td>{p25(gn25_m)}</td><td>{p25(gn25_t)}</td></tr>
    <tr><td>BTCC (VIP 0)</td><td>{pct(C0_M)}</td><td>{pct(C0_T)}</td><td>{rc25}%</td><td>{p25(cn25_m)}</td><td>{p25(cn25_t)}</td></tr>
    <tr><td>BTCC (VIP 1)</td><td>{pct(C1_M)}</td><td>{pct(C1_T)}</td><td>{rc25}%</td><td>{p25(c1n25_m)}</td><td>{p25(c1n25_t)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms. BTCC fee basis from <a href="{C_ACAD}" target="_blank" rel="noopener">BTCC Academy</a> (updated 23 Jul 2026, checked 29 Nov 2026).</p>
<p>The VIP 1 row is worth a second look. BTCC moves an account to VIP 1 once its estimated value reaches <b>200 USDT</b>, or after 500,000 USDT of futures volume in 30 days. Either condition is enough, and levels refresh daily at 17:00 UTC. At VIP 1 the effective rates after the rebate drop to {p25(c1n25_m)} maker and {p25(c1n25_t)} taker. Bitget also lowers its rates by VIP level, based on trading volume, assets or BGB holdings according to its FAQ, but we did not confirm Bitget's current tier table for this guide, so we have not quoted any Bitget VIP rate.</p>

<h2>One month of trading on each</h2>
<p>Numbers per trade look tiny, so here is a month. Take a trader who opens and closes a {s25(pos25)} position {n25} times, for example {s25(500)} of margin at 10x. That is {s25(pos25 * 2 * n25)} of monthly volume, below BTCC's 500,000 volume route, so the table uses BTCC VIP 0 to keep the comparison strict.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Bitget list</th><th>Bitget after {rg25}%</th><th>BTCC list</th><th>BTCC after {rc25}%</th></tr></thead>
  <tbody>{rows25}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, VIP discounts and promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>The list columns show the split. With market orders both ways, BTCC is {s25(month25[0][0] - month25[0][2])} cheaper for the month. With limit orders both ways, Bitget is {s25(month25[2][2] - month25[2][0])} cheaper.{f" At list price the two cost the same when about <b>{cross25 * 100:.0f}% of your fills are maker fills</b>; below that BTCC is cheaper, above it Bitget is." if cross25 else ""}</p>
<p>The after-rebate columns tell a simpler story. BTCC costs {s25(month25[0][1] - month25[0][3])} less on the top row and {s25(month25[1][1] - month25[1][3])} less on the middle row, which is how many people actually trade: a resting limit order to get in, then a market order or stop to get out. On the bottom row the two {"are level" if abs(month25[2][1] - month25[2][3]) < 0.005 else "differ by " + s25(abs(month25[2][1] - month25[2][3]))}. If you are not sure of your own mix, look at last month's trade history: every stop-loss, liquidation and market close is a taker fill. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders count as which.</p>

<h2>Funding is separate on both</h2>
<p>Perpetual futures also carry funding, a payment between long and short holders that keeps the contract price close to spot. Bitget's FAQ says funding is exchanged every 8 hours, and BTCC describes the same 8-hour cycle. The amount is your position value times the live funding rate; when the rate is positive, longs pay shorts, and when it is negative, shorts pay longs.</p>
<p>Funding goes from trader to trader, not to the exchange, so no rebate applies to it on either venue. If you plan to hold through several settlements, check the live rate and the countdown on the contract page before you open. Our <a href="how-funding-fees-work.html">funding fees guide</a> walks through the formula, and the <a href="futures-break-even-price.html">break-even guide</a> shows how fees move the price you need to reach. We did not confirm BTCC's liquidation fee rule for this guide, so we leave it out rather than guess.</p>
<p class="src">Funding: <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a> (checked 23 Nov 2026) and <a href="{C_ACAD2}" target="_blank" rel="noopener">BTCC Academy: About BTCC fees</a> (updated 3 Jun 2026, checked 29 Nov 2026).</p>

<h2>So which one?</h2>
<p>Without a rebate, the answer depends on how you trade: Bitget for patient limit-order traders, BTCC for anyone who takes liquidity often. With {config['brand']}'s rebates, {"<b>" + cheaper25 + "</b> costs less on taker fills, by " + s25(abs(fill25n[0] - fill25n[1])) + " per " + s25(pos25) + " fill," if cheaper25 else "the two cost the same on taker fills,"} and {"the two are level on maker fills" if same_m25 else "the maker gap is a fraction of a cent"}. In practice that makes BTCC the cheaper bill for almost every order mix, and the gap grows with how often you use market orders and stops.</p>
<p>Fees are one test among several. Check that the exchange serves your country, lists the contracts you trade, and supports the order types you rely on, such as post-only limits and reduce-only stops. If you already have a Bitget account, the rebate only works on a new account opened through a referral link, so weigh that against the savings. For each exchange in depth, read the <a href="bitget-futures-fees.html">Bitget futures fees guide</a> and the <a href="btcc-futures-fees.html">BTCC futures fees guide</a>, see <a href="bitget-vs-bitunix-futures-fees.html">Bitget vs Bitunix</a> and <a href="btcc-vs-bingx-futures-fees.html">BTCC vs BingX</a>, or compare every venue in the <a href="../index.html#venues">exchange ranking</a>. The <a href="../tools/futures-fee-calculator.html">futures fee calculator</a> takes your own size and trade count.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p><a href="{sign25c}" target="_blank" rel="sponsored nofollow noopener">Sign up to BTCC ({rc25}% back)</a> or <a href="{sign25g}" target="_blank" rel="sponsored nofollow noopener">sign up to Bitget ({rg25}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account, not one you already have.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>Bitget website: hover over the profile icon in the top-right corner and click the UID to copy it. Bitget app: tap the profile icon at the top left of the Home page, then Profile. BTCC: open your account profile in the app or on the website; the UID is the account number shown there.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "BTCC + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">Bitget UID steps from <a href="{UID_URL}" target="_blank" rel="noopener">Bitget: How to Check Your Bitget Account UID</a> (dated 30 Jan 2026), checked 23 Nov 2026. More: <a href="../exchanges/btcc.html">BTCC referral page</a> · <a href="../exchanges/bitget.html">Bitget referral page</a> · <a href="bitget-uid.html">How to find your Bitget UID</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Bitget and BTCC each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs25 = [
        ("Is Bitget or BTCC cheaper for futures trading?",
         f"At list price it depends on the order type: Bitget charges {pct(MAKER)} maker and {pct(TAKER)} taker, a new BTCC account (VIP 0) {pct(C0_M)} maker and {pct(C0_T)} taker, so Bitget is cheaper for limit orders and BTCC for market orders. After {config['brand']}'s rebates ({rc25}% on BTCC, {rg25}% on Bitget), the effective taker rate is {p25(cn25_t)} on BTCC and {p25(gn25_t)} on Bitget, and maker is {p25(cn25_m)} against {p25(gn25_m)}. Rates from each exchange's own fee page, checked November 2026."),
        ("How do I get BTCC VIP 1 fees?",
         f"BTCC's VIP table moves an account to VIP 1 once its estimated value reaches 200 USDT, or after 500,000 USDT of futures volume in 30 days. Either one is enough, and levels refresh daily at 17:00 UTC. VIP 1 pays {pct(C1_M)} maker and {pct(C1_T)} taker."),
        ("Does the rebate cover funding fees on Bitget or BTCC?",
         "No. Funding is paid between long and short holders every 8 hours on both exchanges and does not go to the exchange as a fee. Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="bitget-vs-btcc-futures-fees",
        venue=xc25 if cheaper25 != "Bitget" else xg25,
        title=f"Bitget vs BTCC Futures Fees 2026: Maker, Taker & After-Rebate Cost | {config['brand']}",
        h1="Bitget vs BTCC: <em>a split on paper, one winner after the rebate.</em>",
        crumb="Bitget vs BTCC fees",
        desc=(f"Bitget vs BTCC futures fees: Bitget {pct(MAKER)}/{pct(TAKER)} vs BTCC VIP 0 {pct(C0_M)}/{pct(C0_T)}. "
              f"A month of trades in dollars, BTCC's 200 USDT VIP 1 route, funding, and rates after {rg25}% / {rc25}% rebates."),
        lede=(f"Bitget is cheaper for limit orders at list price, BTCC for market orders. After a {rc25}% rebate on BTCC and {rg25}% on Bitget, "
              "maker fees come out level and BTCC's taker edge widens. Here is the gap per trade and per month."),
        published="2026-12-03", modified="2026-12-03", checked="23–29 Nov 2026",
        keyword="bitget vs btcc",
        body=body25, faqs=faqs25, signup=sign25c if cheaper25 != "Bitget" else sign25g,
        side_big=p25(cn25_t if cheaper25 != "Bitget" else gn25_t),
        side_label=(f"BTCC VIP 0 taker you effectively pay after the {rc25}% rebate (Bitget: {p25(gn25_t)})" if cheaper25 != "Bitget"
                    else f"Bitget taker you effectively pay after the {rg25}% rebate (BTCC: {p25(cn25_t)})"),
    ))

    # ---- OKX vs Bitunix futures fees (2026-12-04, 서이오) ------------------------------------------------
    # Target query: "okx vs bitunix" / "bitunix vs okx fees" (12/4 SERP: cryptowinrate comparison + OKX Learn generic
    #  "crypto futures fees compared" pages only — no page doing the dollar maths after rebates).
    # No new numbers. 12/4 re-read of both official pages blocked (fetch permission), so each fact keeps its check date:
    #  OKX (OKX_CALC updated 26 Aug 2026, re-read 1 Dec 2026): Lv1 0.02/0.05, fee on contract value, liquidation at taker rate (OKX_RULES_US);
    #   funding every 8h 00/08/16 UTC by default, 1/2/4h at cap/floor, no service fee (OKX_FUND, checked 20 Nov 2026); UID steps (OKX_UID, 20 Nov).
    #  Bitunix (U_FEE dated 7 Sep 2026, checked 26 Nov 2026): VIP0 0.02/0.06, VIP1 0.02/0.05 (1,000 USDT balance OR 1M futures 30d OR 100k spot 30d);
    #   fee = amount x rate; funding usually 8h at 00/08/16 UTC+8, some pairs hourly (U_TERMS, checked 26 Nov 2026).
    #  Bitunix liquidation fee rule and OKX VIP rates not verified -> not stated.
    xo26, xu26 = V["okx"], V["bitunix"]
    assert (xo26["maker"], xo26["taker"]) == (O_MAKER, O_TAKER), "OKX fee in VENUES no longer matches the verified guide numbers"
    assert (xu26["maker"], xu26["taker"]) == (U_MAKER, U_TAKER), "Bitunix fee in VENUES no longer matches the verified guide numbers"
    U1_M26, U1_T26 = 0.02, 0.05  # Bitunix VIP 1 (U_FEE, checked 26 Nov 2026)
    ro26, ru26 = xo26["rebate"], xu26["rebate"]
    sign26o, sign26u = link(xo26, "guide-okx-vs-bitunix"), link(xu26, "guide-okx-vs-bitunix")
    def s26(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p26(x):
        x = round(x, 4)
        return pct(x) if x * 1000 == int(x * 1000) else (f"{x:.4f}".rstrip("0") + "%")
    pos26, n26 = 6000, 25
    def leg26(m, t, k): return m * k + t * (2 - k)  # k = maker legs in a round trip
    rows26, month26 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        o_ = pos26 * leg26(O_MAKER, O_TAKER, k) / 100 * n26
        u_ = pos26 * leg26(U_MAKER, U_TAKER, k) / 100 * n26
        month26.append((o_, o_ * (1 - ro26 / 100), u_, u_ * (1 - ru26 / 100)))
        rows26 += (f"<tr><td>{h}</td><td>{s26(o_)}</td><td>{s26(o_ * (1 - ro26 / 100))}</td>"
                   f"<td>{s26(u_)}</td><td>{s26(u_ * (1 - ru26 / 100))}</td></tr>")
    on26_t, on26_m = net(O_TAKER, ro26), net(O_MAKER, ro26)
    un26_t, un26_m = net(U_TAKER, ru26), net(U_MAKER, ru26)
    u1n26_t, u1n26_m = net(U1_T26, ru26), net(U1_M26, ru26)
    fill26 = pos26 * O_TAKER / 100, pos26 * U_TAKER / 100
    fill26n = pos26 * on26_t / 100, pos26 * un26_t / 100
    gap_t26, gap_m26 = on26_t - un26_t, on26_m - un26_m
    same_gap26 = abs(gap_t26 - gap_m26) < 1e-9
    cheaper26 = "Bitunix" if (un26_t < on26_t and un26_m <= on26_m) else ("OKX" if (on26_t < un26_t and on26_m <= un26_m) else None)
    diffs26 = [m[1] - m[3] for m in month26]
    body26 = f"""
<h2>The short version</h2>
<p>On paper, OKX is the cheaper of the two. A new OKX account sits on fee level Lv1, which OKX's help centre gives as <b>{pct(O_MAKER)} maker and {pct(O_TAKER)} taker</b> for futures. A standard Bitunix account (VIP 0) pays <b>{pct(U_MAKER)} maker and {pct(U_TAKER)} taker</b>. Maker orders cost the same on both; market orders cost one basis point more on Bitunix. On a {s26(pos26)} market order that is {s26(fill26[0])} on OKX and {s26(fill26[1])} on Bitunix.</p>
<p>The rebate flips the order. Through {config['brand']}, {ru26}% of your Bitunix futures fees and {ro26}% of your OKX futures fees come back in USDT every Monday. After that, the taker rate you effectively pay is <b>{p26(un26_t)} on Bitunix</b> against <b>{p26(on26_t)} on OKX</b>, and the maker rate is {p26(un26_m)} against {p26(on26_m)}. Bitunix ends up cheaper on both kinds of order{", by the same " + p26(gap_t26) + " on every fill" if same_gap26 else ""}.</p>
<p class="src">Sources: <a href="{OKX_CALC}" target="_blank" rel="noopener">OKX: How are futures trading fees calculated?</a> (updated 26 Aug 2026, re-read 1 Dec 2026) and <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix Fees 2026: Spot, Futures and VIP Rates</a> (dated 7 Sep 2026, checked 26 Nov 2026). We could not re-open either page on 4 Dec 2026, so each figure carries the date we actually read it. OKX runs regional entities with their own terms, and the rate in your own logged-in order panel always takes precedence.</p>

<h2>Fees side by side, before and after the rebate</h2>
<p>Both exchanges charge the fee on the full position value, not on the margin you post, and both charge it on every fill: once to open and once to close. Bitunix states the formula as trading amount × fee rate, where the trading amount is margin times leverage. OKX's formula comes to the same dollar value. Either way, {s26(600)} of margin at 10× is a {s26(pos26)} position, and the fee is worked out on {s26(pos26)}.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>OKX (Lv1 / Regular)</td><td>{pct(O_MAKER)}</td><td>{pct(O_TAKER)}</td><td>{ro26}%</td><td>{p26(on26_m)}</td><td>{p26(on26_t)}</td></tr>
    <tr><td>Bitunix (VIP 0)</td><td>{pct(U_MAKER)}</td><td>{pct(U_TAKER)}</td><td>{ru26}%</td><td>{p26(un26_m)}</td><td>{p26(un26_t)}</td></tr>
    <tr><td>Bitunix (VIP 1)</td><td>{pct(U1_M26)}</td><td>{pct(U1_T26)}</td><td>{ru26}%</td><td>{p26(u1n26_m)}</td><td>{p26(u1n26_t)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for each exchange.</p>
<p>The Bitunix VIP 1 row is the one smaller accounts tend to skip. Bitunix's fee page says a tier is reached by meeting any one of three conditions, and for VIP 1 one of them is simply holding a <b>1,000 USDT balance</b>; the others are 1,000,000 USDT of futures volume or 100,000 USDT of spot volume over 30 days. VIP 1 takes the taker rate down to {pct(U1_T26)}, the same as OKX's list price, and after the rebate that is {p26(u1n26_t)}. OKX also lowers fees by VIP level, based on asset balance or 30-day volume, but its thresholds are aimed at large accounts and we have not quoted any OKX VIP rate here.</p>

<h2>One month of trading on each</h2>
<p>Take a trader who opens and closes a {s26(pos26)} position {n26} times. That is {s26(pos26 * 2 * n26)} of monthly volume, well under Bitunix's volume route to VIP 1, so the table uses Bitunix VIP 0 to keep the comparison strict.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>OKX list</th><th>OKX after {ro26}%</th><th>Bitunix list</th><th>Bitunix after {ru26}%</th></tr></thead>
  <tbody>{rows26}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, VIP discounts and promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>Read the list columns first. With market orders both ways, OKX is {s26(month26[0][2] - month26[0][0])} cheaper for the month; with limit orders both ways the two cost exactly the same, because the maker rate is identical. At list price there is no order mix where Bitunix wins.</p>
<p>Now the after-rebate columns. Bitunix comes out {s26(diffs26[0])} cheaper on the top row, {s26(diffs26[1])} on the middle row and {s26(diffs26[2])} on the bottom row.{" The gap is the same on every row because, after the rebates, Bitunix is " + p26(gap_t26) + " cheaper per fill whether the fill is a maker or a taker one. So for this trader your order mix changes the size of the whole bill, but not which exchange is cheaper." if same_gap26 else ""} Stop-losses and market closes are taker fills; our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains the rest.</p>

<h2>Funding is separate, and lands at the same times</h2>
<p>Perpetual futures also carry funding, a payment between long and short holders that keeps the contract price close to spot. The amount is position value × the funding rate; when the rate is positive, longs pay shorts, and when it is negative, shorts pay longs.</p>
<p>OKX settles every 8 hours by default at 00:00, 08:00 and 16:00 UTC, and can move a contract to every 1, 2 or 4 hours when its rate hits the cap or floor. Bitunix says it typically settles every 8 hours at 00:00, 08:00 and 16:00 UTC+8, which is 16:00, 00:00 and 08:00 UTC, the same three moments, though some low-liquidity Bitunix pairs settle every hour. Funding moves from trader to trader, not to the exchange, so no rebate applies to it on either venue.</p>
<p>One more cost to know on OKX: its fee rules say a forcibly liquidated position is charged at the taker rate of your current tier, on top of the loss itself. We did not confirm Bitunix's liquidation fee rule for this guide, so we leave it out rather than guess. See the <a href="how-funding-fees-work.html">funding fees guide</a> for the formula.</p>
<p class="src">Funding: <a href="{OKX_FUND}" target="_blank" rel="noopener">OKX: Perpetual funding fee mechanism</a> (updated 28 Oct 2026, checked 20 Nov 2026) and <a href="{U_TERMS}" target="_blank" rel="noopener">Bitunix Academy: terms on the futures trading page</a> (dated 22 Sep 2026, checked 26 Nov 2026). Liquidation: <a href="{OKX_RULES_US}" target="_blank" rel="noopener">OKX Trading Fee Rules FAQ</a> (updated 9 Sep 2026).</p>

<h2>So which one?</h2>
<p>Without a rebate, OKX is the cheaper fee schedule, and the margin is entirely on market orders. With {config['brand']}'s rebates, {"<b>" + cheaper26 + "</b> costs less on every fill: " + s26(abs(fill26n[0] - fill26n[1])) + " less per " + s26(pos26) + " taker fill" if cheaper26 else "the two cost about the same"}, and a 1,000 USDT balance on Bitunix widens the gap further through VIP 1.</p>
<p>The gap is small, and fees are only one test. Check that the exchange serves your country, lists the contracts you trade and supports the order types you rely on. The rebate only works on a new account opened through a referral link. For each exchange in depth, read the <a href="okx-futures-fees.html">OKX futures fees guide</a> and the <a href="bitunix-futures-fees.html">Bitunix futures fees guide</a>, see <a href="okx-vs-bitget-futures-fees.html">OKX vs Bitget</a> and <a href="btcc-vs-bitunix-futures-fees.html">BTCC vs Bitunix</a>, or compare every venue in the <a href="../index.html#venues">exchange ranking</a>. The <a href="../tools/futures-fee-calculator.html">futures fee calculator</a> takes your own size and trade count.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p><a href="{sign26u}" target="_blank" rel="sponsored nofollow noopener">Sign up to Bitunix ({ru26}% back)</a> or <a href="{sign26o}" target="_blank" rel="sponsored nofollow noopener">sign up to OKX ({ro26}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account, not one you already have.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>OKX website: hover over the profile option, or open Profile &gt; Personal info and use the copy button. OKX app: open the menu, go to User Center, and copy the UID from the Profile section. Bitunix: open your profile in the app or on the website; the UID is the account number shown there.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "Bitunix + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">OKX UID steps from <a href="{OKX_UID}" target="_blank" rel="noopener">OKX: How do I find my user ID (UID)?</a> (updated 25 Aug 2026), checked 20 Nov 2026. More: <a href="../exchanges/bitunix.html">Bitunix referral page</a> · <a href="../exchanges/okx.html">OKX referral page</a> · <a href="okx-uid.html">How to find your OKX UID</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">OKX and Bitunix each decide which countries they serve, and OKX runs separate regional entities, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs26 = [
        ("Is OKX or Bitunix cheaper for futures trading?",
         f"At list price OKX is cheaper or equal: both charge {pct(O_MAKER)} maker, and OKX's Lv1 taker rate is {pct(O_TAKER)} against {pct(U_TAKER)} on a standard Bitunix account. After {config['brand']}'s rebates ({ru26}% on Bitunix, {ro26}% on OKX), the effective taker rate is {p26(un26_t)} on Bitunix and {p26(on26_t)} on OKX, and maker is {p26(un26_m)} against {p26(on26_m)}. Rates from each exchange's own fee page, checked late November and early December 2026."),
        ("How do I get Bitunix VIP 1 fees?",
         f"Bitunix's fee page says VIP 1 is reached by meeting any one of three conditions: a 1,000 USDT account balance, 1,000,000 USDT of futures volume in 30 days, or 100,000 USDT of spot volume in 30 days. VIP 1 pays {pct(U1_M26)} maker and {pct(U1_T26)} taker on futures. Check Bitunix's current VIP page before relying on it."),
        ("Does the rebate cover funding fees on OKX or Bitunix?",
         "No. Funding is paid between long and short holders, usually every 8 hours on both exchanges and at the same three times of day, and it does not go to the exchange as a fee. Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="okx-vs-bitunix-futures-fees",
        venue=xu26 if cheaper26 != "OKX" else xo26,
        title=f"OKX vs Bitunix Futures Fees 2026: List Price vs After-Rebate Cost | {config['brand']}",
        h1="OKX vs Bitunix: <em>one wins on paper, the other after the rebate.</em>",
        crumb="OKX vs Bitunix fees",
        desc=(f"OKX vs Bitunix futures fees: OKX Lv1 {pct(O_MAKER)}/{pct(O_TAKER)} vs Bitunix VIP 0 {pct(U_MAKER)}/{pct(U_TAKER)}. "
              f"A month of trades in dollars, Bitunix's 1,000 USDT VIP 1 route, funding, and rates after {ro26}% / {ru26}% rebates."),
        lede=(f"OKX has the lower list price, but only on market orders. After a {ru26}% rebate on Bitunix and {ro26}% on OKX, "
              "Bitunix costs less on every fill. Here is the gap per trade and per month."),
        published="2026-12-04", modified="2026-12-04", checked="26 Nov – 1 Dec 2026",
        keyword="okx vs bitunix",
        body=body26, faqs=faqs26, signup=sign26u if cheaper26 != "OKX" else sign26o,
        side_big=p26(un26_t if cheaper26 != "OKX" else on26_t),
        side_label=(f"Bitunix VIP 0 taker you effectively pay after the {ru26}% rebate (OKX: {p26(on26_t)})" if cheaper26 != "OKX"
                    else f"OKX taker you effectively pay after the {ro26}% rebate (Bitunix: {p26(un26_t)})"),
    ))


    # ---- Bitget vs Gate futures fees (2026-12-04 오후, 서이오) ------------------------------------------------
    # Target query: "bitget vs gate" / "gate.io vs bitget" (12/4 SERP: coinperps, cryptogeek, cryptoticker, capterra, g2,
    #  cryptowinrate, a dev.to post and a Gate Learn TradFi piece — none doing the dollar maths after rebates).
    # No new numbers. Official pages not re-opened today (fetch blocked, BloFin test 12/4 also failed), so each fact keeps its check date:
    #  Bitget (FAQ_URL, updated 20 Aug 2026, checked 23 Nov 2026): standard 0.02/0.06, VIP by volume/assets/BGB, funding every 8h;
    #   UID steps (UID_URL, dated 30 Jan 2026, checked 23 Nov 2026).
    #  Gate (G_FEES last updated 4 Nov 2026, re-read 1 Dec 2026): VIP0 0.02/0.05, charged on open/close/reduce, unfilled free, GT option
    #   (no futures GT rate stated -> none used). G_CALC / G_FUND / G_TRADFI / G_VIP / G_UID checked 26 Nov 2026: fee = position value x
    #   rate regardless of leverage; funding 00/08/16 UTC on 8h contracts, some 4h, can switch to 1h at the limit, no fee to Gate;
    #   TradFi perps own schedule from 1 Sep 2026 (VIP0 also 0.02/0.05); VIP 1 thresholds 2,000 USD / 50 GT / 60,000 USD (one-or-all not stated).
    #  Bitget VIP rates, Bitget funding clock times and both liquidation rules not verified -> not stated.
    xb27, xg27 = V["bitget"], V["gate"]
    assert (xb27["maker"], xb27["taker"]) == (MAKER, TAKER), "Bitget fee in VENUES no longer matches the verified guide numbers"
    assert (xg27["maker"], xg27["taker"]) == (G_MAKER, G_TAKER), "Gate fee in VENUES no longer matches the verified guide numbers"
    rb27, rg27 = xb27["rebate"], xg27["rebate"]
    sign27b, sign27g = link(xb27, "guide-bitget-vs-gate"), link(xg27, "guide-bitget-vs-gate")
    def s27(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p27(x):
        x = round(x, 4)
        return pct(x) if x * 1000 == int(x * 1000) else (f"{x:.4f}".rstrip("0") + "%")
    pos27, n27 = 8000, 20
    def leg27(m, t, k): return m * k + t * (2 - k)  # k = maker legs in a round trip
    rows27, month27 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        b_ = pos27 * leg27(MAKER, TAKER, k) / 100 * n27
        g_ = pos27 * leg27(G_MAKER, G_TAKER, k) / 100 * n27
        month27.append((b_, b_ * (1 - rb27 / 100), g_, g_ * (1 - rg27 / 100)))
        rows27 += (f"<tr><td>{h}</td><td>{s27(b_)}</td><td>{s27(b_ * (1 - rb27 / 100))}</td>"
                   f"<td>{s27(g_)}</td><td>{s27(g_ * (1 - rg27 / 100))}</td></tr>")
    bn27_t, bn27_m = net(TAKER, rb27), net(MAKER, rb27)
    gn27_t, gn27_m = net(G_TAKER, rg27), net(G_MAKER, rg27)
    fill27 = pos27 * TAKER / 100, pos27 * G_TAKER / 100
    fill27n = pos27 * bn27_t / 100, pos27 * gn27_t / 100
    cheaper27 = "Gate" if (gn27_t < bn27_t and gn27_m <= bn27_m) else ("Bitget" if (bn27_t < gn27_t and bn27_m <= gn27_m) else None)
    diffs27 = [m[1] - m[3] for m in month27]
    list_same_m27 = abs(MAKER - G_MAKER) < 1e-9
    body27 = f"""
<h2>The short version</h2>
<p>Bitget and Gate charge the same for a resting limit order and differ on market orders. A standard Bitget account pays <b>{pct(MAKER)} maker and {pct(TAKER)} taker</b> on USDT-margined perpetual futures. A new Gate account sits at VIP 0, which Gate gives as <b>{pct(G_MAKER)} maker and {pct(G_TAKER)} taker</b>. So at list price Gate is cheaper by one basis point on every taker fill: on a {s27(pos27)} market order that is {s27(fill27[0])} on Bitget and {s27(fill27[1])} on Gate.</p>
<p>The rebate widens that gap rather than closing it. Through {config['brand']}, {rg27}% of your Gate futures fees and {rb27}% of your Bitget futures fees come back in USDT every Monday. After that, the taker rate you effectively pay is <b>{p27(gn27_t)} on Gate</b> against <b>{p27(bn27_t)} on Bitget</b>, and the maker rate is {p27(gn27_m)} against {p27(bn27_m)}. {"Gate ends up cheaper on both kinds of order." if cheaper27 == "Gate" else ""}</p>
<p class="src">Sources: <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a> (updated 20 Aug 2026, checked 23 Nov 2026) and <a href="{G_FEES}" target="_blank" rel="noopener">Gate Learn: Gate.com Fees Explained</a> (last updated 4 Nov 2026, read 1 Dec 2026). We could not re-open either page on 4 Dec 2026, so each figure carries the date we actually read it. The rate in your own logged-in order panel always takes precedence.</p>

<h2>Fees side by side, before and after the rebate</h2>
<p>Both exchanges work the fee out on the full position value, not on the margin you put up. Gate's help centre says it plainly: the fee is position value times the rate, regardless of leverage, and it is taken from the position margin. Bitget's FAQ uses the same order-value basis. So {s27(800)} of margin at 10x is a {s27(pos27)} position, and every fill is charged on {s27(pos27)}: once when you open and again when you close.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>Bitget (standard)</td><td>{pct(MAKER)}</td><td>{pct(TAKER)}</td><td>{rb27}%</td><td>{p27(bn27_m)}</td><td>{p27(bn27_t)}</td></tr>
    <tr><td>Gate (VIP 0)</td><td>{pct(G_MAKER)}</td><td>{pct(G_TAKER)}</td><td>{rg27}%</td><td>{p27(gn27_m)}</td><td>{p27(gn27_t)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms. Gate fee basis from the <a href="{G_CALC}" target="_blank" rel="noopener">Gate help centre</a>, checked 26 Nov 2026.</p>
<p>Two Gate details matter for anyone who places a lot of orders. Gate's fee article says the fee is charged when a position is opened, closed or reduced, and an order that is cancelled or never fills costs nothing. And since 1 September 2026, according to a <a href="{G_TRADFI}" target="_blank" rel="noopener">Gate announcement</a> (checked 26 Nov 2026), Gate's USDT-margined perpetuals on traditional assets such as stocks, metals and indices run on their own fee schedule, which also starts at {pct(G_MAKER)} / {pct(G_TAKER)} at VIP 0. If you compare the two exchanges on those products, compare that schedule, not the crypto one.</p>

<h2>One month of trading on each</h2>
<p>Per-trade differences look like rounding errors, so here is a month. Take a trader who opens and closes a {s27(pos27)} position {n27} times, roughly once every working day. That is {s27(pos27 * 2 * n27)} of monthly volume, which keeps both accounts at their entry rates.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Bitget list</th><th>Bitget after {rb27}%</th><th>Gate list</th><th>Gate after {rg27}%</th></tr></thead>
  <tbody>{rows27}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, VIP or GT discounts and promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>Read the list columns first. With market orders both ways, Gate is {s27(month27[0][0] - month27[0][2])} cheaper for the month; with limit orders both ways the two {"cost exactly the same, because the maker rate is identical" if list_same_m27 else "differ by " + s27(abs(month27[2][0] - month27[2][2]))}.</p>
<p>Then the after-rebate columns. Gate comes out {s27(diffs27[0])} cheaper on the top row, {s27(diffs27[1])} on the middle row and {s27(diffs27[2])} on the bottom row. The middle row is how most people actually trade: a resting limit order to get in, then a market order or a triggered stop to get out. Notice too that the gap between the top and bottom rows on either exchange is larger than the gap between the exchanges. Changing how you place orders saves more than changing venue. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders count as which, including when a limit order still fills as taker.</p>

<h2>VIP levels and discounts</h2>
<p>Both exchanges lower their rates as accounts grow, and both tie part of that to their own token. Bitget's FAQ says VIP levels are based on trading volume, assets or BGB holdings. Gate's VIP article sets tiers by assets, average GT holdings over 14 days and 30-day trading volume, and lists the VIP 1 thresholds as 2,000 USD of assets, 50 GT and 60,000 USD of volume. Gate's article does not make clear whether one of these is enough or all three are needed, and neither exchange's futures VIP rates were readable in the pages we checked, so we have not quoted a VIP rate for either here.</p>
<p>Gate also lets you pay fees in GT for an extra discount, but its fee article gives no futures rate for that option, so we do not put a number on it. A token discount and our rebate are calculated separately: the rebate is a share of the fee you actually pay, so a lower rate means a smaller rebate in dollars but a lower total cost.</p>
<p class="src">Gate VIP tiers from <a href="{G_VIP}" target="_blank" rel="noopener">Gate Learn: Gate VIP trading fees and discounts</a> (last updated 4 Nov 2026, checked 26 Nov 2026). Bitget VIP basis from the <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a> (checked 23 Nov 2026).</p>

<h2>Funding is separate on both</h2>
<p>Perpetual futures also carry funding, a payment between long and short holders that keeps the contract price close to spot. The amount is your position value times the live funding rate; when the rate is positive, longs pay shorts, and when it is negative, shorts pay longs. Bitget's FAQ says funding is exchanged every 8 hours. Gate settles its 8-hour contracts at 00:00, 08:00 and 16:00 UTC, runs some contracts on a 4-hour cycle, and says a contract can switch to hourly settlement when its rate hits the limit.</p>
<p>Funding moves from trader to trader rather than to the exchange, and Gate states that it charges no fee on it, so no rebate applies to funding on either venue. For a position held over several days, the live rate on the contract page can matter more than the fee gap above. The <a href="how-funding-fees-work.html">funding fees guide</a> shows the arithmetic, and the <a href="futures-break-even-price.html">break-even guide</a> shows how fees move the price you need to reach. Liquidation is charged separately, and the rules differ a lot: see <a href="crypto-liquidation-fees.html">crypto liquidation fees on eight exchanges</a>.</p>
<p class="src">Funding: <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a> (checked 23 Nov 2026) and <a href="{G_FUND}" target="_blank" rel="noopener">Gate: Futures Funding Rate and Funding Fee Overview</a> (checked 26 Nov 2026).</p>

<h2>So which one?</h2>
<p>On fees alone this is one of the clearer comparisons on the site. {"<b>" + cheaper27 + "</b> is cheaper at list price on market orders, level on limit orders, and cheaper on both after the rebates: " + s27(abs(fill27n[0] - fill27n[1])) + " less per " + s27(pos27) + " taker fill." if cheaper27 else "After the rebates the two cost about the same."}</p>
<p>That still does not settle it for everyone. Check that the exchange serves your country, lists the contracts you trade and supports the order types you rely on, such as post-only limits and reduce-only stops. If you already have a Bitget account you are happy with, remember the rebate only works on a new account opened through a referral link, so weigh the switch against the savings in the table. For each exchange in depth, read the <a href="bitget-futures-fees.html">Bitget futures fees guide</a> and the <a href="gate-futures-fees.html">Gate futures fees guide</a>, see <a href="okx-vs-gate-futures-fees.html">OKX vs Gate</a> and <a href="okx-vs-bitget-futures-fees.html">OKX vs Bitget</a>, or compare every venue in the <a href="../index.html#venues">exchange ranking</a>. The <a href="../tools/futures-fee-calculator.html">futures fee calculator</a> takes your own size and trade count.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p><a href="{sign27g}" target="_blank" rel="sponsored nofollow noopener">Sign up to Gate ({rg27}% back)</a> or <a href="{sign27b}" target="_blank" rel="sponsored nofollow noopener">sign up to Bitget ({rb27}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account, not one you already have.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>Gate website: click your avatar at the top right; the UID is the first row of Personal Information Overview. Gate app: tap your avatar at the top left, then the top of the page to open User Center. Bitget website: hover over the profile icon in the top-right corner and click the UID to copy it. Bitget app: tap the profile icon at the top left of the Home page, then Profile.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "Gate + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">UID steps from <a href="{G_UID}" target="_blank" rel="noopener">Gate: How to find my Gate UID</a> (checked 26 Nov 2026) and <a href="{UID_URL}" target="_blank" rel="noopener">Bitget: How to check your Bitget account UID</a> (checked 23 Nov 2026). More: <a href="gate-uid.html">How to find your Gate UID</a> · <a href="bitget-uid.html">How to find your Bitget UID</a> · <a href="../exchanges/gate.html">Gate referral page</a> · <a href="../exchanges/bitget.html">Bitget referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Bitget and Gate each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs27 = [
        ("Is Bitget or Gate cheaper for futures trading?",
         f"At list price Gate is cheaper or equal: both charge {pct(MAKER)} maker, and Gate's VIP 0 taker rate is {pct(G_TAKER)} against {pct(TAKER)} on a standard Bitget account. After {config['brand']}'s rebates ({rg27}% on Gate, {rb27}% on Bitget), the effective taker rate is {p27(gn27_t)} on Gate and {p27(bn27_t)} on Bitget, and maker is {p27(gn27_m)} against {p27(bn27_m)}. Rates from each exchange's own fee pages, checked November and early December 2026."),
        ("Does leverage change the fee on Bitget or Gate?",
         "Not the rate. Both exchanges charge the fee on the full position value, so more leverage on the same margin means a bigger position and a bigger fee in dollars. Gate's help centre states the fee applies regardless of leverage and is taken from the position margin."),
        ("Does the rebate cover funding fees on Bitget or Gate?",
         "No. Funding is paid between long and short holders, every 8 hours on Bitget and on Gate's standard contracts, and it does not go to the exchange as a fee. Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="bitget-vs-gate-futures-fees",
        venue=xg27 if cheaper27 != "Bitget" else xb27,
        title=f"Bitget vs Gate Futures Fees 2026: Maker, Taker & After-Rebate Cost | {config['brand']}",
        h1="Bitget vs Gate: <em>level on limit orders, apart on everything else.</em>",
        crumb="Bitget vs Gate fees",
        desc=(f"Bitget vs Gate futures fees: Bitget {pct(MAKER)}/{pct(TAKER)} vs Gate VIP 0 {pct(G_MAKER)}/{pct(G_TAKER)}. "
              f"A month of trades in dollars, VIP and token discounts, funding, and rates after {rb27}% / {rg27}% rebates."),
        lede=(f"Both charge {pct(MAKER)} for a maker order; Gate charges less for a market order. After a {rg27}% rebate on Gate and {rb27}% on Bitget, "
              "the gap grows on every fill. Here it is per trade and per month."),
        published="2026-12-04", modified="2026-12-04", checked="23 Nov – 1 Dec 2026",
        keyword="bitget vs gate",
        body=body27, faqs=faqs27, signup=sign27g if cheaper27 != "Bitget" else sign27b,
        side_big=p27(gn27_t if cheaper27 != "Bitget" else bn27_t),
        side_label=(f"Gate taker you effectively pay after the {rg27}% rebate (Bitget: {p27(bn27_t)})" if cheaper27 != "Bitget"
                    else f"Bitget taker you effectively pay after the {rb27}% rebate (Gate: {p27(gn27_t)})"),
    ))


    # ---- BingX vs Gate futures fees (2026-12-05, 서이오) ------------------------------------------------
    # Target query: "bingx vs gate" / "gate io vs bingx" (12/5 SERP: BingX Learn's own comparison, coinperps, rfp.wiki,
    #  tradingview broker compare, madeonsol — none doing the dollar maths after rebates).
    # No new numbers. 12/5 re-read of both official pages was blocked (fetch permission), so each fact keeps its check date:
    #  BingX (B_FEE, re-read 2026-12-01): 0.02/0.05, VIP discount mentioned without a table, funding 00/08/16 UTC+8
    #   (= 16/00/08 UTC), rate clamped -0.3%..0.3%, "funding fees do not go to the exchange", liquidation at margin rate
    #   <= 0.5% MMR + taker rate; UID steps (B_UID, checked 2026-11-27).
    #  Gate (G_FEES last updated 4 Nov 2026, re-read 1 Dec 2026): VIP0 0.02/0.05, charged on open/close/reduce, unfilled free.
    #   G_CALC / G_FUND / G_TRADFI / G_VIP / G_UID checked 26 Nov 2026 (see bitget-vs-gate block).
    #  BingX VIP thresholds and Gate liquidation fee rule not verified -> not stated.
    xb28, xg28 = V["bingx"], V["gate"]
    assert (xb28["maker"], xb28["taker"]) == (B_MAKER, B_TAKER), "BingX fee in VENUES no longer matches the verified guide numbers"
    assert (xg28["maker"], xg28["taker"]) == (G_MAKER, G_TAKER), "Gate fee in VENUES no longer matches the verified guide numbers"
    rb28, rg28 = xb28["rebate"], xg28["rebate"]
    sign28b, sign28g = link(xb28, "guide-bingx-vs-gate"), link(xg28, "guide-bingx-vs-gate")
    def s28(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p28(x):
        x = round(x, 4)
        return pct(x) if x * 1000 == int(x * 1000) else (f"{x:.4f}".rstrip("0") + "%")
    pos28, n28 = 10000, 20
    def leg28(m, t, k): return m * k + t * (2 - k)  # k = maker legs in a round trip
    rows28, month28 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        b_ = pos28 * leg28(B_MAKER, B_TAKER, k) / 100 * n28
        g_ = pos28 * leg28(G_MAKER, G_TAKER, k) / 100 * n28
        month28.append((b_, b_ * (1 - rb28 / 100), g_, g_ * (1 - rg28 / 100)))
        rows28 += (f"<tr><td>{h}</td><td>{s28(b_)}</td><td>{s28(b_ * (1 - rb28 / 100))}</td>"
                   f"<td>{s28(g_ * (1 - rg28 / 100))}</td><td>{s28(abs(b_ * (1 - rb28 / 100) - g_ * (1 - rg28 / 100)))}</td></tr>")
    bn28_t, bn28_m = net(B_TAKER, rb28), net(B_MAKER, rb28)
    gn28_t, gn28_m = net(G_TAKER, rg28), net(G_MAKER, rg28)
    same_list28 = abs(B_MAKER - G_MAKER) < 1e-9 and abs(B_TAKER - G_TAKER) < 1e-9
    fill28 = pos28 * B_TAKER / 100
    fill28b, fill28g = pos28 * bn28_t / 100, pos28 * gn28_t / 100
    cheaper28 = "Gate" if (gn28_t < bn28_t and gn28_m <= bn28_m) else ("BingX" if (bn28_t < gn28_t and bn28_m <= gn28_m) else None)
    other28 = "BingX" if cheaper28 == "Gate" else "Gate"
    year28 = abs(month28[1][1] - month28[1][3]) * 12
    body28 = f"""
<h2>The short version</h2>
<p>On paper there is nothing to choose between them. BingX's fee schedule for perpetual futures lists <b>{pct(B_MAKER)} maker and {pct(B_TAKER)} taker</b>. A new Gate account sits at VIP 0, which Gate gives as <b>{pct(G_MAKER)} maker and {pct(G_TAKER)} taker</b>. {"Same maker rate, same taker rate. " if same_list28 else ""}On a {s28(pos28)} market order you pay {s28(fill28)} on either exchange.</p>
<p>So the decision moves to things the headline rate does not show: how much of the fee comes back to you, and the smaller rules around funding, liquidation and which products sit on which schedule. Through {config['brand']}, {rg28}% of your Gate futures fees and {rb28}% of your BingX futures fees are paid back in USDT every Monday. That puts the taker rate you effectively pay at <b>{p28(gn28_t)} on Gate</b> and <b>{p28(bn28_t)} on BingX</b>, and the maker rate at {p28(gn28_m)} against {p28(bn28_m)}.</p>
<p class="src">Sources: <a href="{B_FEE}" target="_blank" rel="noopener">BingX: Perpetual Futures | Fee Schedule</a> (re-read 1 Dec 2026) and <a href="{G_FEES}" target="_blank" rel="noopener">Gate Learn: Gate.com Fees Explained</a> (last updated 4 Nov 2026, read 1 Dec 2026). We could not re-open either page on 5 Dec 2026, so each figure carries the date we actually read it. The rate in your own logged-in order panel always takes precedence.</p>

<h2>Fees side by side, before and after the rebate</h2>
<p>Both exchanges charge the fee on the full position value, not on the margin you post. Gate's help centre puts it directly: position value times the fee rate, regardless of leverage, taken from the position margin. So {s28(1000)} of margin at 10x is a {s28(pos28)} position, and each fill, opening and closing, is charged on {s28(pos28)}.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>BingX (standard)</td><td>{pct(B_MAKER)}</td><td>{pct(B_TAKER)}</td><td>{rb28}%</td><td>{p28(bn28_m)}</td><td>{p28(bn28_t)}</td></tr>
    <tr><td>Gate (VIP 0)</td><td>{pct(G_MAKER)}</td><td>{pct(G_TAKER)}</td><td>{rg28}%</td><td>{p28(gn28_m)}</td><td>{p28(gn28_t)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms. Gate fee basis from the <a href="{G_CALC}" target="_blank" rel="noopener">Gate help centre</a>, checked 26 Nov 2026.</p>
<p>Per fill the gap is small: {s28(fill28g)} on Gate against {s28(fill28b)} on BingX for the same {s28(pos28)} market order. It only matters once you multiply it by a month of trading.</p>

<h2>One month of trading on each</h2>
<p>Take a trader who opens and closes a {s28(pos28)} position {n28} times in a month, about once per working day. That is {s28(pos28 * 2 * n28)} of monthly volume, enough to feel the fees but not enough to move either account off its entry rate.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>List price (either)</th><th>BingX after {rb28}%</th><th>Gate after {rg28}%</th><th>Gap</th></tr></thead>
  <tbody>{rows28}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, VIP or GT discounts and promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>Because the list prices match, a single "list price" column covers both. {"After the rebates, " + cheaper28 + " is cheaper on every row, by " + s28(abs(month28[0][1] - month28[0][3])) + " with market orders both ways, " + s28(abs(month28[1][1] - month28[1][3])) + " on the middle row and " + s28(abs(month28[2][1] - month28[2][3])) + " with limit orders both ways." if cheaper28 else "After the rebates the two come out level."} The middle row is how most people actually trade: a resting limit order to get in, and a market order or triggered stop to get out. Over a year at that pace the gap is about {s28(year28)}.</p>
<p>Look down the columns too. On either exchange, switching from market orders to limit orders both ways cuts the monthly bill by more than half, far more than the gap between venues. The <a href="maker-vs-taker-fees.html">maker vs taker guide</a> covers which orders count as which.</p>

<h2>VIP levels, token discounts and TradFi contracts</h2>
<p>BingX's fee schedule mentions a VIP discount but gives no thresholds or rates, so we do not quote them. Gate sets VIP tiers by assets, average GT holdings over 14 days and 30-day trading volume, and its VIP article lists the VIP 1 thresholds as 2,000 USD of assets, 50 GT and 60,000 USD of volume. Whether one or all three are needed is not stated, and no futures VIP or GT-discount rate was readable, so we quote none.</p>
<p>A second Gate detail: since 1 September 2026, according to a <a href="{G_TRADFI}" target="_blank" rel="noopener">Gate announcement</a>, its USDT-margined perpetuals on traditional assets such as stocks, metals and indices run on their own fee schedule, which also starts at {pct(G_MAKER)} / {pct(G_TAKER)} at VIP 0. If those are the contracts you trade, compare the TradFi schedules, not the crypto ones above.</p>
<p class="src">Gate VIP tiers from <a href="{G_VIP}" target="_blank" rel="noopener">Gate Learn: Gate VIP trading fees and discounts</a> (last updated 4 Nov 2026, checked 26 Nov 2026); TradFi schedule checked 26 Nov 2026. BingX VIP wording from the <a href="{B_FEE}" target="_blank" rel="noopener">BingX fee schedule</a> (re-read 1 Dec 2026).</p>

<h2>Funding and liquidation</h2>
<p>Perpetual futures also carry funding, a payment between long and short holders that keeps the contract near the spot price. The two exchanges settle it at the same moments. BingX settles at 00:00, 08:00 and 16:00 UTC+8, which is 16:00, 00:00 and 08:00 UTC. Gate settles its 8-hour contracts at 00:00, 08:00 and 16:00 UTC. Only positions open at that moment pay or receive anything.</p>
<p>The edges differ. BingX's fee schedule clamps the funding rate between −0.3% and 0.3% per settlement. Gate runs some contracts on a 4-hour cycle and says a contract can switch to hourly settlement when its rate hits the limit, so a position held through a volatile stretch can pay funding more often than three times a day. BingX's schedule says funding does not go to the exchange and Gate says it charges no fee on it, which also means no rebate applies to funding on either. Over several days the live funding rate can outweigh the fee gap; the <a href="how-funding-fees-work.html">funding fees guide</a> shows the arithmetic.</p>
<p>On liquidation, BingX's fee page says a position is liquidated when the margin rate falls to the maintenance margin rate (0.5%) plus the taker fee rate. In other words, the cost of closing is already built into where liquidation sits. We did not confirm Gate's liquidation fee rule for this guide, so we leave it out rather than guess. Either way, the safer move is leverage low enough that one move cannot reach it. The <a href="futures-break-even-price.html">break-even guide</a> shows how fees shift the price you need to reach.</p>
<p class="src">Funding and liquidation: <a href="{B_FEE}" target="_blank" rel="noopener">BingX fee schedule</a> (re-read 1 Dec 2026) and <a href="{G_FUND}" target="_blank" rel="noopener">Gate: Futures Funding Rate and Funding Fee Overview</a> (checked 26 Nov 2026).</p>

<h2>So which one?</h2>
<p>{"On fees alone, <b>" + cheaper28 + "</b> edges it: identical list prices, but a larger rebate share leaves " + cheaper28 + " " + s28(abs(fill28b - fill28g)) + " cheaper per " + s28(pos28) + " taker fill and " + s28(abs(month28[1][1] - month28[1][3])) + " cheaper in the middle row of the monthly table." if cheaper28 else "On fees alone the two are level after the rebates."} That is a modest gap, and it is fair to let other things decide.</p>
<p>Check that the exchange serves your country and lists the contracts and order types you use. The rebate only works on a new account opened through a referral link, so if you are settled on {other28 if cheaper28 else "one of them"}, weigh the move against the saving. For each exchange in depth, read <a href="bingx-futures-fees.html">BingX futures fees explained</a> and <a href="gate-futures-fees.html">Gate futures fees explained</a>, see <a href="okx-vs-bingx-futures-fees.html">OKX vs BingX</a> and <a href="bitget-vs-gate-futures-fees.html">Bitget vs Gate</a>, or compare every venue in the <a href="../index.html#venues">exchange ranking</a>. The <a href="../tools/futures-fee-calculator.html">futures fee calculator</a> takes your own size and trade count.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p><a href="{sign28g}" target="_blank" rel="sponsored nofollow noopener">Sign up to Gate ({rg28}% back)</a> or <a href="{sign28b}" target="_blank" rel="sponsored nofollow noopener">sign up to BingX ({rb28}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account, not one you already have.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>Gate website: click your avatar at the top right; the UID is the first row of Personal Information Overview. Gate app: tap your avatar at the top left, then the top of the page to open User Center. BingX website: hover over the profile icon at the top right; the UID is in the dropdown with a copy icon. BingX app: tap the Profile icon at the upper left; the UID is beside your avatar.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "Gate + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">UID steps from <a href="{G_UID}" target="_blank" rel="noopener">Gate: How to find my Gate UID</a> (checked 26 Nov 2026) and <a href="{B_UID}" target="_blank" rel="noopener">BingX's UID tutorial</a> (checked 27 Nov 2026). More: <a href="gate-uid.html">How to find your Gate UID</a> · <a href="bingx-uid.html">How to find your BingX UID</a> · <a href="../exchanges/gate.html">Gate referral page</a> · <a href="../exchanges/bingx.html">BingX referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">BingX and Gate each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs28 = [
        ("Is BingX or Gate cheaper for futures trading?",
         f"At list price they are the same: {pct(B_MAKER)} maker and {pct(B_TAKER)} taker on a standard BingX account and on Gate VIP 0. After {config['brand']}'s rebates ({rg28}% on Gate, {rb28}% on BingX), the effective taker rate is {p28(gn28_t)} on Gate and {p28(bn28_t)} on BingX, and maker is {p28(gn28_m)} against {p28(bn28_m)}. Rates from each exchange's own fee pages, checked late November and 1 December 2026."),
        ("Do BingX and Gate settle funding at the same time?",
         "Yes, for standard 8-hour contracts. BingX settles at 00:00, 08:00 and 16:00 UTC+8 (16:00, 00:00 and 08:00 UTC) and Gate at 00:00, 08:00 and 16:00 UTC. Gate runs some contracts on a 4-hour cycle and can switch a contract to hourly when its rate hits the limit. Funding is paid between traders, so no rebate applies to it."),
        ("Does leverage change the fee on BingX or Gate?",
         "Not the rate. Both charge the fee on the full position value, so more leverage on the same margin means a bigger position and a bigger fee in dollars. Gate's help centre states the fee applies regardless of leverage and is taken from the position margin."),
    ]
    out.append(dict(
        slug="bingx-vs-gate-futures-fees",
        venue=xg28 if cheaper28 != "BingX" else xb28,
        title=f"BingX vs Gate Futures Fees 2026: Same List Price, Different Real Cost | {config['brand']}",
        h1="BingX vs Gate: <em>the same price tag, until the rebate.</em>",
        crumb="BingX vs Gate fees",
        desc=(f"BingX vs Gate futures fees: both {pct(B_MAKER)} maker / {pct(B_TAKER)} taker at entry level. "
              f"A month of trades in dollars, funding times, VIP and TradFi schedules, and rates after {rb28}% / {rg28}% rebates."),
        lede=(f"BingX and Gate publish identical entry-level futures fees. After a {rg28}% rebate on Gate and {rb28}% on BingX, "
              "one pulls slightly ahead. Here is the gap per trade, per month and per year."),
        published="2026-12-05", modified="2026-12-05", checked="26 Nov – 1 Dec 2026",
        keyword="bingx vs gate",
        body=body28, faqs=faqs28, signup=sign28g if cheaper28 != "BingX" else sign28b,
        side_big=p28(gn28_t if cheaper28 != "BingX" else bn28_t),
        side_label=(f"Gate taker you effectively pay after the {rg28}% rebate (BingX: {p28(bn28_t)})" if cheaper28 != "BingX"
                    else f"BingX taker you effectively pay after the {rb28}% rebate (Gate: {p28(gn28_t)})"),
    ))


    # ---- Bitunix vs Gate futures fees (2026-12-05 오후, 서이오) ------------------------------------------
    # Target query: "bitunix vs gate" / "gate io vs bitunix" (12/5 SERP: iseoptions and madeonsol head-to-head stubs,
    #  generic Bitunix fee reviews — no page doing the dollar maths after rebates, none showing the maker/taker split).
    # No new numbers. 12/5 re-read of both official pages was blocked again (fetch permission), so each fact keeps its check date:
    #  Bitunix (U_FEE dated 7 Sep 2026, checked 26 Nov 2026): VIP0 0.02/0.06, VIP1 0.02/0.05 by meeting any one of
    #   1,000 USDT balance / 1,000,000 USDT 30d futures / 100,000 USDT 30d spot; fee = trading amount x rate;
    #   funding usually 8h at 00/08/16 UTC+8, some low-liquidity pairs hourly (U_TERMS, checked 26 Nov 2026).
    #  Gate (G_FEES last updated 4 Nov 2026, re-read 1 Dec 2026): VIP0 0.02/0.05, charged on open/close/reduce, unfilled free.
    #   G_CALC / G_FUND / G_VIP / G_TRADFI / G_UID checked 26 Nov 2026 (see Gate block).
    #  Bitunix liquidation fee rule, Gate liquidation fee rule and Gate futures VIP rates not verified -> not stated.
    #  No official Bitunix UID article -> generic wording.
    xu29, xg29 = V["bitunix"], V["gate"]
    assert (xu29["maker"], xu29["taker"]) == (U_MAKER, U_TAKER), "Bitunix fee in VENUES no longer matches the verified guide numbers"
    assert (xg29["maker"], xg29["taker"]) == (G_MAKER, G_TAKER), "Gate fee in VENUES no longer matches the verified guide numbers"
    U1_M29, U1_T29 = 0.02, 0.05  # Bitunix VIP 1 (U_FEE, checked 26 Nov 2026)
    ru29, rg29 = xu29["rebate"], xg29["rebate"]
    sign29u, sign29g = link(xu29, "guide-bitunix-vs-gate"), link(xg29, "guide-bitunix-vs-gate")
    def s29(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p29(x):
        x = round(x, 4)
        return pct(x) if x * 1000 == int(x * 1000) else (f"{x:.4f}".rstrip("0") + "%")
    pos29, n29 = 10000, 20
    def leg29(m, t, k): return m * k + t * (2 - k)  # k = maker legs in a round trip
    un29_t, un29_m = net(U_TAKER, ru29), net(U_MAKER, ru29)
    u1n29_t, u1n29_m = net(U1_T29, ru29), net(U1_M29, ru29)
    gn29_t, gn29_m = net(G_TAKER, rg29), net(G_MAKER, rg29)
    rows29, month29 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        u_ = pos29 * leg29(un29_m, un29_t, k) / 100 * n29
        u1_ = pos29 * leg29(u1n29_m, u1n29_t, k) / 100 * n29
        g_ = pos29 * leg29(gn29_m, gn29_t, k) / 100 * n29
        month29.append((u_, g_, u1_))
        lo = "Gate" if g_ < u_ - 1e-9 else ("Bitunix" if u_ < g_ - 1e-9 else "Level")
        rows29 += (f"<tr><td>{h}</td><td>{s29(u_)}</td><td>{s29(g_)}</td><td>{s29(u1_)}</td>"
                   f"<td>{lo}{'' if lo == 'Level' else ' by ' + s29(abs(u_ - g_))}</td></tr>")
    # share of taker fills at which Bitunix VIP 0 and Gate VIP 0 cost the same after rebates
    dt29, dm29 = un29_t - gn29_t, gn29_m - un29_m   # Gate's edge per taker fill, Bitunix's edge per maker fill
    split29 = dm29 / (dt29 + dm29) if (dt29 > 0 and dm29 > 0) else None
    fill29u, fill29g = pos29 * un29_t / 100, pos29 * gn29_t / 100
    mfill29u, mfill29g = pos29 * un29_m / 100, pos29 * gn29_m / 100
    vip1_wins29 = u1n29_t <= gn29_t and u1n29_m <= gn29_m
    body29 = f"""
<h2>The short version</h2>
<p>Bitunix and Gate charge the same for a limit order and different amounts for a market order. A standard Bitunix account (VIP 0) pays <b>{pct(U_MAKER)} maker and {pct(U_TAKER)} taker</b> on futures. A new Gate account sits at VIP 0, which Gate gives as <b>{pct(G_MAKER)} maker and {pct(G_TAKER)} taker</b>. At list price, Gate is one basis point cheaper on every market order and level on every resting limit order.</p>
<p>The rebate makes it closer than that. Through {config['brand']}, {ru29}% of your Bitunix futures fees and {rg29}% of your Gate futures fees come back in USDT every Monday. After that, Gate still wins on taker fills ({p29(gn29_t)} against {p29(un29_t)}), but Bitunix now wins on maker fills ({p29(un29_m)} against {p29(gn29_m)}). Which exchange is cheaper for you depends on how you place orders{", and the tipping point is simple: if more than " + f"{(1 - split29) * 100:.0f}" + "% of your fills are limit orders that rest on the book, Bitunix costs less" if split29 else ""}.</p>
<p class="src">Sources: <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix Fees 2026: Spot, Futures and VIP Rates</a> (dated 7 Sep 2026, checked 26 Nov 2026) and <a href="{G_FEES}" target="_blank" rel="noopener">Gate Learn: Gate.com Fees Explained</a> (last updated 4 Nov 2026, read 1 Dec 2026). We could not re-open either page on 5 Dec 2026, so each figure carries the date we actually read it. The rate in your own logged-in order panel always takes precedence.</p>

<h2>Fees side by side, before and after the rebate</h2>
<p>Both exchanges charge the fee on the full position value, not on the margin you post. Bitunix states it as trading amount × fee rate, where the trading amount is margin times leverage. Gate's help centre says the same in its own words: position value × fee rate, regardless of leverage, taken from the position margin. So {s29(1000)} of margin at 10× is a {s29(pos29)} position, and each fill, opening and closing, is charged on {s29(pos29)}.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>Bitunix (VIP 0)</td><td>{pct(U_MAKER)}</td><td>{pct(U_TAKER)}</td><td>{ru29}%</td><td>{p29(un29_m)}</td><td>{p29(un29_t)}</td></tr>
    <tr><td>Bitunix (VIP 1)</td><td>{pct(U1_M29)}</td><td>{pct(U1_T29)}</td><td>{ru29}%</td><td>{p29(u1n29_m)}</td><td>{p29(u1n29_t)}</td></tr>
    <tr><td>Gate (VIP 0)</td><td>{pct(G_MAKER)}</td><td>{pct(G_TAKER)}</td><td>{rg29}%</td><td>{p29(gn29_m)}</td><td>{p29(gn29_t)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for each exchange. Gate fee basis from the <a href="{G_CALC}" target="_blank" rel="noopener">Gate help centre</a>, checked 26 Nov 2026.</p>
<p>In dollars, a {s29(pos29)} market order costs {s29(fill29g)} on Gate and {s29(fill29u)} on Bitunix after the rebates. A {s29(pos29)} limit order that fills as a maker costs {s29(mfill29u)} on Bitunix and {s29(mfill29g)} on Gate. Neither gap is large on one trade. Both add up over a month.</p>

<h2>The Bitunix VIP 1 row</h2>
<p>The middle row of that table is the one smaller accounts tend to miss. Bitunix's fee page says a VIP tier is reached by meeting any one of three conditions, and for VIP 1 one of them is simply holding a <b>1,000 USDT balance</b>. The other two are 1,000,000 USDT of futures volume or 100,000 USDT of spot volume over 30 days. VIP 1 takes the Bitunix taker rate from {pct(U_TAKER)} to {pct(U1_T29)}, the same as Gate's VIP 0 list price, and after the {ru29}% rebate that is {p29(u1n29_t)}.</p>
<p>{"At VIP 1, Bitunix is cheaper than Gate VIP 0 on both kinds of order after rebates, so the order-mix question goes away." if vip1_wins29 else "At VIP 1 the gap narrows but does not close on every order type."} Gate has VIP tiers too: they are set by assets, average GT holdings over 14 days and 30-day trading volume, and Gate's VIP article lists the VIP 1 thresholds as 2,000 USD of assets, 50 GT and 60,000 USD of volume. Whether one or all three are needed is not stated there, and we could not read Gate's futures VIP rates, so we do not quote a Gate VIP 1 rate.</p>
<p class="src">Bitunix VIP conditions from <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix's fee page</a> (checked 26 Nov 2026). Gate VIP tiers from <a href="{G_VIP}" target="_blank" rel="noopener">Gate Learn: Gate VIP trading fees and discounts</a> (last updated 4 Nov 2026, checked 26 Nov 2026). Holding a balance on any exchange carries its own risk; reach a tier only with money you were going to keep there anyway.</p>

<h2>One month of trading on each</h2>
<p>Take a trader who opens and closes a {s29(pos29)} position {n29} times in a month, about once per working day. That is {s29(pos29 * 2 * n29)} of monthly volume. The table shows the net cost after each rebate, with three common order habits.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Bitunix VIP 0</th><th>Gate VIP 0</th><th>Bitunix VIP 1</th><th>Cheaper at VIP 0</th></tr></thead>
  <tbody>{rows29}</tbody>
</table></div>
<p class="src">Net of {config['brand']}'s rebates ({ru29}% Bitunix, {rg29}% Gate). Arithmetic on the rates above. Funding, slippage, GT discounts and promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>The answer changes with the row. With market orders both ways, Gate is {s29(abs(month29[0][0] - month29[0][1]))} cheaper for the month. With a limit order in and a market order out, which is how many swing traders work, Gate is still ahead by {s29(abs(month29[1][0] - month29[1][1]))}. With limit orders both ways, Bitunix is cheaper by {s29(abs(month29[2][0] - month29[2][1]))}. Bitunix at VIP 1 is cheaper than Gate on every row; its limit-order rate is the same as VIP 0, so the gain is all on market orders.</p>
<p>Be honest about your own fills when you read this. Stop-losses, liquidation-avoiding exits and "just get me out" closes are taker fills, even for patient traders. The <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders count as which, and the column-to-column difference above is smaller than the row-to-row one on either exchange.</p>

<h2>Funding is separate, and lands at the same times</h2>
<p>Perpetual futures also carry funding, a payment between long and short holders that keeps the contract near the spot price. The amount is position value × the funding rate; when the rate is positive, longs pay shorts.</p>
<p>Bitunix says it typically settles every 8 hours at 00:00, 08:00 and 16:00 UTC+8, which is 16:00, 00:00 and 08:00 UTC. Gate settles its 8-hour contracts at 00:00, 08:00 and 16:00 UTC. That is the same three moments of the day. The exceptions differ: some low-liquidity Bitunix pairs settle every hour, and Gate runs some contracts on a 4-hour cycle and can switch a contract to hourly settlement when its rate hits the limit. Funding goes from trader to trader, so no rebate applies to it on either exchange. Over several days of holding, the live funding rate can outweigh the fee gap in the table; the <a href="how-funding-fees-work.html">funding fees guide</a> shows the arithmetic.</p>
<p>Liquidation is charged separately, and the rules differ a lot: see <a href="crypto-liquidation-fees.html">crypto liquidation fees on eight exchanges</a>. The safer habit on both is leverage low enough that one move cannot reach liquidation. The <a href="futures-break-even-price.html">break-even guide</a> shows how fees move the price you need.</p>
<p class="src">Funding: <a href="{U_TERMS}" target="_blank" rel="noopener">Bitunix Academy: terms on the futures trading page</a> (dated 22 Sep 2026, checked 26 Nov 2026) and <a href="{G_FUND}" target="_blank" rel="noopener">Gate: Futures Funding Rate and Funding Fee Overview</a> (checked 26 Nov 2026).</p>

<h2>So which one?</h2>
<p>If you mostly use market orders, Gate is the cheaper of the two at entry level, by {s29(fill29u - fill29g)} per {s29(pos29)} taker fill after rebates. If you mostly rest limit orders, Bitunix is. If you would keep 1,000 USDT on Bitunix anyway, VIP 1 makes Bitunix the cheaper option across the board. One more Gate detail: since 1 September 2026, according to a <a href="{G_TRADFI}" target="_blank" rel="noopener">Gate announcement</a>, its perpetuals on stocks, metals and indices run on a separate fee schedule that also starts at {pct(G_MAKER)} / {pct(G_TAKER)}, so compare that schedule if those are the contracts you trade.</p>
<p>The gaps are small, and fees are only one test. Check that the exchange serves your country and lists the contracts and order types you use. The rebate only works on a new account opened through a referral link. For each exchange in depth, read <a href="bitunix-futures-fees.html">Bitunix futures fees explained</a> and <a href="gate-futures-fees.html">Gate futures fees explained</a>, see <a href="bitget-vs-gate-futures-fees.html">Bitget vs Gate</a> and <a href="okx-vs-bitunix-futures-fees.html">OKX vs Bitunix</a>, or compare every venue in the <a href="../index.html#venues">exchange ranking</a>. The <a href="../tools/futures-fee-calculator.html">futures fee calculator</a> takes your own size and trade count.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p><a href="{sign29u}" target="_blank" rel="sponsored nofollow noopener">Sign up to Bitunix ({ru29}% back)</a> or <a href="{sign29g}" target="_blank" rel="sponsored nofollow noopener">sign up to Gate ({rg29}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account, not one you already have.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>Gate website: click your avatar at the top right; the UID is the first row of Personal Information Overview. Gate app: tap your avatar at the top left, then the top of the page to open User Center. Bitunix: open your profile in the app or on the website; the UID is the account number shown there.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "Bitunix + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">Gate UID steps from <a href="{G_UID}" target="_blank" rel="noopener">Gate: How to find my Gate UID</a> (checked 26 Nov 2026). More: <a href="gate-uid.html">How to find your Gate UID</a> · <a href="../exchanges/bitunix.html">Bitunix referral page</a> · <a href="../exchanges/gate.html">Gate referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Bitunix and Gate each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs29 = [
        ("Is Bitunix or Gate cheaper for futures trading?",
         f"It depends on your orders. At list price both charge {pct(G_MAKER)} maker, and Gate VIP 0 charges {pct(G_TAKER)} taker against {pct(U_TAKER)} on Bitunix VIP 0. After {config['brand']}'s rebates ({ru29}% on Bitunix, {rg29}% on Gate), taker is {p29(gn29_t)} on Gate and {p29(un29_t)} on Bitunix, while maker is {p29(un29_m)} on Bitunix and {p29(gn29_m)} on Gate. Mostly market orders favour Gate; mostly limit orders favour Bitunix. Rates from each exchange's own fee pages, checked late November and 1 December 2026."),
        ("How do I get Bitunix VIP 1 fees?",
         f"Bitunix's fee page says VIP 1 is reached by meeting any one of three conditions: a 1,000 USDT account balance, 1,000,000 USDT of futures volume in 30 days, or 100,000 USDT of spot volume in 30 days. VIP 1 pays {pct(U1_M29)} maker and {pct(U1_T29)} taker on futures, which after a {ru29}% rebate is {p29(u1n29_m)} and {p29(u1n29_t)}. Check Bitunix's current VIP page before relying on it."),
        ("Do Bitunix and Gate settle funding at the same time?",
         "For standard 8-hour contracts, yes. Bitunix typically settles at 00:00, 08:00 and 16:00 UTC+8 (16:00, 00:00 and 08:00 UTC) and Gate at 00:00, 08:00 and 16:00 UTC. Some low-liquidity Bitunix pairs settle hourly, and some Gate contracts run on a 4-hour cycle. Funding is paid between traders, so no rebate applies to it."),
    ]
    cheap_side29 = xg29 if gn29_t <= un29_t else xu29
    out.append(dict(
        slug="bitunix-vs-gate-futures-fees",
        venue=cheap_side29,
        title=f"Bitunix vs Gate Futures Fees 2026: Maker, Taker & After-Rebate Cost | {config['brand']}",
        h1="Bitunix vs Gate: <em>it comes down to how you place orders.</em>",
        crumb="Bitunix vs Gate fees",
        desc=(f"Bitunix vs Gate futures fees: Bitunix {pct(U_MAKER)}/{pct(U_TAKER)} vs Gate VIP 0 {pct(G_MAKER)}/{pct(G_TAKER)}. "
              f"After {ru29}% / {rg29}% rebates, Gate wins on market orders and Bitunix on limit orders."),
        lede=(f"Same price for a limit order, one basis point apart on a market order. After a {ru29}% rebate on Bitunix and {rg29}% on Gate, "
              "each wins on a different kind of fill. Here is where the line falls, per trade and per month."),
        published="2026-12-05", modified="2026-12-05", checked="26 Nov – 1 Dec 2026",
        keyword="bitunix vs gate",
        body=body29, faqs=faqs29, signup=link(cheap_side29, "guide-bitunix-vs-gate"),
        side_big=p29(gn29_t if cheap_side29 is xg29 else un29_t),
        side_label=(f"Gate taker you effectively pay after the {rg29}% rebate (Bitunix: {p29(un29_t)}; Bitunix maker {p29(un29_m)})" if cheap_side29 is xg29
                    else f"Bitunix taker you effectively pay after the {ru29}% rebate (Gate: {p29(gn29_t)})"),
    ))


    # ---- BTCC vs Gate futures fees (2026-12-06, 서이오) -------------------------------------------------------
    # Target query: "btcc vs gate" / "gate io vs btcc" (12/6 SERP: a TradingView broker-compare stub, generic BTCC fee
    #  reviews (tradersunion, bitdegree, fxempire) and CoinGecko listings — no page doing the dollar maths after rebates).
    # Completes the six-venue comparison matrix (this was the last missing pair).
    # No new numbers. Official pages not re-opened on 12/6 (fetch blocked on the previous three runs), so each fact keeps its date:
    #  BTCC (C_FEE, checked 29 Nov 2026): VIP0 0.03/0.055, VIP1 0.025/0.05 (200 USDT value OR 500k futures 30d OR 100k spot 30d),
    #   levels refresh 17:00 UTC daily; fee on full position value (C_ACAD, updated 23 Jul 2026); funding every 8h, exchange
    #   keeps none (C_ACAD2, updated 3 Jun 2026). BTCC funding clock times not verified -> not stated.
    #  Gate (G_FEES last updated 4 Nov 2026, re-read 1 Dec 2026): VIP0 0.02/0.05; G_CALC / G_FUND / G_VIP / G_TRADFI / G_UID
    #   checked 26 Nov 2026 (see Gate block).
    #  BTCC liquidation fee rule, Gate liquidation fee rule and Gate futures VIP rates not verified -> not stated.
    xc30, xg30 = V["btcc"], V["gate"]
    assert (xc30["maker"], xc30["taker"]) == (C0_M, C0_T), "BTCC fee in VENUES no longer matches the verified VIP 0 numbers"
    assert (xg30["maker"], xg30["taker"]) == (G_MAKER, G_TAKER), "Gate fee in VENUES no longer matches the verified guide numbers"
    C1_M30, C1_T30 = 0.025, 0.05  # BTCC VIP 1 (C_FEE, checked 29 Nov 2026)
    rc30, rg30 = xc30["rebate"], xg30["rebate"]
    sign30c, sign30g = link(xc30, "guide-btcc-vs-gate"), link(xg30, "guide-btcc-vs-gate")
    def s30(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p30(x):
        x = round(x, 4)
        return pct(x) if x * 1000 == int(x * 1000) else (f"{x:.4f}".rstrip("0") + "%")
    pos30, n30 = 10000, 20
    def leg30(m, t, k): return m * k + t * (2 - k)  # k = maker legs in a round trip
    cn30_t, cn30_m = net(C0_T, rc30), net(C0_M, rc30)
    c1n30_t, c1n30_m = net(C1_T30, rc30), net(C1_M30, rc30)
    gn30_t, gn30_m = net(G_TAKER, rg30), net(G_MAKER, rg30)
    rows30, month30 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        c_ = pos30 * leg30(cn30_m, cn30_t, k) / 100 * n30
        c1_ = pos30 * leg30(c1n30_m, c1n30_t, k) / 100 * n30
        g_ = pos30 * leg30(gn30_m, gn30_t, k) / 100 * n30
        month30.append((c_, g_, c1_))
        lo = "Gate" if g_ < c_ - 1e-9 else ("BTCC" if c_ < g_ - 1e-9 else "Level")
        rows30 += (f"<tr><td>{h}</td><td>{s30(c_)}</td><td>{s30(g_)}</td><td>{s30(c1_)}</td>"
                   f"<td>{lo}{'' if lo == 'Level' else ' by ' + s30(abs(c_ - g_))}</td></tr>")
    # BTCC's edge per taker fill and Gate's edge per maker fill, after rebates (VIP 0 vs VIP 0)
    dt30, dm30 = gn30_t - cn30_t, cn30_m - gn30_m
    maker_line30 = dt30 / (dt30 + dm30) if (dt30 > 0 and dm30 > 0) else None  # maker share above which Gate is cheaper
    fill30c, fill30g = pos30 * cn30_t / 100, pos30 * gn30_t / 100
    mfill30c, mfill30g = pos30 * cn30_m / 100, pos30 * gn30_m / 100
    vip1_ok30 = c1n30_t <= gn30_t and c1n30_m <= gn30_m
    body30 = f"""
<h2>The short version</h2>
<p>Look only at the published fee tables and Gate is the cheaper of the two. A new Gate account sits at VIP 0, which Gate lists at <b>{pct(G_MAKER)} maker and {pct(G_TAKER)} taker</b> on futures. A new BTCC account also starts at VIP 0, but BTCC's VIP 0 is <b>{pct(C0_M)} maker and {pct(C0_T)} taker</b>. Before any rebate, Gate is one basis point cheaper on a limit order and half a basis point cheaper on a market order.</p>
<p>The rebates pull the two in opposite directions. Through {config['brand']}, {rc30}% of your BTCC futures fees and {rg30}% of your Gate futures fees come back in USDT every Monday. After that, BTCC is the cheaper place for a market order (<b>{p30(cn30_t)}</b> against {p30(gn30_t)}), while Gate stays cheaper for a resting limit order ({p30(gn30_m)} against {p30(cn30_m)}). {"The line between them is easy to remember: if more than " + f"{maker_line30 * 100:.0f}" + "% of your fills are limit orders that sit on the book, Gate costs less; below that, BTCC does." if maker_line30 else ""}</p>
<p class="src">Sources: <a href="{C_FEE}" target="_blank" rel="noopener">BTCC VIP requirements and fee rates</a> (checked 29 Nov 2026) and <a href="{G_FEES}" target="_blank" rel="noopener">Gate Learn: Gate.com Fees Explained</a> (last updated 4 Nov 2026, read 1 Dec 2026). Each figure carries the date we actually read it. Fee tables change, so the rate in your logged-in order panel is the one that applies.</p>

<h2>Fees side by side, before and after the rebate</h2>
<p>Neither exchange charges on the margin you post. BTCC's academy works through a {s30(10000)} position opened at 20x with {s30(500)} of collateral and charges the fee on the full {s30(10000)}. Gate's help centre puts it as position value × fee rate, regardless of leverage, deducted from the position margin. Leverage changes how big a position your margin can open; it never changes the rate.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>BTCC (VIP 0)</td><td>{pct(C0_M)}</td><td>{pct(C0_T)}</td><td>{rc30}%</td><td>{p30(cn30_m)}</td><td>{p30(cn30_t)}</td></tr>
    <tr><td>BTCC (VIP 1)</td><td>{pct(C1_M30)}</td><td>{pct(C1_T30)}</td><td>{rc30}%</td><td>{p30(c1n30_m)}</td><td>{p30(c1n30_t)}</td></tr>
    <tr><td>Gate (VIP 0)</td><td>{pct(G_MAKER)}</td><td>{pct(G_TAKER)}</td><td>{rg30}%</td><td>{p30(gn30_m)}</td><td>{p30(gn30_t)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for each exchange. Fee basis: <a href="{C_ACAD}" target="_blank" rel="noopener">BTCC Academy</a> (updated 23 Jul 2026, checked 29 Nov 2026) and the <a href="{G_CALC}" target="_blank" rel="noopener">Gate help centre</a> (checked 26 Nov 2026).</p>
<p>Put into dollars: a {s30(pos30)} market order costs {s30(fill30c)} on BTCC and {s30(fill30g)} on Gate once the rebates are paid. A {s30(pos30)} limit order that fills as a maker costs {s30(mfill30g)} on Gate and {s30(mfill30c)} on BTCC. Both gaps are small on a single fill. The useful question is how your fills split over a month.</p>

<h2>Why BTCC's VIP 1 changes the answer</h2>
<p>BTCC's VIP table has an unusually low first step. An account moves to VIP 1 when its estimated value reaches <b>200 USDT</b>, after 500,000 USDT of futures volume in 30 days, or after 100,000 USDT of spot volume in 30 days. Meeting any one is enough, and BTCC refreshes levels every day at 17:00 UTC. VIP 1 is {pct(C1_M30)} maker and {pct(C1_T30)} taker, the same taker rate as Gate's VIP 0 list price.</p>
<p>After the {rc30}% rebate that is {p30(c1n30_m)} maker and {p30(c1n30_t)} taker. {"Set against Gate VIP 0 after its rebate, BTCC VIP 1 is level on limit orders and cheaper on market orders, so the order-mix question mostly goes away." if vip1_ok30 else "Against Gate VIP 0 after its rebate, the gap narrows but does not close on every order type."} Most people who fund a futures account at all keep more than 200 USDT on it, so for many readers the VIP 1 row, not the VIP 0 row, is the realistic BTCC price.</p>
<p>Gate runs VIP tiers too, based on assets, average GT holdings over 14 days and 30-day trading volume; its VIP article lists VIP 1 at 2,000 USD of assets, 50 GT and 60,000 USD of volume. It does not say whether one or all three are needed, and we could not read Gate's futures VIP rates, so we do not quote a Gate VIP 1 rate here.</p>
<p class="src">BTCC tiers from <a href="{C_FEE}" target="_blank" rel="noopener">BTCC's VIP fee table</a> (checked 29 Nov 2026). Gate tiers from <a href="{G_VIP}" target="_blank" rel="noopener">Gate Learn: Gate VIP trading fees and discounts</a> (last updated 4 Nov 2026, checked 26 Nov 2026). Any balance held on an exchange is exposed to that exchange; reach a tier only with money you would keep there anyway.</p>

<h2>One month of trading on each</h2>
<p>Take a trader who opens and closes a {s30(pos30)} position {n30} times a month, roughly once each working day; {s30(1000)} of margin at 10x is one way to get there. That is {s30(pos30 * 2 * n30)} of monthly volume. The table gives the net cost after each rebate for three common ways of placing orders.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>BTCC VIP 0</th><th>Gate VIP 0</th><th>BTCC VIP 1</th><th>Cheaper at VIP 0</th></tr></thead>
  <tbody>{rows30}</tbody>
</table></div>
<p class="src">Net of {config['brand']}'s rebates ({rc30}% BTCC, {rg30}% Gate). Arithmetic on the rates above. Funding, slippage, GT discounts, promotions and VIP changes are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>Read it row by row. With market orders in and out, BTCC is {s30(abs(month30[0][0] - month30[0][1]))} cheaper for the month. With a limit order in and a market order out, which is how a lot of swing traders actually work, the gap shrinks to {s30(abs(month30[1][0] - month30[1][1]))}, still in BTCC's favour. With limit orders on both legs, Gate wins by {s30(abs(month30[2][0] - month30[2][1]))}. At VIP 1, BTCC comes out at {s30(month30[0][2])}, {s30(month30[1][2])} and {s30(month30[2][2])} on the three rows, cheaper or level with Gate on all of them.</p>
<p>When you decide which row is yours, count honestly. Stop-losses, take-profits set as market orders and the quick exit when a trade turns against you are all taker fills, however patient you are on entry. The <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders count as which.</p>

<h2>Funding is a separate cost</h2>
<p>Perpetual futures also carry funding, a payment between long and short holders that keeps the contract close to the spot price. It is worked out on position value, and when the rate is positive, longs pay shorts.</p>
<p>BTCC describes funding as a charge longs and shorts pay each other every eight hours, and says the exchange keeps none of it. Gate settles its 8-hour contracts at 00:00, 08:00 and 16:00 UTC, runs some contracts on a 4-hour cycle, and can switch a contract to hourly settlement when its rate reaches the limit. We did not confirm BTCC's settlement clock times, so we do not compare them here. On both exchanges funding moves from trader to trader, which is also why no rebate applies to it. For a position held across several funding times, the live rate can matter more than the fee gaps above; the <a href="how-funding-fees-work.html">funding fees guide</a> shows the arithmetic.</p>
<p>Liquidation is charged separately, and here the two differ a lot: see <a href="crypto-liquidation-fees.html">crypto liquidation fees on eight exchanges</a>. Keeping leverage low enough that one move cannot reach your liquidation price is the better protection on both. The <a href="futures-break-even-price.html">break-even guide</a> shows how fees shift the price a trade needs to reach.</p>
<p class="src">Funding: <a href="{C_ACAD2}" target="_blank" rel="noopener">BTCC Academy: About BTCC fees</a> (updated 3 Jun 2026, checked 29 Nov 2026) and <a href="{G_FUND}" target="_blank" rel="noopener">Gate: Futures Funding Rate and Funding Fee Overview</a> (checked 26 Nov 2026).</p>

<h2>So which one?</h2>
<p>Without a rebate, Gate's entry rates are lower than BTCC's VIP 0 on both order types. With {config['brand']}'s rebates, BTCC is cheaper for market orders by {s30(fill30g - fill30c)} per {s30(pos30)} fill, and Gate is cheaper for resting limit orders by {s30(mfill30c - mfill30g)} per fill. If you would keep 200 USDT or more on BTCC anyway, its VIP 1 rate makes it the cheaper or equal choice on every row above.</p>
<p>Fees are one test among several. BTCC is a futures-focused venue that has operated since 2011, and its VIP table rewards simply keeping a modest balance on the exchange. Gate says that, since 1 September 2026, its perpetuals on stocks, metals and indices use a <a href="{G_TRADFI}" target="_blank" rel="noopener">separate fee schedule</a>, so compare that schedule if those are the contracts you trade. Check that the exchange serves your country, lists what you trade and has an app you are comfortable with when a position moves fast. For each exchange in depth, read <a href="btcc-futures-fees.html">BTCC futures fees explained</a> and <a href="gate-futures-fees.html">Gate futures fees explained</a>, see <a href="btcc-vs-okx-futures-fees.html">BTCC vs OKX</a> and <a href="bitunix-vs-gate-futures-fees.html">Bitunix vs Gate</a>, or compare every venue in the <a href="../index.html#venues">exchange ranking</a>. The <a href="../tools/futures-fee-calculator.html">futures fee calculator</a> takes your own size and trade count.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p><a href="{sign30c}" target="_blank" rel="sponsored nofollow noopener">Sign up to BTCC ({rc30}% back)</a> or <a href="{sign30g}" target="_blank" rel="sponsored nofollow noopener">sign up to Gate ({rg30}% back)</a>. The referral is attached by the link, so there is no code to type. It only works for a new account, not one you already have.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>Gate website: click your avatar at the top right; the UID is the first row of Personal Information Overview. Gate app: tap your avatar at the top left, then the top of the page to open User Center. BTCC: open your account profile in the app or on the website; the UID is the account number shown there.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "BTCC + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">Gate UID steps from <a href="{G_UID}" target="_blank" rel="noopener">Gate: How to find my Gate UID</a> (checked 26 Nov 2026). More: <a href="gate-uid.html">How to find your Gate UID</a> · <a href="../exchanges/btcc.html">BTCC referral page</a> · <a href="../exchanges/gate.html">Gate referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">BTCC and Gate each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs30 = [
        ("Is BTCC or Gate cheaper for futures trading?",
         f"At list price, Gate: {pct(G_MAKER)} maker / {pct(G_TAKER)} taker at VIP 0, against {pct(C0_M)} / {pct(C0_T)} at BTCC VIP 0. After {config['brand']}'s rebates ({rc30}% on BTCC, {rg30}% on Gate), taker is {p30(cn30_t)} on BTCC and {p30(gn30_t)} on Gate, while maker is {p30(gn30_m)} on Gate and {p30(cn30_m)} on BTCC. Mostly market orders favour BTCC; mostly resting limit orders favour Gate. BTCC table checked 29 November 2026, Gate read 1 December 2026."),
        ("How do I get BTCC VIP 1 fees?",
         f"BTCC's table lists three routes and any one is enough: an estimated account value of 200 USDT, 500,000 USDT of futures volume in 30 days, or 100,000 USDT of spot volume in 30 days. VIP 1 is {pct(C1_M30)} maker and {pct(C1_T30)} taker, which after a {rc30}% rebate is {p30(c1n30_m)} and {p30(c1n30_t)}. Levels refresh daily at 17:00 UTC."),
        ("Can I get the rebate on a BTCC or Gate account I already have?",
         f"No. The referral is attached when an account is created, so the {config['brand']} rebate applies only to a new account opened through our link. On that account, {rc30}% of your BTCC futures fees or {rg30}% of your Gate futures fees come back in USDT every Monday. Funding payments are not rebated."),
    ]
    cheap_side30 = xc30 if cn30_t <= gn30_t else xg30
    out.append(dict(
        slug="btcc-vs-gate-futures-fees",
        venue=cheap_side30,
        title=f"BTCC vs Gate Futures Fees 2026: Which Is Cheaper After Rebates? | {config['brand']}",
        h1="BTCC vs Gate: <em>Gate wins the price list, the rebate splits the bill.</em>",
        crumb="BTCC vs Gate fees",
        desc=(f"BTCC vs Gate futures fees: BTCC VIP 0 {pct(C0_M)}/{pct(C0_T)} vs Gate VIP 0 {pct(G_MAKER)}/{pct(G_TAKER)}. "
              f"After {rc30}% / {rg30}% rebates, BTCC wins on market orders, Gate on limit orders. A month in dollars."),
        lede=(f"Gate is cheaper on paper. After a {rc30}% rebate on BTCC and {rg30}% on Gate, each exchange wins a different kind of order, "
              "and BTCC's 200 USDT VIP 1 tier tips it further. Here is the cost per fill and per month."),
        published="2026-12-06", modified="2026-12-06", checked="26 Nov – 1 Dec 2026",
        keyword="btcc vs gate",
        body=body30, faqs=faqs30, signup=link(cheap_side30, "guide-btcc-vs-gate"),
        side_big=p30(cn30_t if cheap_side30 is xc30 else gn30_t),
        side_label=(f"BTCC taker you effectively pay after the {rc30}% rebate (Gate: {p30(gn30_t)}; Gate maker {p30(gn30_m)})" if cheap_side30 is xc30
                    else f"Gate taker you effectively pay after the {rg30}% rebate (BTCC: {p30(cn30_t)})"),
    ))


    # ---- Lowest crypto futures fees, six exchanges ranked after rebates (2026-12-06 저녁, 서이오) -------------------
    # Target query: "lowest futures trading fees crypto" / "cheapest crypto futures exchange" (12/6 SERP: KuCoin blog lists,
    #  thesource.com, crypto.news / beincrypto list posts, OKX Learn — all rank list prices; none ranks the cost after a rebate).
    # No new numbers. Every rate is the one already verified on each exchange's own page, with the date we actually read it:
    #  BTCC  VIP0 0.03/0.055, VIP1 0.025/0.05 (200 USDT value OR 500k futures 30d OR 100k spot 30d) — C_FEE checked 29 Nov 2026
    #  OKX   Lv1 0.02/0.05 — OKX_CALC / OKX_RULES_US re-read 1 Dec 2026
    #  Gate  VIP0 0.02/0.05 — G_FEES (updated 4 Nov 2026) re-read 1 Dec 2026
    #  BingX 0.02/0.05 — B_FEE re-read 1 Dec 2026
    #  Bitget standard 0.02/0.06 — FAQ_URL (updated 20 Aug 2026) checked 23 Nov 2026
    #  Bitunix VIP0 0.02/0.06, VIP1 0.02/0.05 (1,000 USDT balance OR 1M futures 30d OR 100k spot 30d) — U_FEE checked 26 Nov 2026
    # Official pages not re-opened on 12/6 (fetch blocked on recent runs), so the check dates above stay in the text.
    # Prose below names winners; the asserts stop the build if VENUES change so the words can't go stale silently.
    L_SRC = [  # slug, published maker, published taker, source url, source label, checked
        ("btcc", C0_M, C0_T, C_FEE, "BTCC VIP fee table", "29 Nov 2026"),
        ("okx", O_MAKER, O_TAKER, OKX_CALC, "OKX help centre: futures fee calculation", "1 Dec 2026"),
        ("gate", G_MAKER, G_TAKER, G_FEES, "Gate Learn: Gate.com Fees Explained", "1 Dec 2026"),
        ("bingx", B_MAKER, B_TAKER, B_FEE, "BingX perpetual futures fee schedule", "1 Dec 2026"),
        ("bitget", MAKER, TAKER, FAQ_URL, "Bitget Trading Fees FAQ", "23 Nov 2026"),
        ("bitunix", U_MAKER, U_TAKER, U_FEE, "Bitunix Fees 2026", "26 Nov 2026"),
    ]
    for s_, m_, t_, *_ in L_SRC:
        assert (V[s_]["maker"], V[s_]["taker"]) == (m_, t_), f"{s_} fee in VENUES no longer matches the verified guide numbers"
    def p31(x):
        x = round(x, 4)
        return pct(x) if x * 1000 == int(x * 1000) else (f"{x:.4f}".rstrip("0") + "%")
    def s31(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos31, n31 = 10000, 20
    L = []
    for s_, m_, t_, url_, lab_, chk_ in L_SRC:
        x_ = V[s_]; r_ = x_["rebate"]
        nm_, nt_ = net(m_, r_), net(t_, r_)
        cost = [pos31 * (nm_ * k + nt_ * (2 - k)) / 100 * n31 for k in (0, 1, 2)]
        L.append(dict(v=x_, name=x_["name"], slug=s_, m=m_, t=t_, r=r_, nm=nm_, nt=nt_, url=url_, lab=lab_, chk=chk_,
                      cost=cost, list_mm=pos31 * 2 * t_ / 100 * n31))
    by_t = sorted(L, key=lambda e: (e["nt"], e["nm"]))
    by_m = sorted(L, key=lambda e: (e["nm"], e["nt"]))
    win = [min(L, key=lambda e: e["cost"][k]) for k in range(3)]
    list_cheap = sorted(L, key=lambda e: (e["t"], e["m"]))
    assert by_t[0]["slug"] == "btcc" and by_m[0]["slug"] == "bitunix", "ranking changed: rewrite the prose"
    assert [w["slug"] for w in win] == ["btcc", "btcc", "bitunix"], "monthly winners changed: rewrite the prose"
    assert list_cheap[-1]["slug"] in ("bitget", "bitunix") and L[0]["t"] > L[1]["t"], "list-price order changed: rewrite the prose"
    e = {x["slug"]: x for x in L}
    C1_M31, C1_T31 = 0.025, 0.05   # BTCC VIP 1 (C_FEE, checked 29 Nov 2026)
    U1_M31, U1_T31 = 0.02, 0.05    # Bitunix VIP 1 (U_FEE, checked 26 Nov 2026)
    c1n_m, c1n_t = net(C1_M31, e["btcc"]["r"]), net(C1_T31, e["btcc"]["r"])
    u1n_m, u1n_t = net(U1_M31, e["bitunix"]["r"]), net(U1_T31, e["bitunix"]["r"])
    assert c1n_t < e["btcc"]["nt"] and c1n_m >= e["bitunix"]["nm"] and c1n_m - e["bitunix"]["nm"] <= 0.00101 and u1n_t < e["gate"]["nt"], "VIP 1 comparison changed: rewrite the prose"
    rank_rows = "".join(
        f'<tr><td>{i + 1}. <a href="../exchanges/{x["slug"]}.html">{x["name"]}</a></td><td>{pct(x["m"])} / {pct(x["t"])}</td>'
        f'<td>{x["r"]}%</td><td>{p31(x["nm"])}</td><td><b>{p31(x["nt"])}</b></td></tr>' for i, x in enumerate(by_t))
    month_rows = "".join(
        f'<tr><td>{x["name"]}</td><td>{s31(x["list_mm"])}</td><td>{s31(x["cost"][0])}</td><td>{s31(x["cost"][1])}</td><td>{s31(x["cost"][2])}</td></tr>'
        for x in by_t)
    src31 = " · ".join(f'<a href="{x["url"]}" target="_blank" rel="noopener">{x["lab"]}</a> (checked {x["chk"]})' for x in L)
    sign31 = link(e["btcc"]["v"], "guide-lowest-fees")
    sign31u = link(e["bitunix"]["v"], "guide-lowest-fees")
    body31 = f"""
<h2>The short version</h2>
<p>Most "lowest fee" lists rank exchanges by the rate printed on the fee page. On that measure OKX, Gate and BingX tie at the top with <b>{pct(O_MAKER)} maker and {pct(O_TAKER)} taker</b>, Bitget and Bitunix charge {pct(MAKER)} / {pct(TAKER)}, and BTCC comes last on maker at {pct(C0_M)} / {pct(C0_T)} for a new account.</p>
<p>That order is not what you pay if part of the fee comes back. Through {config['brand']}, each exchange returns a different share of your futures fees ({", ".join(f"{x['name']} {x['r']}%" for x in by_t)}). Once you apply it, the ranking turns over: <b>BTCC has the lowest market-order (taker) cost at {p31(e['btcc']['nt'])}</b>, and <b>Bitunix has the lowest limit-order (maker) cost at {p31(e['bitunix']['nm'])}</b>. The exchange with the cheapest list price is not the cheapest place to trade.</p>
<p class="src">Fee sources, each with the date we read it: {src31}. Fee tables change; the rate in your logged-in order panel is the one that applies.</p>

<h2>Six exchanges ranked by what a market order costs</h2>
<p>The table sorts the six exchanges we work with by the taker rate after the rebate, because market orders, stop-losses and most fast exits are taker fills. These are the entry rates for a new account on USDT-margined perpetuals.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Exchange</th><th>Maker / taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>{rank_rows}</tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms. All six charge futures fees on the full position value, not on your margin.</p>
<p>Two things stand out. The gap at the top is narrow: BTCC at {p31(e['btcc']['nt'])} and Gate at {p31(e['gate']['nt'])} are three-tenths of a basis point apart, which is {s31(pos31 * (e['gate']['nt'] - e['btcc']['nt']) / 100)} on a {s31(pos31)} order. The gap at the bottom is wider: Bitget's taker rate after a {e['bitget']['r']}% rebate is still {p31(e['bitget']['nt'])}, because it starts from {pct(TAKER)}. And on limit orders the order is different again, with Bitunix ({p31(e['bitunix']['nm'])}), Gate ({p31(e['gate']['nm'])}) and BingX ({p31(e['bingx']['nm'])}) ahead of BTCC, OKX and Bitget, which all land on {p31(e['btcc']['nm'])}.</p>

<h2>One month, in dollars</h2>
<p>Rates are hard to feel, so here is a single trader on each exchange. They open and close a {s31(pos31)} position {n31} times a month, about once each working day; {s31(1000)} of margin at 10x is one way to get there. That is {s31(pos31 * 2 * n31)} of volume. The first column is the list price with market orders both ways and no rebate. The other three are after the rebate, for three common ways of placing orders.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Exchange</th><th>List, market both ways</th><th>Market in, market out</th><th>Limit in, market out</th><th>Limit in, limit out</th></tr></thead>
  <tbody>{month_rows}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, token discounts, promotions and VIP changes are not included. The table shows costs only and says nothing about whether the trades would make or lose money.</p>
<p>Read down the column that matches how you actually trade. With market orders both ways, BTCC is cheapest at {s31(e['btcc']['cost'][0])} for the month against {s31(e['gate']['cost'][0])} on Gate and {s31(e['bitget']['cost'][0])} on Bitget. With a limit entry and a market exit, BTCC still edges Gate, {s31(e['btcc']['cost'][1])} to {s31(e['gate']['cost'][1])}. If both legs rest on the book as limit orders, Bitunix wins at {s31(e['bitunix']['cost'][2])}, with Gate at {s31(e['gate']['cost'][2])}.</p>
<p>Be honest about which column is yours. Stop-losses, market take-profits and the quick exit when a trade turns are all taker fills, however patient the entry was. The <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders count as which, and the <a href="../tools/futures-fee-calculator.html">fee calculator</a> runs the same sums on your own size and trade count.</p>

<h2>The cheap first VIP step on two of them</h2>
<p>Two of the six have a first VIP tier that ordinary accounts can reach without heavy volume. Meeting any one condition is enough on each.</p>
<ul>
  <li><b>BTCC VIP 1</b>: an estimated account value of 200 USDT, or 500,000 USDT of futures volume in 30 days, or 100,000 USDT of spot volume in 30 days. The rate drops to {pct(C1_M31)} maker / {pct(C1_T31)} taker, which after the {e['btcc']['r']}% rebate is <b>{p31(c1n_m)} / {p31(c1n_t)}</b>. Levels refresh daily at 17:00 UTC.</li>
  <li><b>Bitunix VIP 1</b>: a balance of 1,000 USDT, or 1,000,000 USDT of futures volume in 30 days, or 100,000 USDT of spot volume in 30 days. Taker drops to {pct(U1_T31)}, which after the {e['bitunix']['r']}% rebate is <b>{p31(u1n_t)}</b>, with maker staying at {p31(u1n_m)}.</li>
</ul>
<p>At VIP 1, BTCC's market-order cost falls further ahead of the field, and its limit-order cost of {p31(c1n_m)} is within a tenth of a basis point of Bitunix's {p31(e['bitunix']['nm'])}. Bitunix at VIP 1 overtakes Gate on market orders ({p31(u1n_t)} against {p31(e['gate']['nt'])}). OKX, Gate, BingX and Bitget also run VIP programmes, but their entry thresholds are set by volume or holdings we have not confirmed for every tier, so we do not quote them here. A balance kept on any exchange is exposed to that exchange; reach a tier only with money you would hold there anyway.</p>
<p class="src">BTCC tiers from the <a href="{C_FEE}" target="_blank" rel="noopener">BTCC VIP fee table</a> (checked 29 Nov 2026). Bitunix tiers from <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix Fees 2026</a> (page dated 7 Sep 2026, checked 26 Nov 2026).</p>

<h2>What a fee ranking leaves out</h2>
<p>Trading fees are the cost you can see before you click. Funding is the other one on perpetual futures: a payment between longs and shorts, usually every eight hours, that no rebate touches because the exchange passes it from trader to trader. For a position held for days, funding can outweigh every gap in the tables above. The <a href="how-funding-fees-work.html">funding fees guide</a> shows the arithmetic, and the <a href="futures-break-even-price.html">break-even guide</a> shows how fees move the price a trade needs to reach.</p>
<p>Fees are also only one test. Check that the exchange serves your country, lists the contracts you trade, has deep enough order books that slippage does not eat the saving, and has an app you trust when a position moves fast. For head-to-head detail, see <a href="btcc-vs-gate-futures-fees.html">BTCC vs Gate</a>, <a href="bitunix-vs-gate-futures-fees.html">Bitunix vs Gate</a> and <a href="btcc-vs-bitunix-futures-fees.html">BTCC vs Bitunix</a>, or each exchange on its own: <a href="btcc-futures-fees.html">BTCC</a>, <a href="okx-futures-fees.html">OKX</a>, <a href="gate-futures-fees.html">Gate</a>, <a href="bingx-futures-fees.html">BingX</a>, <a href="bitget-futures-fees.html">Bitget</a>, <a href="bitunix-futures-fees.html">Bitunix</a>. All eleven exchanges we list are in the <a href="../index.html#venues">full ranking</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new account through our link</b><p>For mostly market orders, <a href="{sign31}" target="_blank" rel="sponsored nofollow noopener">sign up to BTCC ({e['btcc']['r']}% back)</a>; for mostly limit orders, <a href="{sign31u}" target="_blank" rel="sponsored nofollow noopener">sign up to Bitunix ({e['bitunix']['r']}% back)</a>. Every other exchange has a sign-up button on its <a href="../index.html#venues">referral page</a>. The referral is attached by the link, so there is no code to type. It only works for a new account.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>Open your profile in the app or on the website; the UID is the account number shown there. Step-by-step guides: <a href="okx-uid.html">OKX</a> · <a href="gate-uid.html">Gate</a> · <a href="bingx-uid.html">BingX</a> · <a href="bitget-uid.html">Bitget</a>.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "BTCC + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Each exchange decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns referral commissions from these exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs31 = [
        ("Which crypto exchange has the lowest futures fees?",
         f"By list price, OKX, Gate and BingX tie at {pct(O_MAKER)} maker / {pct(O_TAKER)} taker for a new account. After {config['brand']}'s rebates, BTCC has the lowest taker cost of the six we compare ({p31(e['btcc']['nt'])}, from {pct(C0_T)} with {e['btcc']['r']}% back) and Bitunix the lowest maker cost ({p31(e['bitunix']['nm'])}, from {pct(U_MAKER)} with {e['bitunix']['r']}% back). Rates checked between 23 November and 1 December 2026 on each exchange's own page."),
        ("Is a fee rebate better than a lower fee rate?",
         f"It depends on the numbers, not the label. A {pct(C0_T)} taker rate with {e['btcc']['r']}% back costs {p31(e['btcc']['nt'])}, less than a {pct(O_TAKER)} rate with {e['okx']['r']}% back ({p31(e['okx']['nt'])}). Multiply the published rate by one minus the rebate share and compare the results. Either way, a rebate only lowers costs; it is not income and does not offset trading losses."),
        ("Can I get the rebate on an exchange account I already have?",
         f"No. The referral is attached when an account is created, so the {config['brand']} rebate applies only to a new account opened through our link. Funding payments are not rebated, only trading fees."),
    ]
    out.append(dict(
        slug="lowest-futures-fees",
        venue=e["btcc"]["v"],
        title=f"Lowest Crypto Futures Fees 2026: 6 Exchanges Ranked After Rebates | {config['brand']}",
        h1="The lowest futures fees <em>are not on the price list.</em>",
        crumb="Lowest futures fees",
        desc=(f"Lowest crypto futures fees in 2026, ranked after rebates: BTCC {p31(e['btcc']['nt'])} taker, Bitunix {p31(e['bitunix']['nm'])} maker. "
              "Six exchanges compared per order and per month in dollars."),
        lede=("OKX, Gate and BingX have the lowest list prices. Once a share of the fee comes back, BTCC is cheapest for market orders "
              "and Bitunix for limit orders. Six exchanges, ranked by what you actually pay."),
        published="2026-12-06", modified="2026-12-06", checked="23 Nov – 1 Dec 2026",
        keyword="lowest futures trading fees crypto",
        body=body31, faqs=faqs31, signup=sign31,
        side_big=p31(e["btcc"]["nt"]),
        side_label=f"BTCC taker you effectively pay after the {e['btcc']['r']}% rebate, the lowest of six (Bitunix maker: {p31(e['bitunix']['nm'])})",
    ))

    # ---- Futures fees and leverage: what 2x-100x costs against your margin (2026-12-07, 서이오) -----------------
    # Target query: "does leverage increase trading fees" / "crypto futures fees leverage" (12/7 SERP: crypto.news opinion,
    #  Coinbase US derivatives help, cryptodaily, Binance blog, OKX Learn list — none tabulates fee as a share of margin by
    #  leverage, and none shows it after a rebate). Existing guides only mention leverage in a sentence or FAQ.
    # No new fee numbers. Rates and check dates are the L_SRC rows above (23 Nov – 1 Dec 2026).
    # Fee basis, each from the exchange's own page (already cited elsewhere in this file):
    #  OKX contract value x contracts x price x rate (OKX_CALC, 1 Dec) · Bitget order value x rate (Bitget fee calc guide, 3 Nov)
    #  Bitunix trading amount x rate (U_FEE, 26 Nov) · Gate position value x rate regardless of leverage, from position margin
    #  (G_CALC, 26 Nov) · BTCC fee on the whole position, $10,000 at 20x on $500 example (C_ACAD, checked 29 Nov)
    #  BloFin commission = notional value x rate (BLOFIN_FEE_URL, re-read 7 Dec 2026 — example rates only, not used as BloFin's rate)
    # Liquidation: OKX forced liquidation charged at current taker rate (OKX_RULES_US, 1 Dec); BingX liquidates at margin rate
    #  <= 0.5% MMR + taker rate (B_FEE, 1 Dec). No exchange's maximum leverage is stated (not verified).
    s32, p32 = s31, p31
    marg32, n32 = 1000, 20
    levs32 = [2, 5, 10, 20, 50, 100]
    T_LIST = O_TAKER  # 0.05%: OKX, Gate, BingX entry taker (tied)
    assert e["okx"]["t"] == e["gate"]["t"] == e["bingx"]["t"] == T_LIST
    cheap32 = by_t[0]  # BTCC, asserted above
    lev_rows32 = ""
    for lv in levs32:
        pos_ = marg32 * lv
        rt_ = pos_ * 2 * T_LIST / 100
        rtn_ = pos_ * 2 * cheap32["nt"] / 100
        lev_rows32 += (f"<tr><td>{lv}×</td><td>{s32(pos_)}</td><td>{s32(rt_)}</td><td>{rt_ / marg32 * 100:.1f}%</td>"
                       f"<td>{s32(rtn_)}</td><td>{rtn_ / marg32 * 100:.2f}%</td></tr>")
    rt100 = marg32 * 100 * 2 * T_LIST / 100
    rt10 = marg32 * 10 * 2 * T_LIST / 100
    # same position, different margin
    pos32 = 10000
    same_rows32 = "".join(
        f"<tr><td>{s32(pos32 / lv)} at {lv}×</td><td>{s32(pos32)}</td><td>{s32(pos32 * 2 * T_LIST / 100)}</td><td>{pos32 * 2 * T_LIST / 100 / (pos32 / lv) * 100:.1f}%</td></tr>"
        for lv in (2, 10, 50))
    # per-exchange at 20x on $1,000 margin, market in / market out, after rebate
    lv20 = 20
    ex_rows32 = "".join(
        f'<tr><td><a href="../exchanges/{x["slug"]}.html">{x["name"]}</a></td><td>{pct(x["t"])}</td><td>{x["r"]}%</td>'
        f'<td>{s32(marg32 * lv20 * 2 * x["t"] / 100)}</td><td><b>{s32(marg32 * lv20 * 2 * x["nt"] / 100)}</b></td>'
        f'<td>{marg32 * lv20 * 2 * x["nt"] / 100 / marg32 * 100:.2f}%</td></tr>' for x in by_t)
    month20_list = marg32 * lv20 * 2 * T_LIST / 100 * n32
    month20_cheap = marg32 * lv20 * 2 * cheap32["nt"] / 100 * n32
    month5_list = marg32 * 5 * 2 * T_LIST / 100 * n32
    entry50 = 50 * T_LIST  # entry taker fee as % of margin at 50x
    sign32 = link(cheap32["v"], "guide-leverage-fees")
    body32 = f"""
<h2>The short version</h2>
<p>Leverage does not change the fee <i>rate</i>. It changes what the rate is charged on. Futures exchanges work the fee out on the full value of the position, so {s32(marg32)} of margin at 20× opens a {s32(marg32 * 20)} position, and every fill is charged on the {s32(marg32 * 20)}. The rate stays the same; the bill grows with the position.</p>
<p>That has one consequence most traders feel before they can name it. Measured against the money you actually put in, fees scale in a straight line with leverage. At a {pct(T_LIST)} taker rate, a market-order round trip costs <b>{2 * T_LIST * 10:.0f}% of your margin at 10×</b> and <b>{2 * T_LIST * 100:.0f}% at 100×</b>, before the price has moved at all. This guide puts those numbers in one table, shows what a fee rebate does to them, and explains why the fee also eats into your distance to liquidation.</p>
<p class="src">Rates used: the entry-level taker fees we checked on each exchange's own page between 23 November and 1 December 2026 (sources listed in our <a href="lowest-futures-fees.html">lowest futures fees ranking</a>). Your logged-in fee page always applies.</p>

<h2>What the fee is charged on</h2>
<p>Every exchange we cover says the same thing in its own words. OKX gives the formula as contract value × number of contracts × price × fee rate. Bitget's fee guide calls it order value × fee rate, Bitunix trading amount × fee rate, and BloFin's help centre commission = notional value × fee rate. Gate's help centre adds the part people miss: the fee is position value × fee rate <i>regardless of leverage</i>, and it is taken from the position margin. BTCC's academy uses an example close to the one below: a $10,000 position opened at 20× may need only $500 of collateral, but the fee is worked out on the whole $10,000.</p>
<p>You pay it twice per trade, once when you open and once when you close. Open with a market order and you pay the taker rate; rest a limit order on the book and you usually pay the lower maker rate. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> covers which is which.</p>
<p class="src">Sources: <a href="{OKX_CALC}" target="_blank" rel="noopener">OKX</a> (read 1 Dec 2026), <a href="https://www.bitget.com/academy/Fee-Structure-and-Fee-Calculations-on-Bitget" target="_blank" rel="noopener">Bitget</a> (3 Nov 2026), <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix</a> (26 Nov 2026), <a href="{G_CALC}" target="_blank" rel="noopener">Gate</a> (26 Nov 2026), <a href="{C_ACAD}" target="_blank" rel="noopener">BTCC</a> (29 Nov 2026), <a href="{BLOFIN_FEE_URL}" target="_blank" rel="noopener">BloFin</a> (7 Dec 2026).</p>

<h2>Fees as a share of your margin, 2× to 100×</h2>
<p>Here is a trader with {s32(marg32)} of margin who opens and closes one position with market orders. The middle columns use a {pct(T_LIST)} taker rate, the entry rate at OKX, Gate and BingX. The last two use the lowest taker cost after a rebate among the six exchanges we compare: {cheap32['name']}'s {pct(cheap32['t'])}, with {cheap32['r']}% back through {config['brand']}, which leaves {p32(cheap32['nt'])}.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Leverage</th><th>Position</th><th>Round trip at {pct(T_LIST)}</th><th>Of margin</th><th>{cheap32['name']} after rebate</th><th>Of margin</th></tr></thead>
  <tbody>{lev_rows32}</tbody>
</table></div>
<p class="src">Arithmetic: position × 2 fills × taker rate. Funding, slippage and VIP discounts not included. Leverage levels are illustrations; each exchange sets its own maximum per contract. This is a cost table, not a forecast.</p>
<p>The rate never moved, yet the bill went from {s32(marg32 * 2 * 2 * T_LIST / 100)} to {s32(rt100)}. At 100×, one market-order round trip takes a tenth of the margin. A trader who does that {n32} times a month at 20× pays {s32(month20_list)} in fees on a {s32(marg32)} account at list price, or {s32(month20_cheap)} after the best rebate here. At 5× it would be {s32(month5_list)}.</p>

<h2>Same position, different leverage: same fee</h2>
<p>The flip side is worth knowing too. If the position size stays the same, leverage changes nothing about the fee in dollars. A {s32(pos32)} position costs the same whether you back it with a lot of margin or a little:</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Margin and leverage</th><th>Position</th><th>Round trip at {pct(T_LIST)}</th><th>Of margin</th></tr></thead>
  <tbody>{same_rows32}</tbody>
</table></div>
<p>So "high leverage makes fees expensive" is only half right. What makes fees expensive is a large position relative to your money. Leverage is simply the thing that lets you open one. If you lower leverage but keep the position the same size by adding margin, the fee does not fall; your risk of liquidation does.</p>

<h2>Why the fee also brings liquidation closer</h2>
<p>With leverage, the distance between your entry and liquidation shrinks roughly in step with the leverage you pick. At 50×, a move of a little under 2% against you can end the position, and maintenance margin makes the real figure smaller still. Now put the opening fee next to that. A {pct(T_LIST)} taker fee at 50× is {entry50:.1f}% of your margin, paid before the trade has done anything.</p>
<p>The exchanges build this in. Gate says the fee comes out of the position margin. BingX's fee schedule says a position is liquidated when the margin rate falls to the 0.5% maintenance margin rate plus the taker fee rate, so the cost of closing is reserved in advance. OKX says a forced liquidation is charged at the taker rate of your current level, on top of the loss. In every case, the higher the leverage, the bigger the share of a thin buffer that fees take. A rebate lowers the cost you end up paying, but it is paid back afterwards and does nothing to widen that buffer in the moment. What each venue charges when it does force-close you is in our <a href="crypto-liquidation-fees.html">liquidation fee comparison</a>.</p>
<p class="src">Liquidation rules: <a href="{B_FEE}" target="_blank" rel="noopener">BingX fee schedule</a> and <a href="{OKX_RULES_US}" target="_blank" rel="noopener">OKX trading fee rules</a> (both read 1 Dec 2026), <a href="{G_CALC}" target="_blank" rel="noopener">Gate futures fee calculation</a> (26 Nov 2026). Our <a href="futures-break-even-price.html">break-even guide</a> shows how fees move the price you need to reach.</p>

<h2>The same 20× trade on six exchanges</h2>
<p>Holding everything else equal, {s32(marg32)} of margin at {lv20}×, market in and market out, here is what one round trip costs on each exchange we compare, before and after {config['brand']}'s rebate. Sorted by the cost after rebate.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Exchange</th><th>Taker</th><th>Rebate</th><th>List cost</th><th>After rebate</th><th>Of margin</th></tr></thead>
  <tbody>{ex_rows32}</tbody>
</table></div>
<p class="src">Entry-level taker rates checked 23 Nov – 1 Dec 2026 (BTCC and Bitunix at VIP 0). Effective cost = list cost × (1 − rebate share).</p>
<p>The gap between the first and last rows is real money at this size, but notice that it is smaller than the gap between 5× and 20× in the first table. Choosing the position size is the biggest fee decision a futures trader makes. The exchange and the rebate come after.</p>

<h2>Practical ways to keep leveraged fees down</h2>
<ul>
  <li><b>Size the position first, then pick leverage.</b> Decide how large a position your plan needs; leverage only decides how much margin backs it. Fees follow the position.</li>
  <li><b>Check fees against margin, not just the rate.</b> Multiply the round-trip rate by your leverage. If the answer is several percent of your margin, the trade has to move a long way before it pays for itself.</li>
  <li><b>Use limit orders where you can.</b> Maker rates are well below taker rates on every exchange above, and that saving scales with leverage too.</li>
  <li><b>Trade less often.</b> Each round trip pays the fee twice. Fewer, better-planned trades cost less at any leverage. Our <a href="crypto-scalping-fees.html">scalping fees guide</a> shows how fast frequent trading adds up.</li>
  <li><b>Watch funding.</b> Funding is also charged on the full position value, so it scales with leverage the same way. See <a href="how-funding-fees-work.html">how funding fees work</a>.</li>
  <li><b>Get part of the fee back.</b> A <a href="how-fee-rebates-work.html">fee rebate</a> returns a share of every fee you pay. It does not change the risk, only the cost.</li>
</ul>
<p>To run your own numbers, put your position size and trade count into the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Pick an exchange and open a new account through our link</b><p>For the lowest taker cost in the table above, <a href="{sign32}" target="_blank" rel="sponsored nofollow noopener">sign up to {cheap32['name']} ({cheap32['r']}% back)</a>, or choose any exchange from the <a href="../index.html#venues">full ranking</a>. The referral is attached by the link, so there is no code to type. It only works for a new account.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>It is the account number shown on your profile in the app or on the website. Step-by-step pages: <a href="okx-uid.html">OKX</a> · <a href="bitget-uid.html">Bitget</a> · <a href="bingx-uid.html">BingX</a> · <a href="gate-uid.html">Gate</a>.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "{cheap32['name']} + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly, and higher leverage brings liquidation closer. You can lose your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Each exchange decides which countries it serves and what leverage it offers there, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns referral commissions from these exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs32 = [
        ("Does leverage increase trading fees in crypto futures?",
         f"Not the rate. Exchanges charge the fee on the full position value, so higher leverage lets the same margin open a bigger position, and the fee on that position is bigger. At a {pct(T_LIST)} taker rate, a market-order round trip costs {2 * T_LIST * 10:.0f}% of your margin at 10x and {2 * T_LIST * 100:.0f}% at 100x."),
        ("Are futures fees charged on margin or on position size?",
         "On position size. OKX, Bitget, Bitunix, Gate, BTCC and BloFin all describe the fee as the position (or order, or notional) value times the fee rate. Gate adds that this applies regardless of leverage and that the fee is taken from the position margin."),
        ("Does a fee rebate change my liquidation price?",
         f"No. You pay the normal fee when you trade and the rebate is paid back afterwards, every Monday in USDT for {config['brand']}. It lowers what the trade finally costs you but does not add margin to an open position, so it does not move liquidation."),
    ]
    out.append(dict(
        slug="futures-fees-leverage",
        venue=cheap32["v"],
        title=f"Futures Fees and Leverage: What 10x, 20x and 100x Cost Your Margin | {config['brand']}",
        h1="Leverage doesn't change the fee rate. <em>It changes what the rate costs you.</em>",
        crumb="Futures fees and leverage",
        desc=(f"Does leverage increase futures fees? The rate stays the same, but a round trip costs {2 * T_LIST * 10:.0f}% of margin at 10x "
              f"and {2 * T_LIST * 100:.0f}% at 100x. Tables for 2x–100x, six exchanges, and after rebates."),
        lede=("Exchanges charge futures fees on the full position, not your margin. So the rate never moves, but the share of your money it takes "
              "rises in step with leverage, and so does the bite it takes out of your distance to liquidation."),
        published="2026-12-07", modified="2026-12-07", checked="23 Nov – 7 Dec 2026",
        keyword="does leverage increase trading fees",
        body=body32, faqs=faqs32, signup=sign32,
        side_big=f"{2 * T_LIST * 20:.0f}%",
        side_label=f"Of your margin: one market-order round trip at 20× and {pct(T_LIST)} taker. After {cheap32['name']}'s {cheap32['r']}% rebate: {2 * cheap32['nt'] * 20:.2f}%",
    ))

    # ---- Bitunix sign-up, KYC and UID (2026-12-07, 서이오) -------------------------------------------------
    # Target query: "bitunix sign up" / "how to register on bitunix" (SERP 12/7: tradingfinder registration/verification
    # pages, cryptowinrate KYC page; no page that carries the reader on to UID + fee rebate).
    # Read 2026-12-07 on Bitunix's own help centre:
    #  U_REG_APP (id=113, "Last updated on 2026-11-17", verbatim): tap [Sign Up] in the middle of the page -> email or phone +
    #    password, agree, [Sign Up] -> verification code, [Access Bitunix]. "After registering, complete identity verification
    #    (KYC): Bitunix requires all users to complete it." If a friend's invitation link does not open: scan their QR code, or
    #    register in the App and enter the invitation code. FAQ: "No. The invitation code is optional."
    #  U_REG_WEB (id=114, 2026-05-13): [Sign Up] upper right -> email/phone + password -> code -> [Access Bitunix].
    #  U_KYC (id=125, "Last updated on 2026-08-13", verbatim, app-based): profile icon -> profile/username area ->
    #    Identity Verification -> Basic Verification -> Verify Now; "Valid government-issued ID, selfie holding your ID,
    #    proof of address (Advanced Verification only)"; "usually completed within minutes to 24 hours".
    #    App guide id=124 (dated 2026-11-13) words the menu path differently (avatar -> Security -> Identity Verification),
    #    so the text says the label may differ. KYC tier withdrawal limits (id=126) were summary-only -> NOT stated.
    #  U_GA (id=234, 2026-05-13): web profile icon top right -> Security -> Google Authenticator -> scan QR / 16-char key,
    #    6-digit code; keep the backup key.
    #  U_CS (id=196, "Last updated on 2026-08-06"): asks users to quote their UID in support e-mails; staff never ask for
    #    passwords or 2FA codes. No Bitunix page found that shows where the UID is displayed -> said so in the text.
    #  Fees: reuse U_FEE numbers (VIP 0 0.02/0.06, checked 26 Nov 2026).
    HC = "https://www.bitunix.com/hub/helpcenter/article/"
    U_REG_APP = HC + "how-to-register-an-account-on-bitunix-app?id=113"
    U_REG_WEB = HC + "how-to-register-an-account-on-bitunix-web?id=114"
    U_KYC = HC + "how-to-complete-identity-verification-kyc-on-bitunix-web?id=125"
    U_KYC_APP = HC + "how-to-complete-identity-verification-kyc-on-bitunix-app?id=124"
    U_GA = HC + "operation-guide-for-binding-google-authenticator-web?id=234"
    U_CS = HC + "how-to-contact-bitunix-customer-service?id=196"
    xu33 = V["bitunix"]
    assert (xu33["maker"], xu33["taker"]) == (U_MAKER, U_TAKER), "Bitunix fee in VENUES no longer matches the verified guide numbers"
    r33 = xu33["rebate"]
    sign33 = link(xu33, "guide-bitunix-signup")
    def s33(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos33, n33 = 5000, 20
    rt33 = pos33 * U_TAKER / 100 * 2                       # market in, market out
    mix33 = pos33 * (U_MAKER + U_TAKER) / 100               # limit in, market out
    mo33, momix33 = rt33 * n33, mix33 * n33
    body33 = f"""
<h2>The short version</h2>
<p>Opening a Bitunix account takes three screens: tap <b>Sign Up</b>, enter an email address or phone number with a password, then type the verification code Bitunix sends you and tap <b>Access Bitunix</b>. After that, Bitunix's own registration guide is direct about the next step: "Bitunix requires all users to complete" identity verification.</p>
<p>The order matters more than the speed. A fee rebate only attaches to an account at the moment it is created, so the link you register through decides whether part of your futures fees ever comes back. This guide walks through registration on the app and the website, verification, two-factor security, where to look for your UID, and what {r33}% back on Bitunix fees is worth in dollars.</p>
<p class="src">Sources: Bitunix Help Center, <a href="{U_REG_APP}" target="_blank" rel="noopener">How to Register an Account on Bitunix App</a> (last updated 17 Nov 2026) and <a href="{U_REG_WEB}" target="_blank" rel="noopener">How to Register an Account on Bitunix (Web)</a>, both read 7 Dec 2026. Screens and labels can change after an app update.</p>

<h2>Before you start</h2>
<ul>
  <li><b>Check that Bitunix serves your country.</b> Exchanges set their own restricted regions. Read Bitunix's terms before you deposit anything. {config['brand']} is not for residents of the Republic of Korea or the United States.</li>
  <li><b>Use a new email or phone number.</b> A rebate can only be attached to a brand-new account. If you already have a Bitunix account, it cannot be moved under a referral later.</li>
  <li><b>Have your ID ready.</b> Verification asks for a government-issued ID and a live photo of you, so do it somewhere with good light and a working camera.</li>
</ul>

<h2>Step 1: register on the app or website</h2>
<p>Open our <a href="{sign33}" target="_blank" rel="sponsored nofollow noopener">Bitunix sign-up link</a> on the device you want to use. The referral is carried by the link itself, so there is no code to type.</p>
<ol class="gd-steps">
  <li><div><b>Tap or click Sign Up</b><p>In the app the button sits in the middle of the page; on the website it is in the upper-right corner.</p></div></li>
  <li><div><b>Enter your email or phone number and a password</b><p>For a phone number, pick your country code first. Tick the agreement box and press Sign Up again.</p></div></li>
  <li><div><b>Enter the verification code</b><p>Bitunix sends a code by email or SMS. Type it in and press Access Bitunix to finish.</p></div></li>
</ol>
<p style="margin-top:20px">Bitunix's FAQ says an invitation code is optional, which is true: you can register without one. You just would not have a rebate attached. If our link does not open the sign-up page properly, stop before you register and message us on Telegram rather than signing up elsewhere, because a finished account cannot be linked afterwards.</p>

<h2>Step 2: verify your identity</h2>
<p>Bitunix's verification guide describes the flow from the profile menu: open your profile, choose <b>Identity Verification</b>, then <b>Basic Verification</b> and <b>Verify Now</b>. You fill in your personal details, photograph the front and back of your ID, and finish with a face check. A second Bitunix guide, updated in November, routes to the same screen through the Security menu, so the exact path can differ between app versions. Look for Identity Verification in either place.</p>
<p>According to that guide, Bitunix asks for a "valid government-issued ID" and a selfie holding it, with proof of address needed only for Advanced Verification. It says reviews are "usually completed within minutes to 24 hours." Use the original document, not a scan or a screenshot of one.</p>
<p>Bitunix's KYC pages tie withdrawals and other services to your verification level. We have not repeated its limits here because they are set by Bitunix and can change; your own account page shows the ones that apply to you.</p>
<p class="src">Sources: <a href="{U_KYC}" target="_blank" rel="noopener">How to Complete KYC Verification on Bitunix</a> (last updated 13 Aug 2026) and the <a href="{U_KYC_APP}" target="_blank" rel="noopener">App KYC guide</a>, read 7 Dec 2026.</p>

<h2>Step 3: turn on two-factor authentication</h2>
<p>Do this before you deposit. On the website, click the profile icon at the top right and open <b>Security</b>, then link <b>Google Authenticator</b>: scan the QR code (or type the 16-character key) into your authenticator app and enter the 6-digit code it shows. Bitunix's guide tells you to store the backup key somewhere safe, because you need it to recover 2FA if you lose your phone. Write it down offline. Never paste it into a chat, ours included.</p>
<p class="src">Source: <a href="{U_GA}" target="_blank" rel="noopener">Operation Guide for Binding Google Authenticator (Web)</a>, read 7 Dec 2026.</p>

<h2>Step 4: find your UID</h2>
<p>Your UID is the account number Bitunix uses to identify you. Bitunix's own customer service guide asks you to put it in the subject line of any support email, which tells you how central it is. What we could not find on Bitunix's help centre, as of 7 December 2026, is a page that shows exactly where the UID is displayed. Start with your profile (the avatar at the top left of the app, or the profile icon at the top right of the website), which is where account details are kept. If you cannot spot it, message us and we will help you locate it.</p>
<p>The UID is safe to share with a rebate service. It identifies the account; it does not let anyone log in or move funds. Your password, 2FA codes, backup key and API keys are a different matter: Bitunix says its staff will never ask for them, and neither will we.</p>
<p class="src">Source: <a href="{U_CS}" target="_blank" rel="noopener">How to Contact Bitunix Customer Service</a> (last updated 6 Aug 2026), read 7 Dec 2026.</p>

<h2>Step 5: register the UID for the rebate</h2>
<p>Send "Bitunix + your UID" to <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a> on Telegram. We check that the account sits under our referral and confirm within 24 hours. From then on, {r33}% of the futures trading fees you pay on Bitunix comes back in USDT every Monday. The minimum payout is 10 USDT; anything smaller rolls into the next week.</p>

<h2>What {r33}% back is worth</h2>
<p>A standard (VIP 0) Bitunix account pays {pct(U_MAKER)} maker and {pct(U_TAKER)} taker on perpetual futures, charged on the full position value each time an order fills. Here is a {s33(pos33)} position opened and closed {n33} times in a month:</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Per month</th><th>Market in, market out</th><th>Limit in, market out</th></tr></thead>
  <tbody>
    <tr><td>Fee per round trip</td><td>{s33(rt33)}</td><td>{s33(mix33)}</td></tr>
    <tr><td>Fees paid to Bitunix ({n33} round trips)</td><td>{s33(mo33)}</td><td>{s33(momix33)}</td></tr>
    <tr><td>{config['brand']} rebate ({r33}%)</td><td>+{s33(mo33 * r33 / 100)}</td><td>+{s33(momix33 * r33 / 100)}</td></tr>
    <tr class="tot"><td>Net trading cost</td><td>{s33(mo33 * (1 - r33 / 100))}</td><td>{s33(momix33 * (1 - r33 / 100))}</td></tr>
  </tbody>
</table></div>
<p class="src">VIP 0 rates from <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix's fee page</a>, checked 26 Nov 2026. Funding, slippage and VIP discounts are not included. This is arithmetic on costs, not a forecast of anyone's trading.</p>
<p>In rate terms, the rebate brings the taker fee you effectively pay from {pct(U_TAKER)} to <b>{pct(net(U_TAKER, r33))}</b>, and maker from {pct(U_MAKER)} to {pct(net(U_MAKER, r33))}. Our <a href="bitunix-futures-fees.html">Bitunix futures fees guide</a> covers the VIP tiers and funding in detail, and the <a href="lowest-futures-fees.html">lowest futures fees ranking</a> shows how that compares with five other exchanges after rebates.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A rebate lowers your costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Bitunix decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from Bitunix and shares part of it with you as the rebate.</p>
</div>
"""
    faqs33 = [
        ("Do I need an invitation code to sign up on Bitunix?",
         f"No. Bitunix's own FAQ says the invitation code is optional. But a fee rebate can only be attached when the account is created, so if you want {r33}% of your futures fees back through {config['brand']}, register through our link. The referral is carried by the link, so there is nothing to type."),
        ("Is KYC required on Bitunix?",
         "Bitunix's registration guide says it requires all users to complete identity verification after registering. Basic verification uses a government-issued ID and a live photo; Bitunix says reviews usually take from minutes to 24 hours. Proof of address is only needed for Advanced Verification."),
        ("Can I add a referral to my existing Bitunix account?",
         "No. A referral is fixed when the account is created, so an existing account cannot be moved under a rebate link afterwards. You would need to open a new account, using details Bitunix allows, through the referral link."),
    ]
    out.append(dict(
        slug="bitunix-sign-up",
        venue=xu33,
        title=f"Bitunix Sign Up 2026: Register, Verify (KYC) and Claim a {r33}% Fee Rebate | {config['brand']}",
        h1="Signing up on Bitunix, <em>in the order that keeps your rebate.</em>",
        crumb="Bitunix sign-up guide",
        desc=(f"How to sign up on Bitunix on the app or website, pass identity verification, set up 2FA, find your UID and get "
              f"{r33}% of your futures fees back every week. Steps from Bitunix's own help centre."),
        lede=("Three screens to register, one ID check, one security setting, then your UID. Here is each step as Bitunix describes it, "
              f"and the one thing to get right first: the link you register through decides whether {r33}% of your fees comes back."),
        published="2026-12-07", modified="2026-12-07", checked="7 Dec 2026 (sign-up steps) · 26 Nov 2026 (fees)",
        keyword="bitunix sign up",
        body=body33, faqs=faqs33, signup=sign33,
        side_big=pct(net(U_TAKER, r33)), side_label=f"Bitunix VIP 0 taker you effectively pay after the {r33}% rebate (standard {pct(U_TAKER)})",
    ))

    # ---- BTCC sign-up, KYC and UID (2026-12-08, 서이오) -----------------------------------------------------
    # Target query: "btcc sign up" / "how to register on btcc" (SERP 12/8: intercom.help referral-spam articles,
    # chat.together.ai pages, cryptowinrate KYC page; no page that carries the reader on to UID + fee rebate).
    # Read 2026-12-07/08 on BTCC's own site:
    #  C_REG_AC (academy "How to Register an Account on BTCC", "Last updated: 2026-04-10"): [Register] top right -> email +
    #    "make a secure password" (or Google / Apple / MetaMask) -> "Referral Code" box if you have one -> [Next] + CAPTCHA ->
    #    four-digit code by email -> choose country or region of residency -> [Next]. Calls ID step Level 1, selfie Level 2.
    #  C_REG_SC (support "How to Register a BTCC Account?", "Updated on July 2, 2025"): app -> [Login] on home page ->
    #    mobile number (country code) or email; each email or mobile number can register only one account;
    #    "If you have an invitation code during registration, please enter it as well." (coupon amount on that page NOT used)
    #  C_REG_3P (support, "Updated on August 18, 2026"): Google, Apple or Telegram; "If you have a referral code, make sure it
    #    is entered correctly before authorizing your third-party account."; "BTCC will never ask for your wallet's seed
    #    phrase or private key."
    #  C_KYC (support "What Is KYC Verification", no date): "strongly recommended" (not stated as mandatory); identity
    #    document then facial verification; passport, national ID, driver's licence or residence permit, valid + readable;
    #    review "usually just take several seconds", >5 min -> Live Chat; unlocks higher deposit/withdrawal limits and more
    #    campaigns; live trading not restricted by verification level. App: top-left of Home -> Account Settings ->
    #    Identity Verification -> Start verification.
    #  C_SEC (support "How to secure your BTCC account", no date): bind mobile + email, enable Google Authentication,
    #    withdrawal verification asks a code every withdrawal; app: top-left icon -> Security Settings.
    #  The Google Authenticator article body did not load -> no 2FA steps quoted. No BTCC page found that says where the UID
    #    is displayed -> said so in the text. Fees: reuse C_FEE numbers (VIP0 0.03/0.055, VIP1 0.025/0.05, checked 29 Nov 2026).
    SC = "https://www.btcc.com/en-US/support-center/detail/"
    C_REG_AC = "https://www.btcc.com/en-US/academy/btcc-guide/how-to-register-an-account-on-btcc"
    C_REG_SC = SC + "12136179899033"
    C_REG_3P = SC + "12133844259353"
    C_KYC = SC + "16402715792665"
    C_SEC = SC + "12318011925017"
    assert (xc["maker"], xc["taker"]) == (C0_M, C0_T), "BTCC fee in VENUES no longer matches the verified guide numbers"
    r34 = xc["rebate"]
    sign34 = link(xc, "guide-btcc-signup")
    def s34(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos34, n34 = 5000, 20
    rt34 = pos34 * C0_T / 100 * 2                 # market in, market out, VIP 0
    mix34 = pos34 * (C0_M + C0_T) / 100           # limit in, market out, VIP 0
    rt34v1 = pos34 * 0.05 / 100 * 2               # market in, market out, VIP 1
    mo34, momix34, mo34v1 = rt34 * n34, mix34 * n34, rt34v1 * n34
    body34 = f"""
<h2>The short version</h2>
<p>A BTCC account needs an email address or phone number, a password, a verification code and your country of residence. On the website that is two short screens; on the app it starts from the <b>Login</b> button on the home page. Identity verification comes next, and BTCC says it usually takes seconds.</p>
<p>What decides your trading costs for the life of the account happens on the first screen, not the last. A fee rebate is attached when the account is created, through the referral the sign-up form carries. Register through a rebate link and {r34}% of the futures fees you pay on BTCC comes back to you every week. Register without one and that option is gone for that account. This guide covers each step as BTCC's own help pages describe it, then shows what {r34}% back is worth in dollars.</p>
<p class="src">Sources: BTCC Academy, <a href="{C_REG_AC}" target="_blank" rel="noopener">How to Register an Account on BTCC</a> (last updated 10 Apr 2026), and BTCC Support, <a href="{C_REG_SC}" target="_blank" rel="noopener">How to Register a BTCC Account?</a> (updated 2 Jul 2025), read 7–8 Dec 2026. Button names can change after an update.</p>

<h2>Before you start</h2>
<ul>
  <li><b>Check that BTCC serves where you live.</b> The sign-up form asks for your country or region of residency, and exchanges set their own restricted regions. Read BTCC's terms first. {config['brand']} is not for residents of the Republic of Korea or the United States.</li>
  <li><b>Pick the email or phone number you will keep.</b> BTCC's support page says each email address or mobile number can register only one account, and a referral cannot be added to an account that already exists.</li>
  <li><b>Keep an ID document nearby.</b> Verification asks for a passport, national ID, driver's licence or residence permit, plus a face scan.</li>
</ul>

<h2>Step 1: create the account</h2>
<p>Open our <a href="{sign34}" target="_blank" rel="sponsored nofollow noopener">BTCC sign-up link</a> on the device you plan to use. The referral travels with the link.</p>
<ol class="gd-steps">
  <li><div><b>Click Register</b><p>On the website it is in the top-right corner. In the app, tap Login on the home page to reach the login and registration screen.</p></div></li>
  <li><div><b>Enter your email (or phone number) and a password</b><p>For a phone number, choose the right country code first. BTCC's guide only says to make the password secure, so use a long one you do not use anywhere else.</p></div></li>
  <li><div><b>Check the Referral Code box, then press Next</b><p>The form has a field labelled Referral Code. Make sure it is filled before you continue, then complete the CAPTCHA.</p></div></li>
  <li><div><b>Type the verification code</b><p>BTCC emails a four-digit code. If it does not arrive, check your spam folder and use the "Didn't receive the code?" option.</p></div></li>
  <li><div><b>Choose your country or region of residency</b><p>Pick where you actually live, press Next, and the account is open.</p></div></li>
</ol>
<p style="margin-top:20px">If the Referral Code box is empty when you reach it, stop there and message us on Telegram instead of finishing. Once the account exists, it cannot be put under a referral afterwards.</p>

<h3>Signing up with Google, Apple or Telegram</h3>
<p>BTCC also lets you register with a Google, Apple or Telegram account from the bottom of the sign-up page. Its help article, updated in August 2026, gives one warning that matters here: "If you have a referral code, make sure it is entered correctly before authorizing your third-party account." After you authorise, BTCC may ask you to confirm details, pass a security check or link an email or phone number. The same article adds that BTCC will never ask for your wallet's seed phrase or private key.</p>
<p class="src">Source: <a href="{C_REG_3P}" target="_blank" rel="noopener">How to Register or Login to BTCC With a Third-Party Account</a> (updated 18 Aug 2026), read 8 Dec 2026.</p>

<h2>Step 2: verify your identity</h2>
<p>BTCC's KYC article does not call verification mandatory; it says you are "strongly recommended" to complete it. In practice it is worth doing straight away, because the same page lists higher deposit and withdrawal limits and access to more campaigns as the benefits. Trading itself is not restricted by your verification level, according to that page.</p>
<p>In the app, tap the icon at the top left of the home screen, open <b>Account Settings</b>, then <b>Identity Verification</b>, and press <b>Start verification</b>. There are two parts: an identity document first, then a face check. The document must be valid and clearly readable, and your face has to match the photo on it. BTCC says the review usually takes "several seconds"; if it is still pending after five minutes, it points you to Live Chat. BTCC's registration guide refers to the two parts as Level 1 and Level 2, so you may see either wording.</p>
<p class="src">Source: <a href="{C_KYC}" target="_blank" rel="noopener">What Is KYC Verification and How Do I Complete It?</a>, read 8 Dec 2026.</p>

<h2>Step 3: lock the account down</h2>
<p>BTCC's security article recommends binding both a mobile number and an email address to the account and switching on Google Authentication. It also describes <b>withdrawal verification</b>, which asks for a code every time you withdraw. Turn all of these on before your first deposit; in the app they sit under the top-left icon, in <b>Security Settings</b>. When your authenticator app shows a backup key during setup, write it down offline. You will need it if you lose your phone.</p>
<p class="src">Source: <a href="{C_SEC}" target="_blank" rel="noopener">How to secure your BTCC account</a>, read 8 Dec 2026.</p>

<h2>Step 4: find your UID</h2>
<p>Your UID is the number that identifies your BTCC account. We could not find a BTCC help page that states where it is displayed, as of 8 December 2026, so we will not guess at a menu path. The place to start is the same top-left icon that leads to Account Settings, since that is where BTCC keeps your account details. If you cannot find it, send us a message and we will help.</p>
<p>A UID is safe to share with a rebate service: it identifies the account but cannot be used to log in or move funds. Your password, verification codes, authenticator backup key and API keys are different. Nobody at {config['brand']} will ask for them.</p>

<h2>Step 5: register the UID for the rebate</h2>
<p>Send "BTCC + your UID" to <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a> on Telegram. We check that the account sits under our referral and confirm within 24 hours. After that, {r34}% of the futures trading fees you pay on BTCC is paid back in USDT every Monday. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p>

<h2>What {r34}% back is worth</h2>
<p>A new BTCC account is on VIP 0, which costs {pct(C0_M)} maker and {pct(C0_T)} taker on USDT-margined perpetual futures, charged on the full position value at each fill. BTCC moves an account to VIP 1 ({pct(0.025)} maker, {pct(0.05)} taker) once its estimated total value reaches 200 USDT. Here is a {s34(pos34)} position opened and closed {n34} times in a month:</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Per month</th><th>VIP 0, market in and out</th><th>VIP 0, limit in, market out</th><th>VIP 1, market in and out</th></tr></thead>
  <tbody>
    <tr><td>Fee per round trip</td><td>{s34(rt34)}</td><td>{s34(mix34)}</td><td>{s34(rt34v1)}</td></tr>
    <tr><td>Fees paid to BTCC ({n34} round trips)</td><td>{s34(mo34)}</td><td>{s34(momix34)}</td><td>{s34(mo34v1)}</td></tr>
    <tr><td>{config['brand']} rebate ({r34}%)</td><td>+{s34(mo34 * r34 / 100)}</td><td>+{s34(momix34 * r34 / 100)}</td><td>+{s34(mo34v1 * r34 / 100)}</td></tr>
    <tr class="tot"><td>Net trading cost</td><td>{s34(mo34 * (1 - r34 / 100))}</td><td>{s34(momix34 * (1 - r34 / 100))}</td><td>{s34(mo34v1 * (1 - r34 / 100))}</td></tr>
  </tbody>
</table></div>
<p class="src">Rates from <a href="{C_FEE}" target="_blank" rel="noopener">BTCC's fee page</a>, checked 29 Nov 2026. Funding, slippage and promotions are not included. This is arithmetic on costs, not a forecast of anyone's results.</p>
<p>In rate terms, the rebate takes the VIP 0 taker fee you effectively pay from {pct(C0_T)} to <b>{pct(net(C0_T, r34))}</b>, and maker from {pct(C0_M)} to {pct(net(C0_M, r34))}. Our <a href="btcc-futures-fees.html">BTCC futures fees guide</a> goes through every VIP tier, and the <a href="lowest-futures-fees.html">lowest futures fees ranking</a> compares BTCC with five other exchanges after rebates. The <a href="../exchanges/btcc.html">BTCC rebate page</a> has the full terms.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money fast, up to your whole margin. A rebate lowers what you pay in fees; it does not make a losing strategy profitable, and it is not income. Use low leverage while you learn, and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">BTCC decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of anywhere the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from BTCC and passes part of it to you as the rebate.</p>
</div>
"""
    faqs34 = [
        ("Do I need a referral code to sign up on BTCC?",
         f"No, BTCC lets you register without one; its own guides say to enter a code only if you have one. A fee rebate, though, can only be attached while the account is being created. If you want {r34}% of your futures fees back through {config['brand']}, register through our link and check that the Referral Code box is filled before you press Next."),
        ("Is KYC required on BTCC?",
         "BTCC's KYC article says you are strongly recommended to complete identity verification, and lists higher deposit and withdrawal limits and access to more campaigns as the benefits. It uses an ID document (passport, national ID, driver's licence or residence permit) plus a face scan, and BTCC says the review usually takes seconds."),
        ("Can I add a referral to my existing BTCC account?",
         "No. A referral is fixed when an account is created, and BTCC allows one account per email address or mobile number. To get a rebate you would need a new account, opened through the referral link with an email or phone number not already registered."),
    ]
    out.append(dict(
        slug="btcc-sign-up",
        venue=xc,
        title=f"BTCC Sign Up 2026: Register, Verify and Get {r34}% of Your Fees Back | {config['brand']}",
        h1="Signing up on BTCC, <em>with the rebate attached from day one.</em>",
        crumb="BTCC sign-up guide",
        desc=(f"How to sign up on BTCC by email, phone, Google, Apple or Telegram, finish identity verification, secure the account "
              f"and claim {r34}% of your futures fees back each week. Steps from BTCC's own help pages."),
        lede=("Email or phone, a password, a four-digit code and your country: that is the whole form. Here is each step as BTCC describes it, "
              f"and the one box to check before you press Next if you want {r34}% of your fees back."),
        published="2026-12-08", modified="2026-12-08", checked="7–8 Dec 2026 (sign-up steps) · 29 Nov 2026 (fees)",
        keyword="btcc sign up",
        body=body34, faqs=faqs34, signup=sign34,
        side_big=pct(net(C0_T, r34)), side_label=f"BTCC VIP 0 taker you effectively pay after the {r34}% rebate (standard {pct(C0_T)})",
    ))

    # ---- BingX sign-up, KYC and UID (2026-12-08 PM, 서이오) ------------------------------------------------
    # Target query: "bingx sign up" / "how to register on bingx" (SERP 12/8: intercom.help referral-spam articles, coda.io
    # copies, sites.google pages, issuu, tradingfinder; no page that carries the reader on to UID + fee rebate).
    # Read 2026-12-08 on BingX's own support centre:
    #  X_REG ("BingX Tutorial | How to Download and Sign Up on BingX", articles/4571018132121, dated 2022-03-02):
    #    app = avatar icon top left -> "Sign Up" -> method, phone or email, password -> "Sign Up";
    #    web = bingx.com/register -> method, phone or email, password, tick "I have read and agree to the Customer Agreement
    #    and Privacy Policy" -> "Sign Up"; then the code sent to that email/phone. Password: "8-30 characters long and contain
    #    both number and letter". "If you're referred by our user, please get the referral code before signing up. Once signed
    #    up, the referral relationship will not be changed." Field position / optional-ness NOT stated -> not claimed.
    #  X_BEG ("Beginner's Guide: From Registration to Trading", articles/4413828224025, dated 2022-01-04): "Didn't receive an
    #    OTP?" link; Security Center -> Fund Password (6 digits, deposits/withdrawals/trades); Google Authenticator "Link".
    #  X_PHONE (articles/11257208461583, 2023-05-24): email sign-ups must link a phone number before P2P; changing/removing
    #    a phone needs two of phone/email/Google Authenticator; withdrawals blocked 24h after such a change.
    #  X_KYC (articles/11257111274383, 2022-03-02, table mentions 2024-06-13): Unverified = no deposit, trading or fiat,
    #    24h withdrawal max 20,000 USDT; Advanced = unlimited deposit, 24h withdrawal max 5,000,000 USDT, trading, fiat,
    #    Launchpad. Web: profile icon -> Identity Verification -> Individual Verification -> Verify Now (Advanced card).
    #    App: avatar -> Identity Verification -> Verify Now. Document + selfie ("a picture of yourself holding your document"
    #    on web). Photos bright and clear, all corners visible.
    #  X_KYCFAQ (articles/31029908285721, 2024-04-10): advanced verification "takes 2 to 10 minutes"; unlisted country =
    #    verification not supported there; KYC can fail if the document is used on another account.
    #  Third-party sign-up, anti-phishing code, one-account rule: not on these pages -> not claimed.
    #  UID: reuse B_UID (checked 2026-11-27). Fees: reuse B_FEE (0.02/0.05, checked 25 Nov, re-read 1 Dec 2026).
    XS = "https://bingx.com/en/support/articles/"
    X_REG, X_BEG, X_PHONE = XS + "4571018132121", XS + "4413828224025", XS + "11257208461583"
    X_KYC, X_KYCFAQ = XS + "11257111274383", XS + "31029908285721"
    xb35 = V["bingx"]
    assert (xb35["maker"], xb35["taker"]) == (B_MAKER, B_TAKER), "BingX fee in VENUES no longer matches the verified guide numbers"
    r35 = xb35["rebate"]
    sign35 = link(xb35, "guide-bingx-signup")
    def s35(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos35, n35 = 5000, 20
    habits35 = [("Market in, market out", B_TAKER * 2), ("Limit in, market out", B_MAKER + B_TAKER), ("Limit in, limit out", B_MAKER * 2)]
    rows35 = "".join(
        f"<tr><td>{h}</td><td>{s35(pos35 * rt / 100)}</td><td>{s35(pos35 * rt / 100 * n35)}</td>"
        f"<td>+{s35(pos35 * rt / 100 * n35 * r35 / 100)}</td><td>{s35(pos35 * rt / 100 * n35 * (1 - r35 / 100))}</td></tr>"
        for h, rt in habits35)
    mid35 = pos35 * (B_MAKER + B_TAKER) / 100 * n35
    body35 = f"""
<h2>The short version</h2>
<p>Opening a BingX account takes a phone number or an email address, a password and a one-time code. On the website you start at the sign-up page; in the app you tap the avatar icon in the top-left corner and then <b>Sign Up</b>. After that comes identity verification, which BingX says usually takes two to ten minutes, and without which a new account cannot deposit or trade.</p>
<p>The step that decides what you pay in fees for as long as you keep the account happens before any of that. BingX's own sign-up tutorial puts it plainly: get the referral code before signing up, because "once signed up, the referral relationship will not be changed." Register through a rebate link and {r35}% of the futures fees you pay on BingX comes back to you every week. Register without one and that account can never have it. Below is each step as BingX's help centre describes it, then what {r35}% back is worth in dollars.</p>
<p class="src">Sources: BingX Support, <a href="{X_REG}" target="_blank" rel="noopener">How to Download and Sign Up on BingX</a> and <a href="{X_BEG}" target="_blank" rel="noopener">Beginner's Guide: From Registration to Trading</a>, read 8 Dec 2026. Both tutorials were first published in 2022, so a button may have moved since; the order of the steps is what matters.</p>

<h2>Before you start</h2>
<ul>
  <li><b>Check that BingX serves where you live.</b> Its KYC FAQ says that if your country or region is not in the verification list, BingX does not currently support identity verification there, and an unverified account cannot deposit or trade. Read BingX's terms first. {config['brand']} is not for residents of the Republic of Korea or the United States.</li>
  <li><b>Decide on email or phone.</b> Both work. If you register with an email, BingX asks you to link a phone number before you can use P2P trading, so you may want both on the account anyway.</li>
  <li><b>Have an ID document ready.</b> Verification asks for an ID card, passport or similar document and a selfie, and the same document cannot be used to verify another account.</li>
</ul>

<h2>Step 1: create the account</h2>
<p>Open our <a href="{sign35}" target="_blank" rel="sponsored nofollow noopener">BingX sign-up link</a> on the device you will trade on. The referral travels with the link, so there is nothing to copy or type.</p>
<ol class="gd-steps">
  <li><div><b>Open the sign-up screen</b><p>On the website the link takes you to the registration page. In the app, tap the avatar icon in the top-left corner, then Sign Up.</p></div></li>
  <li><div><b>Choose phone or email and enter it</b><p>For a phone number, pick the right country code first. The code in the next step goes to whatever you enter here.</p></div></li>
  <li><div><b>Set a password</b><p>BingX requires 8 to 30 characters with both a number and a letter. Treat that as the minimum; a long password you use nowhere else is better.</p></div></li>
  <li><div><b>Accept the terms and press Sign Up</b><p>On the website, tick the box confirming you have read the Customer Agreement and Privacy Policy before pressing Sign Up.</p></div></li>
  <li><div><b>Enter the verification code</b><p>BingX sends a code to the email or phone you used. If it does not arrive, check your spam folder and use the "Didn't receive an OTP?" link.</p></div></li>
</ol>
<p style="margin-top:20px">If the sign-up form you reach shows an empty referral or invitation field, stop before you finish and message us on Telegram. BingX's own wording is that the referral relationship will not change after sign-up, so there is no fixing it later.</p>

<h2>Step 2: verify your identity</h2>
<p>On BingX this is not optional for a futures trader. The verification table in BingX's KYC tutorial lists an unverified account as unable to deposit, trade or use fiat services, with a 24-hour withdrawal limit of 20,000 USDT. Advanced verification removes the deposit limit, raises the 24-hour withdrawal limit to 5,000,000 USDT and opens trading, fiat and Launchpad.</p>
<ol class="gd-steps">
  <li><div><b>Find Identity Verification</b><p>Website: click the profile icon, then Identity Verification, then Individual Verification, and press Verify Now on the Advanced Verification card. App: tap your avatar, then Identity Verification, then Verify Now.</p></div></li>
  <li><div><b>Choose the issuing country and document type</b><p>Then photograph the document. BingX asks for bright, clear photos with all four corners of the document visible.</p></div></li>
  <li><div><b>Take the selfie</b><p>In the app this is a selfie; on the website BingX asks for a picture of you holding the document. The details must match the document you uploaded.</p></div></li>
</ol>
<p style="margin-top:20px">BingX's FAQ says advanced verification takes 2 to 10 minutes; if it is still pending after that, contact BingX's online support. Your verified details cannot be edited afterwards unless legal information such as your name or nationality changes.</p>
<p class="src">Sources: <a href="{X_KYC}" target="_blank" rel="noopener">How to Complete KYC or Identity Verification</a> and <a href="{X_KYCFAQ}" target="_blank" rel="noopener">FAQs on Individual Identity Verification (KYC)</a>, read 8 Dec 2026.</p>

<h2>Step 3: lock the account down</h2>
<p>BingX's beginner guide points to two settings in the <b>Security Center</b>. The first is the <b>fund password</b>, a separate six-digit password used for deposits, withdrawals and trades. The second is <b>Google Authenticator</b>: press Link next to it and follow the prompts. When the authenticator shows a backup key during setup, write it down offline, because you will need it if you lose your phone.</p>
<p>Do this before your first deposit rather than after. BingX's phone-number article also explains that changing or removing a phone number needs at least two of your phone, email and authenticator, and that withdrawals are paused for 24 hours after such a change. Setting everything up once, early, avoids that wait later.</p>
<p class="src">Sources: <a href="{X_BEG}" target="_blank" rel="noopener">Beginner's Guide: From Registration to Trading</a> and <a href="{X_PHONE}" target="_blank" rel="noopener">How to Link/Update/Remove Your Phone Number</a>, read 8 Dec 2026.</p>

<h2>Step 4: copy your UID</h2>
<p>Your UID is the number that identifies the account. On the website, hover over the <b>profile icon in the top-right corner</b>; the UID is in the dropdown with a copy icon beside it. In the app, tap the <b>Profile icon in the upper-left corner</b>; the UID is next to your avatar. Our <a href="bingx-uid.html">BingX UID guide</a> goes through both routes step by step and covers what is safe to share.</p>
<p>A UID cannot be used to log in, trade or withdraw. Your password, fund password, verification codes, authenticator backup key and API keys are a different matter: nobody at {config['brand']} will ever ask for them.</p>
<p class="src">Source: <a href="{B_UID}" target="_blank" rel="noopener">BingX Tutorial: How to Find My UID?</a>, checked 27 Nov 2026.</p>

<h2>Step 5: register the UID for the rebate</h2>
<p>Send "BingX + your UID" to <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a> on Telegram. We check that the account sits under our referral and confirm within 24 hours. From then on, {r35}% of the futures trading fees you pay on BingX is paid back in USDT every Monday. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p>

<h2>What {r35}% back is worth</h2>
<p>BingX's fee schedule lists {pct(B_MAKER)} for maker orders and {pct(B_TAKER)} for taker orders on perpetual futures for standard accounts. The fee is charged on the full position value each time an order fills, so once to open and once to close. Here is a {s35(pos35)} position opened and closed {n35} times in a month, under three order habits:</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Per round trip</th><th>Fees for {n35}</th><th>Rebate {r35}%</th><th>Net cost</th></tr></thead>
  <tbody>{rows35}</tbody>
</table></div>
<p class="src">Rates from <a href="{B_FEE}" target="_blank" rel="noopener">BingX: Perpetual Futures | Fee Schedule</a>, checked 25 Nov and re-read 1 Dec 2026. Funding, slippage and VIP discounts are not included. This is arithmetic on costs, not a forecast of anyone's results.</p>
<p>Most traders sit in the middle row: a limit order to get in, a market order or a triggered stop to get out. On that habit, {s35(mid35)} of monthly fees returns {s35(mid35 * r35 / 100)}. In rate terms, the rebate takes the taker fee you effectively pay from {pct(B_TAKER)} to <b>{pct(net(B_TAKER, r35))}</b>, and maker from {pct(B_MAKER)} to {pct(net(B_MAKER, r35))}. Our <a href="bingx-futures-fees.html">BingX futures fees guide</a> covers funding and liquidation costs, and the <a href="lowest-futures-fees.html">lowest futures fees ranking</a> sets BingX against five other exchanges after rebates. The <a href="../exchanges/bingx.html">BingX rebate page</a> has the full terms.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money fast, up to your whole margin. A rebate lowers what you pay in fees; it does not make a losing strategy profitable, and it is not income. Use low leverage while you learn, and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">BingX decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of anywhere the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from BingX and passes part of it to you as the rebate.</p>
</div>
"""
    faqs35 = [
        ("Do I need a referral code to sign up on BingX?",
         f"You can register without one, but BingX's sign-up tutorial says to get the referral code before signing up because the referral relationship will not change afterwards. If you want {r35}% of your futures fees back through {config['brand']}, register through our link, which carries the referral for you."),
        ("Do I have to complete KYC on BingX?",
         "In practice, yes, if you want to trade. BingX's KYC tutorial lists unverified accounts as unable to deposit, trade or use fiat services. Advanced verification uses an ID document plus a selfie, and BingX's FAQ says it usually takes 2 to 10 minutes."),
        ("Can I add a referral to a BingX account I already have?",
         f"No. BingX says the referral relationship will not be changed once you have signed up, so an existing account cannot be moved under {config['brand']}'s referral. The rebate works only on a new account opened through our link."),
    ]
    out.append(dict(
        slug="bingx-sign-up",
        venue=xb35,
        title=f"BingX Sign Up 2026: Register, Pass KYC and Get {r35}% of Your Fees Back | {config['brand']}",
        h1="Signing up on BingX, <em>before the referral locks.</em>",
        crumb="BingX sign-up guide",
        desc=(f"How to sign up on BingX by email or phone, pass identity verification, set up a fund password and 2FA, find your UID "
              f"and claim {r35}% of your futures fees back each week. Steps from BingX's own help centre."),
        lede=("A phone number or email, a password and a one-time code open the account; an ID and a selfie let it trade. "
              f"Here is each step as BingX describes it, and why the referral has to be right before you press Sign Up."),
        published="2026-12-08", modified="2026-12-08", checked="8 Dec 2026 (sign-up steps) · 1 Dec 2026 (fees)",
        keyword="bingx sign up",
        body=body35, faqs=faqs35, signup=sign35,
        side_big=pct(net(B_TAKER, r35)), side_label=f"BingX taker you effectively pay after the {r35}% rebate (standard {pct(B_TAKER)})",
    ))


    # ---- Bitget sign-up, KYC and UID (2026-12-09, 서이오) ----------------------------------------------------
    # Target query: "bitget sign up" / "how to register on bitget" (SERP 12/9: intercom.help referral-spam articles,
    # blog.udn referral posts, kimi/together.ai share pages, issuu, coinbureau/coinotag; none carries the reader on to UID + rebate).
    # Read 2026-12-09 on Bitget's own pages:
    #  BG_REGW (Support "How to Register a Bitget Account? - Website Guide", articles/12560603808241, dated 2024-04-16):
    #    Sign Up top right -> Email or Mobile -> "Enter a referral code (optional)" -> tick User Agreement + Privacy Policy -> Next;
    #    or Google, Telegram or Wallet. Password 8-32 chars, >=1 number, >=1 uppercase, >=1 special char -> Next -> captcha
    #    puzzle -> 6-digit code by email/phone -> Sign Up. Then Security -> enable 2FA (recommended).
    #    FAQ: choose email or phone at registration, link both later; registration free; "No documents are needed to register."
    #  BG_REGA (Support "... - Mobile App Guide", articles/12560603808267, dated 2024-04-16): Get Started -> Sign Up -> Email/Mobile,
    #    password (same rules), referral code (optional), agree -> Create account -> 6-digit code by email/SMS -> Submit.
    #  BG_ACAD (Academy "Bitget New User Registration Guide (2025)", dated 2025-01-10): options email, phone, Google, Apple,
    #    Telegram, Web3 wallet; code valid 10 minutes; "all users are required to complete the KYC process"; account created
    #    from the moment the code is entered. Welcome-pack banner amounts NOT used (no terms on the page).
    #  BG_KYCW (Support KYC website guide, articles/12560603808921, dated 2024-04-29): profile icon top right -> Identity
    #    Verification -> Verify under Individual Verification; residence + issuing country, ID type ("Accepted ID types may vary
    #    based on your country"), full name, photos via phone QR, facial verification (plain white background, no hats/glasses);
    #    "processing typically taking 1 business day", status "Under Review", email result.
    #  BG_KYCA (Support KYC app guide, articles/12560603809092, dated 2024-04-30): Verify on homepage or account centre ->
    #    [Unverified] -> Verify under Individual Verification; same steps; 1 business day.
    #  Not stated on these pages -> not claimed: changing a referral after sign-up, unverified-account limits, restricted
    #  countries, one-account rule. UID: UID_URL (dated 30 Jan 2026, checked 19/23 Nov). Fees: MAKER/TAKER 0.02/0.06 (FAQ_URL,
    #  checked 3 Nov and 23 Nov 2026; FAQ fetch failed 12/9 -> not re-read, stated in text).
    BGS = "https://www.bitget.com/support/articles/"
    BG_REGW, BG_REGA = BGS + "12560603808241", BGS + "12560603808267"
    BG_KYCW, BG_KYCA = BGS + "12560603808921", BGS + "12560603809092"
    BG_ACAD = "https://www.bitget.com/academy/bitget-registration-guide"
    gb36 = V["bitget"]
    assert (gb36["maker"], gb36["taker"]) == (MAKER, TAKER), "Bitget fee in VENUES no longer matches the verified guide numbers"
    r36 = gb36["rebate"]
    sign36 = link(gb36, "guide-bitget-signup")
    def s36(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos36, n36 = 5000, 20
    habits36 = [("Market in, market out", TAKER * 2), ("Limit in, market out", MAKER + TAKER), ("Limit in, limit out", MAKER * 2)]
    rows36 = "".join(
        f"<tr><td>{h}</td><td>{s36(pos36 * rt / 100)}</td><td>{s36(pos36 * rt / 100 * n36)}</td>"
        f"<td>+{s36(pos36 * rt / 100 * n36 * r36 / 100)}</td><td>{s36(pos36 * rt / 100 * n36 * (1 - r36 / 100))}</td></tr>"
        for h, rt in habits36)
    mid36 = pos36 * (MAKER + TAKER) / 100 * n36
    body36 = f"""
<h2>The short version</h2>
<p>A Bitget account needs an email address or a phone number, a password and a six-digit code. On the website you click <b>Sign Up</b> in the top-right corner; in the app you tap <b>Get Started</b>, then <b>Sign Up</b>. Bitget's own FAQ says registration is free and that no documents are needed to register. Documents come next: Bitget's registration guide says all users are required to complete identity verification, and its support pages put the usual review time at about one business day.</p>
<p>The one field that changes what you pay afterwards is easy to skip. Bitget's sign-up form has a referral code box marked optional, sitting just above the terms checkbox. Open the form through a rebate link and {r36}% of the futures fees you pay on Bitget comes back to you every week. Bitget's help pages describe that box only on the sign-up form, and none of them shows a way to add a referral to an account afterwards, so it is worth getting right the first time. Below is each step as Bitget's help centre describes it, then what {r36}% back is worth in dollars.</p>
<p class="src">Sources: Bitget Support, <a href="{BG_REGW}" target="_blank" rel="noopener">How to Register a Bitget Account? (Website Guide)</a> and <a href="{BG_REGA}" target="_blank" rel="noopener">(Mobile App Guide)</a>, both dated 16 Apr 2024, and Bitget Academy, <a href="{BG_ACAD}" target="_blank" rel="noopener">New User Registration Guide</a>, dated 10 Jan 2025. All read 9 Dec 2026. Bitget moves buttons from time to time; the order of the steps is what matters.</p>

<h2>Before you start</h2>
<ul>
  <li><b>Check that Bitget serves where you live.</b> Verification starts by asking for your country or region of residence, and the ID types on offer depend on it. Bitget decides which countries it serves, so read its terms first. {config['brand']} is not for residents of the Republic of Korea or the United States.</li>
  <li><b>Pick email or phone.</b> Bitget's FAQ says you choose one of the two when you register and can link the other later for security. Phone sign-ups pick the country code from a drop-down first.</li>
  <li><b>Have an ID and a phone camera ready.</b> Verification needs clear, uncropped photos of your document and a face scan. On the website Bitget hands this part to your phone with a QR code.</li>
</ul>

<h2>Step 1: create the account</h2>
<p>Open our <a href="{sign36}" target="_blank" rel="sponsored nofollow noopener">Bitget sign-up link</a> on the device you plan to trade on. The referral travels with the link.</p>
<ol class="gd-steps">
  <li><div><b>Open the sign-up form</b><p>Website: the Sign Up button sits in the top-right corner. App: tap Get Started on the welcome screen, then Sign Up. Bitget's guide asks you to check the address bar first, because phishing copies of exchange sites are common.</p></div></li>
  <li><div><b>Choose Email or Mobile</b><p>Enter the address or number. On the website, the mobile field takes the number without the country code.</p></div></li>
  <li><div><b>Check the referral code box</b><p>Bitget labels it "Enter a referral code (optional)". If you came through our link it should already be filled. If it is empty, stop and message us on Telegram before you go on.</p></div></li>
  <li><div><b>Set a password and accept the terms</b><p>Bitget requires 8 to 32 characters with at least one number, one uppercase letter and one special character. Tick the User Agreement and Privacy Policy box, then press Next (Create account in the app).</p></div></li>
  <li><div><b>Pass the puzzle and enter the code</b><p>On the website a captcha puzzle comes first. Bitget then sends a six-digit code to your email or phone; its academy guide says the code is valid for ten minutes. Enter it and press Sign Up (Submit in the app). The account exists from that moment.</p></div></li>
</ol>
<p style="margin-top:20px">You can also register with a Google or Telegram account or a crypto wallet, and the academy guide adds Apple. Whichever you use, look for the referral code field before you finish.</p>

<h2>Step 2: verify your identity</h2>
<p>Bitget's registration guide says all users are required to complete the KYC process, and its verification guide describes verification as what enables deposits, withdrawals and trading. Bitget's pages do not spell out what an unverified account is still allowed to do, so plan on verifying before your first deposit.</p>
<ol class="gd-steps">
  <li><div><b>Find Identity Verification</b><p>Website: click the profile icon in the top-right corner, choose Identity Verification, then Verify under Individual Verification. App: tap Verify on the home screen, or open the account centre and tap Unverified.</p></div></li>
  <li><div><b>Choose your countries and ID type</b><p>Pick your country or region of residence and the country that issued your document, then the ID type. Bitget notes that accepted ID types vary by country. Enter your full name exactly as it appears on the document.</p></div></li>
  <li><div><b>Upload the document</b><p>Bitget asks for clear photos that are not cropped. On the website you scan a QR code and take them with your phone.</p></div></li>
  <li><div><b>Do the face check</b><p>Bitget's tips: a plain white background, and no hats, glasses or other accessories.</p></div></li>
</ol>
<p style="margin-top:20px">The status then shows Under Review. Bitget's support pages say processing typically takes one business day, with the result sent by email; if it takes longer, contact Bitget support.</p>
<p class="src">Sources: <a href="{BG_KYCW}" target="_blank" rel="noopener">How to Complete KYC for My Bitget Account? (Website Guide)</a>, dated 29 Apr 2024, and <a href="{BG_KYCA}" target="_blank" rel="noopener">(Mobile App Guide)</a>, dated 30 Apr 2024, read 9 Dec 2026.</p>

<h2>Step 3: turn on two-factor authentication</h2>
<p>Both of Bitget's registration guides end the same way: log in, open the <b>Security</b> tab in your profile settings and enable two-factor authentication. Do it before you deposit. If your authenticator app shows a backup key during setup, write it down somewhere offline, because you will need it if you lose your phone.</p>

<h2>Step 4: copy your UID</h2>
<p>Your UID is the number Bitget assigns to the account at sign-up. On the website, hover over the <b>profile icon in the top-right corner</b>. In the app, tap the <b>profile icon at the top left</b> of the Home page, then <b>Profile</b>. Tap or click the number to copy it. Our <a href="bitget-uid.html">Bitget UID guide</a> covers both routes and what is safe to share.</p>
<p>A UID cannot be used to log in, trade or withdraw. Your password, verification codes, 2FA backup key and API keys are another matter: nobody at {config['brand']} will ever ask for them.</p>
<p class="src">Source: <a href="{UID_URL}" target="_blank" rel="noopener">How to Check Your Bitget Account UID</a> (Bitget Support Center, dated 30 Jan 2026), checked 23 Nov 2026.</p>

<h2>Step 5: register the UID for the rebate</h2>
<p>Send "Bitget + your UID" to <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a> on Telegram. We check that the account sits under our referral and confirm within 24 hours. From then on, {r36}% of the futures trading fees you pay on Bitget is paid back in USDT every Monday. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p>

<h2>What {r36}% back is worth</h2>
<p>Bitget's trading fees FAQ lists {pct(MAKER)} for maker orders and {pct(TAKER)} for taker orders on futures for standard accounts. The fee is charged on the full position value each time an order fills, once to open and once to close. Here is a {s36(pos36)} position opened and closed {n36} times in a month, under three order habits:</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Per round trip</th><th>Fees for {n36}</th><th>Rebate {r36}%</th><th>Net cost</th></tr></thead>
  <tbody>{rows36}</tbody>
</table></div>
<p class="src">Rates from the <a href="{FAQ_URL}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a>, checked 3 Nov and 23 Nov 2026. Funding, slippage, VIP tiers and any BGB discount are not included. This is arithmetic on costs, not a forecast of anyone's results. The rate in your own account always applies.</p>
<p>Most traders sit in the middle row: a limit order to get in, a market order or a triggered stop to get out. On that habit, {s36(mid36)} of monthly fees returns {s36(mid36 * r36 / 100)}. In rate terms, the rebate takes the taker fee you effectively pay from {pct(TAKER)} to <b>{pct(net(TAKER, r36))}</b>, and maker from {pct(MAKER)} to {pct(net(MAKER, r36))}. Our <a href="bitget-futures-fees.html">Bitget futures fees guide</a> covers funding and VIP levels, and the <a href="lowest-futures-fees.html">lowest futures fees ranking</a> sets Bitget against five other exchanges after rebates. The <a href="../exchanges/bitget.html">Bitget rebate page</a> has the full terms.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money fast, up to your whole margin. A rebate lowers what you pay in fees; it does not make a losing strategy profitable, and it is not income. Use low leverage while you learn, and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Bitget decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of anywhere the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from Bitget and passes part of it to you as the rebate.</p>
</div>
"""
    faqs36 = [
        ("Is the referral code required to sign up on Bitget?",
         f"No. Bitget's sign-up form labels the referral code field as optional. But it only appears on the sign-up form, so if you want {r36}% of your futures fees back through {config['brand']}, register through our link, which fills it in for you."),
        ("Do I need to verify my identity on Bitget?",
         "Registering needs no documents, according to Bitget's FAQ. Its registration guide then says all users are required to complete KYC, which uses an ID document and a face check. Bitget's support pages say the review typically takes one business day."),
        ("Can I add a referral to a Bitget account I already have?",
         f"Bitget's help pages only show the referral code field on the sign-up form and describe no way to add one later. The {config['brand']} rebate therefore works on a new account opened through our link."),
    ]
    out.append(dict(
        slug="bitget-sign-up",
        venue=gb36,
        title=f"Bitget Sign Up 2026: Register, Verify and Get {r36}% of Your Fees Back | {config['brand']}",
        h1="Signing up on Bitget, <em>with the referral box filled in.</em>",
        crumb="Bitget sign-up guide",
        desc=(f"How to sign up on Bitget by email, phone, Google or Telegram, pass identity verification, turn on 2FA, find your UID "
              f"and claim {r36}% of your futures fees back each week. Steps from Bitget's own help centre."),
        lede=("Email or phone, a password and a six-digit code open the account; an ID and a face check let it trade. "
              "Here is each step as Bitget describes it, and the optional box worth checking before you press Next."),
        published="2026-12-09", modified="2026-12-09", checked="9 Dec 2026 (sign-up steps) · 23 Nov 2026 (fees)",
        keyword="bitget sign up",
        body=body36, faqs=faqs36, signup=sign36,
        side_big=pct(net(TAKER, r36)), side_label=f"Bitget taker you effectively pay after the {r36}% rebate (standard {pct(TAKER)})",
    ))

    # ---- OKX sign-up, verification and UID (2026-12-09, 서이오) ----------------------------------------------------
    # Target query: "okx sign up" / "how to register on okx" (SERP 12/9: OKX's own help pages, coinbureau, tradingfinder,
    # intercom.help referral-spam article, sites.google/hashnode/kimi/udn copies; none carries the reader on to UID + rebate).
    # Read 2026-12-09 on OKX's own help centre (served as stored copies):
    #  OK_REG (en-ar "How do I sign up for an OKX account?", published 8 Nov 2024, updated 11 Aug 2026): need a personal mobile
    #    number AND an email, both bound; at least 18; ID verification required after registration. App: Sign up -> Country/region
    #    + tick Terms of Service, Risk and Compliance Disclosure, Privacy Notice -> Create account -> Email + "Referral code
    #    (optional)" -> Sign up -> email code -> phone with country code -> Next (web: Verify now) -> phone code.
    #    "A referral code is optional during sign-up." Referral relationships "confirmed only through referral codes".
    #    "Each phone number and email address can be used to register only one OKX account."; one ID document -> one account.
    #    If a referral link fails: sign up in the app and enter the code manually.
    #  OK_REG2 (en-gb "How do I register an account on OKX?", published 23 May 2024, updated 12 Oct 2026): Sign up -> Country/region
    #    where you "currently and ordinarily reside" (not nationality) -> Next -> email + referral code (if any) -> six-digit email
    #    code, 10 minutes -> phone -> Verify now -> six-digit SMS code, 10 minutes -> password (numbers, letters, symbols, lower and
    #    upper case; no length stated) -> verification. Country missing from list = not supported, do not pick another country.
    #  OK_REF (Referral Program FAQ, published 9 Sep 2026, updated 17 Sep 2026): expand "Referral code (optional)"; "the referral
    #    code must be applied before sign-up is completed; it can't be added afterwards"; relationship usually can't be added or
    #    changed after registration; don't create a new account; multiple accounts violate programme rules.
    #  OK_KYC (Beginner's guide to identity verification, published 25 Sep 2023, updated 25 Aug 2026): app User center > Profile >
    #    Identity Verification; web Profile > Verification; government-issued ID, selfie compared with ID, address proof from last
    #    3 months where asked; one ID per account; name/ID changes only via support; 24h withdrawal limit tied to fee tier.
    #    Review time only on the EU page (24h) -> not used (different entity). SSN (EU page) not used. Unverified-account limits
    #    differ between pages -> only "verify before you deposit" is said.
    #  2FA set-up steps not on these pages -> only general advice. UID: OKX_UID (updated 25 Aug 2026, checked 20 Nov 2026).
    #  Fees: O_MAKER/O_TAKER 0.02/0.05 Lv1 (OKX_CALC, checked 20 Nov, re-read 1 Dec 2026).
    OKH = "https://www.okx.com/"
    OK_REG = OKH + "en-ar/help/okx-account-registration-guide"
    OK_REG2 = OKH + "en-gb/help/how-to-register-an-account-on-okx"
    OK_REF = OKH + "en-us/help/okx-referral-program-faq"
    OK_KYC = OKH + "en-us/help/a-beginner-guide-to-identity-verification"
    ok37 = V["okx"]
    assert (ok37["maker"], ok37["taker"]) == (O_MAKER, O_TAKER), "OKX fee in VENUES no longer matches the verified guide numbers"
    r37 = ok37["rebate"]
    sign37 = link(ok37, "guide-okx-signup")
    def s37(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos37, n37 = 5000, 20
    habits37 = [("Market in, market out", O_TAKER * 2), ("Limit in, market out", O_MAKER + O_TAKER), ("Limit in, limit out", O_MAKER * 2)]
    rows37 = "".join(
        f"<tr><td>{h}</td><td>{s37(pos37 * rt / 100)}</td><td>{s37(pos37 * rt / 100 * n37)}</td>"
        f"<td>+{s37(pos37 * rt / 100 * n37 * r37 / 100)}</td><td>{s37(pos37 * rt / 100 * n37 * (1 - r37 / 100))}</td></tr>"
        for h, rt in habits37)
    mid37 = pos37 * (O_MAKER + O_TAKER) / 100 * n37
    body37 = f"""
<h2>The short version</h2>
<p>OKX asks for more at the door than most exchanges. You pick the country you live in, then give an email address <i>and</i> a mobile number, confirm a six-digit code for each, and set a password. OKX's help centre says both contact details must be bound during registration, that you must be at least 18, and that identity verification follows once the account exists.</p>
<p>The step that decides what you pay later sits in the middle and is easy to scroll past: a collapsed field called <b>Referral code (optional)</b> under the email box. OKX's referral FAQ is blunt about timing. The code "must be applied before sign-up is completed; it can't be added afterwards." Open the form through a rebate link and {r37}% of the futures fees you pay on OKX comes back to you every week. Below is each step as OKX's help centre describes it, then what {r37}% back is worth in dollars.</p>
<p class="src">Sources: OKX help centre, <a href="{OK_REG}" target="_blank" rel="noopener">How do I sign up for an OKX account?</a> (updated 11 Aug 2026) and <a href="{OK_REG2}" target="_blank" rel="noopener">How do I register an account on OKX?</a> (updated 12 Oct 2026), read 9 Dec 2026. OKX runs regional entities and moves buttons from time to time; the order of the steps is what matters.</p>

<h2>Before you start</h2>
<ul>
  <li><b>Check that OKX serves where you live.</b> OKX asks for the country where you "currently and ordinarily reside", not your nationality. Its help page says that if your country is missing from the list, sign-up is not supported there, and you must not pick another country to get around it. {config['brand']} is not for residents of the Republic of Korea or the United States.</li>
  <li><b>Have both an email and a phone ready.</b> Each must be able to receive codes. OKX says each email address and each phone number can register only one OKX account.</li>
  <li><b>Keep an ID nearby.</b> Verification comes straight after sign-up and needs a government-issued ID and a selfie. OKX also notes that one ID document can be linked to only one OKX account.</li>
</ul>

<h2>Step 1: create the account</h2>
<p>Open our <a href="{sign37}" target="_blank" rel="sponsored nofollow noopener">OKX sign-up link</a> on the device you plan to trade on. The referral travels with the link.</p>
<ol class="gd-steps">
  <li><div><b>Press Sign up and choose your country</b><p>Pick your country or region of residence, tick the box accepting OKX's Terms of Service, Risk and Compliance Disclosure and Privacy Notice, then continue (Create account in the app, Next on the website).</p></div></li>
  <li><div><b>Enter your email and open the referral field</b><p>Type your email address. Below it, expand <b>Referral code (optional)</b>. If you came through our link it should already hold our code. If it is empty, stop and message us on Telegram before you press Sign up.</p></div></li>
  <li><div><b>Confirm the email code</b><p>OKX sends a six-digit code to your inbox. Its guide gives you ten minutes to enter it.</p></div></li>
  <li><div><b>Add your phone number</b><p>Choose the country code, enter the number and press Verify now (Next in the app). Another six-digit code arrives by text, again valid for ten minutes.</p></div></li>
  <li><div><b>Set a password</b><p>OKX asks for a mix of numbers, letters, symbols, and upper and lower case. Use one you do not use anywhere else.</p></div></li>
</ol>
<p style="margin-top:20px">OKX's own troubleshooting tip is worth knowing: if a referral link does not carry the code through, sign up in the OKX app and type the code into the referral field by hand. Ask us on Telegram for the code if you need it.</p>

<h2>Step 2: verify your identity</h2>
<p>OKX's registration guide says ID verification is required after registration. You reach it from <b>Profile &gt; Verification</b> on the website, or <b>User center &gt; Profile &gt; Identity Verification</b> in the app.</p>
<ol class="gd-steps">
  <li><div><b>Enter your details</b><p>Country of residence, full name and the other fields the form shows for your region. Enter your name exactly as it appears on the document; OKX says name and ID changes later have to go through customer support.</p></div></li>
  <li><div><b>Upload a government-issued ID</b><p>OKX's beginner guide notes that some document types, such as a voter's card, may not be accepted depending on the country.</p></div></li>
  <li><div><b>Take the selfie</b><p>OKX compares it with your ID photo.</p></div></li>
  <li><div><b>Prove your address if asked</b><p>Where OKX requires it, the document must be recent: a utility bill, bank statement or similar from the last three months, or an ID that shows your current address.</p></div></li>
</ol>
<p style="margin-top:20px">OKX's pages describe what unverified accounts can do differently depending on the region, so the safe plan is simple: finish verification before your first deposit.</p>
<p class="src">Source: <a href="{OK_KYC}" target="_blank" rel="noopener">A beginner's guide to identity verification</a> (OKX help centre, updated 25 Aug 2026), read 9 Dec 2026.</p>

<h2>Step 3: secure the account</h2>
<p>Before any money goes in, turn on two-factor authentication in your security settings and store any backup key offline. Exchange phishing sites copy sign-up pages closely, so bookmark the real OKX address instead of following links in messages or ads.</p>

<h2>Step 4: copy your UID</h2>
<p>Your UID is the user ID number OKX attaches to the account. On the website, hover over the profile option at the top of the page, or open <b>Profile &gt; Personal info</b> and use the copy button. In the app, open the menu, go to <b>User Center</b> and copy the UID from the Profile section. Our <a href="okx-uid.html">OKX UID guide</a> walks through both routes and what is safe to share.</p>
<p>A UID cannot be used to log in, trade or withdraw. Your password, verification codes, 2FA backup key and API keys are another matter: nobody at {config['brand']} will ever ask for them.</p>
<p class="src">Source: <a href="{OKX_UID}" target="_blank" rel="noopener">How do I find my user ID (UID)?</a> (OKX help centre, updated 25 Aug 2026), checked 20 Nov 2026.</p>

<h2>Step 5: register the UID for the rebate</h2>
<p>Send "OKX + your UID" to <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a> on Telegram. We check that the account sits under our referral and confirm within 24 hours. From then on, {r37}% of the futures trading fees you pay on OKX is paid back in USDT every Monday. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p>
<p>One thing we cannot fix: OKX's referral FAQ says a referral relationship usually can't be added or changed once registration is complete, and that registering multiple accounts breaks its programme rules. If you already have an OKX account without our code, do not open a second one to get the rebate; look at one of the <a href="lowest-futures-fees.html">other exchanges we cover</a> instead.</p>
<p class="src">Source: <a href="{OK_REF}" target="_blank" rel="noopener">OKX Referral Program FAQ</a> (updated 17 Sep 2026), read 9 Dec 2026.</p>

<h2>What {r37}% back is worth</h2>
<p>At OKX's entry fee level (Lv1), perpetual and expiry futures cost {pct(O_MAKER)} for maker orders and {pct(O_TAKER)} for taker orders. The fee is charged on the full position value each time an order fills, once to open and once to close. Here is a {s37(pos37)} position opened and closed {n37} times in a month, under three order habits:</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Per round trip</th><th>Fees for {n37}</th><th>Rebate {r37}%</th><th>Net cost</th></tr></thead>
  <tbody>{rows37}</tbody>
</table></div>
<p class="src">Rates from <a href="{OKX_CALC}" target="_blank" rel="noopener">How are futures trading fees calculated on OKX?</a> (updated 26 Aug 2026), checked 20 Nov and 1 Dec 2026. Funding, slippage and VIP tiers are not included. This is arithmetic on costs, not a forecast of anyone's results. The rate on your own logged-in fee page always applies.</p>
<p>Most traders sit in the middle row: a limit order to get in, a market order or a triggered stop to get out. On that habit, {s37(mid37)} of monthly fees returns {s37(mid37 * r37 / 100)}. In rate terms, the rebate takes the taker fee you effectively pay from {pct(O_TAKER)} to <b>{pct(net(O_TAKER, r37))}</b>, and maker from {pct(O_MAKER)} to {pct(net(O_MAKER, r37))}. Our <a href="okx-futures-fees.html">OKX futures fees guide</a> covers funding and VIP levels, the <a href="lowest-futures-fees.html">lowest futures fees ranking</a> sets OKX against five other exchanges after rebates, and the <a href="../exchanges/okx.html">OKX rebate page</a> has the full terms.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money fast, up to your whole margin. A rebate lowers what you pay in fees; it does not make a losing strategy profitable, and it is not income. Use low leverage while you learn, and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">OKX decides which countries it serves and runs separate regional entities, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of anywhere the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from OKX and passes part of it to you as the rebate.</p>
</div>
"""
    faqs37 = [
        ("Is a referral code required to sign up on OKX?",
         f"No. OKX labels the field 'Referral code (optional)' and says leaving it blank does not affect registration. But its referral FAQ says the code must be applied before sign-up is completed, so if you want {r37}% of your futures fees back through {config['brand']}, register through our link, which fills it in for you."),
        ("Do I need both an email and a phone number for OKX?",
         "Yes. OKX's registration guides say both a phone number and an email address must be bound during registration, and each can be used for only one OKX account. You confirm each with a six-digit code, which OKX says is valid for ten minutes."),
        ("Can I add a referral code to my existing OKX account?",
         f"Usually not. OKX's referral FAQ says the code can't be added after sign-up and that a referral relationship usually can't be added or changed once registration is complete. It also says registering multiple accounts violates its rules, so the {config['brand']} rebate only works on a new account opened through our link."),
    ]
    out.append(dict(
        slug="okx-sign-up",
        venue=ok37,
        title=f"OKX Sign Up 2026: Register, Verify and Get {r37}% of Your Fees Back | {config['brand']}",
        h1="Signing up on OKX, <em>before the referral field closes.</em>",
        crumb="OKX sign-up guide",
        desc=(f"How to sign up on OKX with email and phone, pass identity verification, find your UID and claim {r37}% of "
              f"your futures fees back each week. Steps from OKX's own help centre, and why the referral code can't be added later."),
        lede=("Country, email, phone, two six-digit codes and a password open the account; an ID and a selfie let it trade. "
              "Here is each step as OKX describes it, and the collapsed field you can only fill in once."),
        published="2026-12-09", modified="2026-12-09", checked="9 Dec 2026 (sign-up steps) · 1 Dec 2026 (fees)",
        keyword="okx sign up",
        body=body37, faqs=faqs37, signup=sign37,
        side_big=pct(net(O_TAKER, r37)), side_label=f"OKX taker you effectively pay after the {r37}% rebate (standard {pct(O_TAKER)})",
    ))

    # ---- Gate sign-up, verification and UID (2026-12-10, 서이오) ---------------------------------------------------
    # Target query: "gate.io sign up" / "gate sign up" / "how to register on gate.io" (SERP 12/10: intercom.help referral-spam
    #   articles, sites.google, together.ai/flux.ai shares, vocus, tradingfinder, Gate's own help pages; none carries the reader
    #   on to UID + rebate). "gate sign up" alone is ambiguous (government 'GATE' portals), so the title says Gate.io too.
    # Read 2026-12-10 on Gate's own help centre:
    #  GT_REGW (Web, dated 26 Jan 2026): Register (top right) -> Country/Region of Residence + accept User Agreement and Privacy
    #    Policy -> email or phone -> Next -> verification code -> Next -> set login password -> Confirm. FAQ: "Each email address
    #    or phone number can only be used to register one Gate account." Recommends 2FA right after first login.
    #  GT_REGA (App, dated 2 Sep 2021): Sign up (upper left) -> same flow; "The verification code is valid for 15 minutes";
    #    recommends a strong password with letters, numbers and symbols; region info must be accurate.
    #  No Gate page read mentions a referral/invitation code field, Google/Apple/Telegram sign-up, password length or code length
    #    -> none claimed. Gate US page (en-us/45215) not used (US entity, out of scope).
    #  GT_KYCW (Web KYC, dated 16 Feb 2020): avatar top right -> Identification -> Verify Now; Residence, Nationality, ID type must
    #    match document; phone QR / webcam / gesture-photo fallback; passport, ID card or driver's licence; address proof optional
    #    (utility bill or bank statement) and raises withdrawal limits; review "usually within a few minutes", up to 1 business day.
    #  GT_KYCA (App KYC, dated 16 Oct 2021): avatar top left -> Profile -> KYC (Identity Verification) -> Verify Now; unverified
    #    accounts cannot deposit or withdraw crypto or trade fiat; manual review up to 24-48 hours.
    #  GT_KYCF (KYC FAQ, Chinese, dated 6 Apr 2020): under-18s not eligible for verification; physical document photos only
    #    (no scans/screenshots/edits), JPG/PNG <= 4 MB, document within validity. Review times differ by page -> quoted as range.
    #  UID: G_UID (checked 30 Nov 2026). Fees: G_MAKER/G_TAKER 0.02/0.05 VIP 0 (G_FEES, checked 26 Nov 2026).
    GT_REGW = "https://www.gate.com/help/guide/register_install/49476"
    GT_REGA = "https://www.gate.com/help/guide/register_install/22296"
    GT_KYCW = "https://www.gate.com/help/guide/security-settings/17293/how-to-complete-identity-verification-on-gate-web"
    GT_KYCA = "https://www.gate.com/help/guide/security-settings/23118/how-to-perform-identity-verification-on-gate-app"
    GT_KYCF = "https://www.gate.com/help/guide/security-settings/17399/about-identity-verification-kyc-procedures"
    gt38 = V["gate"]
    assert (gt38["maker"], gt38["taker"]) == (G_MAKER, G_TAKER), "Gate fee in VENUES no longer matches the verified guide numbers"
    r38 = gt38["rebate"]
    sign38 = link(gt38, "guide-gate-signup")
    def s38(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos38, n38 = 5000, 20
    habits38 = [("Market in, market out", G_TAKER * 2), ("Limit in, market out", G_MAKER + G_TAKER), ("Limit in, limit out", G_MAKER * 2)]
    rows38 = "".join(
        f"<tr><td>{h}</td><td>{s38(pos38 * rt / 100)}</td><td>{s38(pos38 * rt / 100 * n38)}</td>"
        f"<td>+{s38(pos38 * rt / 100 * n38 * r38 / 100)}</td><td>{s38(pos38 * rt / 100 * n38 * (1 - r38 / 100))}</td></tr>"
        for h, rt in habits38)
    mid38 = pos38 * (G_MAKER + G_TAKER) / 100 * n38
    body38 = f"""
<h2>The short version</h2>
<p>Opening a Gate account (the exchange still widely known by its old name, Gate.io) is one of the shorter sign-ups among the big futures venues. You pick the country you live in, accept the user agreement, give an email address <i>or</i> a phone number, type in the code Gate sends, and set a password. Gate's help centre lists five steps for the website and the same five for the app.</p>
<p>Trading comes a step later. Gate's app guide says an account without identity verification has limited functions and cannot deposit or withdraw crypto, so in practice you will verify with an ID and a face scan before you fund anything. The part that decides what you pay in fees happens earlier still: the account is tied to whoever referred it at the moment it is created. Open the form through a rebate link and {r38}% of the futures fees you pay on Gate comes back to you every week. Below is each step as Gate's help centre describes it, then what {r38}% back is worth in dollars.</p>
<p class="src">Sources: Gate Help Center, <a href="{GT_REGW}" target="_blank" rel="noopener">How to Register and Log In to Your Account on Gate (Web Version)</a> (dated 26 Jan 2026) and <a href="{GT_REGA}" target="_blank" rel="noopener">How to Register an Account on Gate (App Version)</a> (dated 2 Sep 2021), read 10 Dec 2026. Gate runs regional sites and moves buttons from time to time; the order of the steps is what matters.</p>

<h2>Before you start</h2>
<ul>
  <li><b>Check that Gate serves where you live.</b> The first screen asks for your country or region of residence, and Gate's app guide says that information must be accurate. Pick where you actually live, not where it would be convenient to say you live. {config['brand']} is not for residents of the Republic of Korea or the United States.</li>
  <li><b>Use an email or phone you will keep.</b> Gate's web guide says each email address or phone number can register only one Gate account, and the same contact is where your login and withdrawal codes will go.</li>
  <li><b>Keep a valid ID nearby.</b> Verification asks for a passport, national ID card or driver's licence that is still in date, photographed as the physical document. Gate's KYC FAQ says users under 18 are not eligible for verification.</li>
</ul>

<h2>Step 1: create the account</h2>
<p>Open our <a href="{sign38}" target="_blank" rel="sponsored nofollow noopener">Gate sign-up link</a> on the device you plan to trade on. The referral travels with the link, so there is nothing to type.</p>
<ol class="gd-steps">
  <li><div><b>Press Register</b><p>On the website it sits in the upper-right corner (the help page calls it Register). In the app, tap Sign up in the upper-left corner.</p></div></li>
  <li><div><b>Choose your country and accept the terms</b><p>Select your Country/Region of Residence, tick the box accepting Gate's User Agreement and Privacy Policy, then press the button to start creating the account.</p></div></li>
  <li><div><b>Enter an email or a phone number</b><p>Choose one, type it in and press Next. If the form also shows a referral or invitation code field, check that it is filled in before you go on; if you came through our link and it is empty, message us on Telegram first.</p></div></li>
  <li><div><b>Enter the verification code</b><p>Gate sends a code to the email or phone you chose. Its app guide says the code is valid for 15 minutes; if nothing arrives, check spam and use the Resend button.</p></div></li>
  <li><div><b>Set your login password and confirm</b><p>Gate recommends a strong password with letters, numbers and symbols. Use one you do not use anywhere else, then press Confirm. The account now exists.</p></div></li>
</ol>
<p style="margin-top:20px">Gate's help pages describe no way to attach a referral to an account after this point. If the referral matters to you, it has to be right on this screen.</p>

<h2>Step 2: verify your identity</h2>
<p>On the website, click the <b>avatar in the upper-right corner</b>, choose <b>Identification</b>, then <b>Verify Now</b>. In the app, tap the <b>profile icon in the upper-left corner</b>, then <b>Profile &gt; KYC (Identity Verification) &gt; Verify Now</b>.</p>
<ol class="gd-steps">
  <li><div><b>Enter residence, nationality and ID type</b><p>Gate says these must match your document exactly. Do not use someone else's document.</p></div></li>
  <li><div><b>Photograph the document</b><p>Use the physical passport, ID card or driver's licence. Gate's FAQ says copies, scans, screenshots and edited images are not accepted, and uploads must be JPG or PNG, no larger than 4 MB, clear and without glare.</p></div></li>
  <li><div><b>Do the face check</b><p>On the website you can scan a QR code and finish on your phone, or use the computer's camera. If face recognition keeps failing, the web flow offers a gesture photo instead.</p></div></li>
  <li><div><b>Check the name and number, then submit</b><p>Address verification is optional. Gate says adding a utility bill or bank statement raises your account privileges and withdrawal limits.</p></div></li>
</ol>
<p style="margin-top:20px">How long the review takes depends on which Gate page you read. The web guide says usually a few minutes and up to one business day; the app guide says a manual review can take 24 to 48 hours. Plan for the longer figure and verify before you need to move money.</p>
<p class="src">Sources: <a href="{GT_KYCW}" target="_blank" rel="noopener">How to Complete Identity Verification on Gate (Web)</a>, <a href="{GT_KYCA}" target="_blank" rel="noopener">How to Perform Identity Verification on Gate (App)</a> and <a href="{GT_KYCF}" target="_blank" rel="noopener">Gate's KYC FAQ</a>, read 10 Dec 2026.</p>

<h2>Step 3: secure the account</h2>
<p>Gate's own web guide recommends enabling two-factor authentication right after your first login. Do it before any money goes in, and store any backup key offline rather than in a photo on your phone. Exchange phishing pages copy sign-up screens closely, so bookmark the real Gate address instead of following links in messages or ads.</p>

<h2>Step 4: copy your UID</h2>
<p>Your UID is the number Gate assigns to the account when it is created. On the website, click the <b>avatar in the top-right corner</b>; the UID is the first row of the Personal Information Overview. In the app, tap the <b>avatar in the top-left corner</b>, tap the top of your personal page, and the UID is on the <b>User Center</b> page. Our <a href="gate-uid.html">Gate UID guide</a> covers both routes and what is safe to share.</p>
<p>A UID cannot be used to log in, trade or withdraw. Your password, verification codes, 2FA backup key and API keys are another matter: nobody at {config['brand']} will ever ask for them.</p>
<p class="src">Source: <a href="{G_UID}" target="_blank" rel="noopener">How to Find my Gate UID</a> (Gate Help Center, dated 13 Mar 2025), checked 30 Nov 2026.</p>

<h2>Step 5: register the UID for the rebate</h2>
<p>Send "Gate + your UID" to <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a> on Telegram. We check that the account sits under our referral and confirm within 24 hours. From then on, {r38}% of the futures trading fees you pay on Gate is paid back in USDT every Monday. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p>
<p>If you already have a Gate account opened without our link, it is not in our referral report and we cannot move it across. Gate's web guide also says one email or phone number can register only one account, so do not try to work around it; look at one of the <a href="lowest-futures-fees.html">other exchanges we cover</a> instead.</p>

<h2>What {r38}% back is worth</h2>
<p>At VIP 0, where every new account starts, Gate charges {pct(G_MAKER)} for maker orders and {pct(G_TAKER)} for taker orders on USDT-margined perpetual futures. The fee is charged on the full position value each time an order fills, once to open and once to close. Here is a {s38(pos38)} position opened and closed {n38} times in a month, under three order habits:</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Per round trip</th><th>Fees for {n38}</th><th>Rebate {r38}%</th><th>Net cost</th></tr></thead>
  <tbody>{rows38}</tbody>
</table></div>
<p class="src">Rates from <a href="{G_FEES}" target="_blank" rel="noopener">Gate Learn: Gate.com Fees Explained</a> (last updated 4 Nov 2026), checked 26 Nov 2026. Funding, slippage, GT payment discounts and VIP tiers are not included. This is arithmetic on costs, not a forecast of anyone's results. The rate in your own order panel always applies.</p>
<p>Most traders sit in the middle row: a limit order to get in, a market order or a triggered stop to get out. On that habit, {s38(mid38)} of monthly fees returns {s38(mid38 * r38 / 100)}. In rate terms, the rebate takes the taker fee you effectively pay from {pct(G_TAKER)} to <b>{pct(net(G_TAKER, r38))}</b>, and maker from {pct(G_MAKER)} to {pct(net(G_MAKER, r38))}. Our <a href="gate-futures-fees.html">Gate futures fees guide</a> covers funding and VIP levels, the <a href="okx-vs-gate-futures-fees.html">OKX vs Gate comparison</a> sets it against an exchange with the same headline rate, and the <a href="../exchanges/gate.html">Gate rebate page</a> has the full terms.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money fast, up to your whole margin. A rebate lowers what you pay in fees; it does not make a losing strategy profitable, and it is not income. Use low leverage while you learn, and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Gate decides which countries it serves and runs separate regional entities, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of anywhere the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from Gate and passes part of it to you as the rebate.</p>
</div>
"""
    faqs38 = [
        ("Is Gate the same exchange as Gate.io?",
         "Yes. The exchange now runs at gate.com and calls itself Gate, but many people still search for it as Gate.io. The sign-up steps on this page come from the help centre at gate.com."),
        ("Do I need to verify my identity on Gate?",
         "You can create the account with just an email or phone number and a password. Gate's app guide then says unverified accounts have limited functions and cannot deposit or withdraw crypto or trade fiat. Verification uses a passport, ID card or driver's licence plus a face check, and Gate's pages put the review anywhere from a few minutes to 48 hours."),
        ("Can I add a referral to a Gate account I already have?",
         f"Gate's help pages describe no way to add one after registration, and the referral is recorded when the account is created. Gate also says each email or phone number can register only one account, so the {config['brand']} rebate works on a new account opened through our link."),
    ]
    out.append(dict(
        slug="gate-sign-up",
        venue=gt38,
        title=f"Gate.io Sign Up 2026: Register, Verify and Get {r38}% of Your Fees Back | {config['brand']}",
        h1="Signing up on Gate, <em>with the referral attached from the start.</em>",
        crumb="Gate sign-up guide",
        desc=(f"How to sign up on Gate (Gate.io) by email or phone, pass identity verification, turn on 2FA, find your UID "
              f"and claim {r38}% of your futures fees back each week. Steps from Gate's own help centre."),
        lede=("Country, email or phone, one code and a password open the account; an ID and a face check let it move money. "
              "Here is each step as Gate describes it, and why the referral has to be in place before you press Confirm."),
        published="2026-12-10", modified="2026-12-10", checked="10 Dec 2026 (sign-up steps) · 26 Nov 2026 (fees)",
        keyword="gate.io sign up",
        body=body38, faqs=faqs38, signup=sign38,
        side_big=pct(net(G_TAKER, r38)), side_label=f"Gate taker you effectively pay after the {r38}% rebate (standard {pct(G_TAKER)})",
    ))
    # ---- Bitget stock perps fees (2026-12-10, 서이오) --------------------------------------------
    # Verified 2026-12-10 on Bitget's own pages:
    #  SP_FAQ  "Bitget Stock Perps FAQ" (support centre, 2026-01-09): maker 0.02% / taker 0.06%, "similar to regular
    #          USDT-M perpetual futures"; funding every 8h for most, 4h for a few; 24/7 trading; mark price from order-book EMA
    #          while US markets are closed, prices may gap at the open; most up to 20x, AAPL/AMZN/GOOGL/META up to 100x;
    #          400+ stock perps; VIP tiers, promotions and BGB give discounts; beginners 5x-10x suggested.
    #  SP_UEX  "How to Trade Tokenized Stocks and Stock Perps With USDT on Bitget UEX" (2026-06-29): perps 0.02/0.06,
    #          tokenized spot stocks 0.1% maker and taker, funding every 8h.
    #  SP_CMP  Academy "Stock Perps vs. Crypto Futures" (2026-03-09): "maker fees can be 0% ... with many limited-time perks".
    #  Funding caps differ between pages (1% vs 0.5%) and leverage limits differ between pages -> not stated as one number.
    bs = V["bitget"]
    SP_MAKER, SP_TAKER = 0.02, 0.06
    assert (bs["maker"], bs["taker"]) == (SP_MAKER, SP_TAKER), "Bitget fee in VENUES no longer matches the verified stock-perp numbers"
    rs = bs["rebate"]
    SP_FAQ = "https://www.bitget.com/support/articles/12560603847596"
    SP_UEX = "https://www.bitget.com/support/articles/12560603887612"
    SP_CMP = "https://www.bitget.com/academy/stock-futures-vs-crypto-futures"
    SP_GUIDE = "https://www.bitget.com/support/articles/12560603847519"
    sgn = link(bs, "guide-bitget-stock-perps")
    def usd_s(x): return f"${x:,.2f}"
    sp_pos = 5000
    sp_t, sp_m = sp_pos * SP_TAKER / 100, sp_pos * SP_MAKER / 100
    sp_rt_t, sp_rt_mix, sp_rt_m = sp_t * 2, sp_m + sp_t, sp_m * 2
    sp_n = 20
    rows_s = [("Market in, market out", sp_rt_t), ("Limit in, market out", sp_rt_mix), ("Limit in, limit out", sp_rt_m)]
    tbl_s = "".join(
        f"<tr><td>{lbl}</td><td>{usd_s(rt)}</td><td>{usd_s(rt * sp_n)}</td><td>+{usd_s(rt * sp_n * rs / 100)}</td><td>{usd_s(rt * sp_n * (1 - rs / 100))}</td></tr>"
        for lbl, rt in rows_s)
    lev_margin = 500
    body39 = f"""
<h2>The short version</h2>
<p>Bitget's stock perpetuals, the USDT-margined contracts that track shares such as Nvidia, Tesla or Apple, cost <b>{pct(SP_MAKER)} for maker orders and {pct(SP_TAKER)} for taker orders</b> on a standard account. That is the rate printed in Bitget's own stock perps FAQ, and Bitget says the fees are similar to those of its regular USDT-M crypto perpetuals. We checked it on 10 December 2026, together with a second Bitget help article from June 2026 that lists the same two numbers.</p>
<p>So the headline answer is short. The interesting part is what that rate means once you add leverage, round trips and funding, and how stock perps differ from buying tokenized shares on Bitget's spot market, which is priced differently. This guide works through each in dollars.</p>
<p class="src">Sources: <a href="{SP_FAQ}" target="_blank" rel="noopener">Bitget Stock Perps FAQ</a> (Bitget support centre, dated 9 Jan 2026) and <a href="{SP_UEX}" target="_blank" rel="noopener">How to trade tokenized stocks and stock perps with USDT</a> (dated 29 Jun 2026), both checked 10 Dec 2026. The rate on the contract page in your logged-in account always takes precedence.</p>

<h2>Three Bitget stock products, three prices</h2>
<p>Searches for "Bitget stock fees" mix up products that Bitget prices separately. The table puts them side by side.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Product</th><th>What you hold</th><th>Maker</th><th>Taker</th></tr></thead>
  <tbody>
    <tr><td>Stock perps (USDT-M futures)</td><td>A leveraged contract on the share price, settled in USDT</td><td>{pct(SP_MAKER)}</td><td>{pct(SP_TAKER)}</td></tr>
    <tr><td>Tokenized stocks (spot)</td><td>A token that tracks the share, no leverage</td><td>0.1%</td><td>0.1%</td></tr>
    <tr><td>Crypto USDT-M perps</td><td>A leveraged contract on a coin</td><td>{pct(SP_MAKER)}</td><td>{pct(SP_TAKER)}</td></tr>
  </tbody>
</table></div>
<p class="src">Stock perp and tokenized stock rates from Bitget's <a href="{SP_UEX}" target="_blank" rel="noopener">USDT stocks guide</a>; crypto perp rate from our <a href="bitget-futures-fees.html">Bitget futures fees guide</a>. All standard, non-VIP rates, checked 10 Dec 2026.</p>
<p>The perp rate looks far cheaper than spot, but the comparison is not like for like. The futures fee is charged on the full position value, leverage included, while the spot fee is charged on what you actually buy. Open a ${sp_pos:,} stock perp with ${lev_margin:,} of margin at 10x and you pay fees on ${sp_pos:,}, not on ${lev_margin:,}. Our guide to <a href="futures-fees-leverage.html">futures fees and leverage</a> shows how quickly that adds up as a share of margin.</p>

<h2>What a month of stock perp trading costs</h2>
<p>Take a trader who opens and closes a ${sp_pos:,} stock perp position {sp_n} times a month. A taker fill costs ${sp_pos:,} × {pct(SP_TAKER)} = <b>{usd_s(sp_t)}</b>; a maker fill costs ${sp_pos:,} × {pct(SP_MAKER)} = <b>{usd_s(sp_m)}</b>. You pay once to open and once to close, so the order type on each leg decides the bill.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Per round trip</th><th>{sp_n} trips / month</th><th>{rs}% rebate</th><th>Net cost</th></tr></thead>
  <tbody>{tbl_s}</tbody>
</table></div>
<p class="src">Standard rates {pct(SP_MAKER)} / {pct(SP_TAKER)} from Bitget's stock perps FAQ, checked 10 Dec 2026. Funding, VIP and BGB discounts are not included. This is arithmetic on an example, not a forecast of anyone's trading.</p>
<p>The spread between the first and last row is the whole argument for limit orders. A trader who rests limit orders on both legs pays a third of what a market-order trader pays for the same volume. Stop-losses usually fill as taker orders, so in practice most people land somewhere in the middle row.</p>

<h2>Funding, weekends and the US market close</h2>
<p>A stock perp has no expiry, so, like a crypto perp, it uses funding payments to stay close to the underlying price. Bitget's FAQ says funding is settled between longs and shorts every eight hours for most stock perps and every four hours for a few. Depending on which side of the market you are on, you pay it or receive it. It goes from trader to trader, so no trading fee is charged on it and no rebate applies to it. Our <a href="how-funding-fees-work.html">funding fees guide</a> explains the mechanics with numbers.</p>
<p>The bigger difference from crypto is the clock. Bitget says its stock perps trade 24/7, all year, but the shares behind them do not. While US markets are closed, Bitget's FAQ says the mark price is calculated from order-book quotes using an exponential moving average, liquidity and volatility may differ, and prices may gap up or down when the market reopens. A position held over a weekend or an earnings release can therefore move a long way in one step, and a stop order may fill well away from where you set it. That is a risk point, not a fee point, but it changes what a trade really costs.</p>
<p>Bitget's pages also give different maximum funding rates and leverage limits depending on the article and the contract. The FAQ says most stock perps support up to 20x and a few, such as AAPL, AMZN, GOOGL and META, up to 100x, and it suggests beginners start at 5x to 10x. Check the contract page for the limits that apply to the share you want to trade.</p>
<p class="src">Source: <a href="{SP_FAQ}" target="_blank" rel="noopener">Bitget Stock Perps FAQ</a> and <a href="{SP_GUIDE}" target="_blank" rel="noopener">Bitget Stock Perps: A Complete Guide</a>, checked 10 Dec 2026.</p>

<h2>What about "zero maker fee" headlines?</h2>
<p>You may have read that Bitget charges nothing to makers on stock perps. Bitget has promoted stock perps with limited-time offers, and one of its own academy pages says maker fees "can be 0%" with "many limited-time perks". Those are promotions with their own terms and end dates, not the standard rate. Bitget's FAQ, its support guide and its 2026 stock perps trading guide all list {pct(SP_MAKER)} / {pct(SP_TAKER)}, and that is the rate to plan with. If a promotion is live when you trade, the contract page will show the lower number.</p>
<p class="src">Source: <a href="{SP_CMP}" target="_blank" rel="noopener">Bitget Stock Perps vs. Crypto Futures</a> (Bitget Academy, dated 9 Mar 2026), checked 10 Dec 2026.</p>

<h2>Ways to pay less on Bitget stock perps</h2>
<ul>
  <li><b>Rest limit orders.</b> Entering and exiting as a maker cuts each leg from {pct(SP_TAKER)} to {pct(SP_MAKER)}.</li>
  <li><b>Keep leverage modest.</b> Leverage does not change the rate, but it raises the position value the rate is charged on, so the same margin carries a bigger fee bill.</li>
  <li><b>Check VIP and BGB.</b> Bitget's FAQ says VIP tiers, certain promotions and paying fees in BGB give discounted rates. Read the live thresholds on Bitget's fee schedule.</li>
  <li><b>Get part of the fee back.</b> Through {config['brand']}, {rs}% of the Bitget futures fees on an account opened through our link is paid back to you in USDT every Monday. Stock perps are USDT-M futures on Bitget, but rebates are paid on the fees that appear in our Bitget partner report, so if stock perps will be most of your volume, send us your UID first and we will confirm they show up before you rely on it.</li>
</ul>
<p>If you trade stock contracts on more than one venue, note that Gate also prices its perpetuals on stocks, metals and indices on a separate schedule; our <a href="gate-futures-fees.html">Gate futures fees guide</a> covers it. To compare crypto perp costs across all venues, use the <a href="../index.html#venues">exchange ranking</a> or the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the {rs}% rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new Bitget account through our link</b><p>Use the sign-up button on this page. The referral is attached by the link, so there is no code to type. It only works for a new account. Our <a href="bitget-sign-up.html">Bitget sign-up guide</a> walks through each screen.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Set a strong password and two-factor authentication. Bitget's FAQ lists identity verification as the first step before trading stock perps.</p></div></li>
  <li><div><b>Copy your UID</b><p>Open your profile in the Bitget app or website; the UID is the account number shown there. See <a href="bitget-uid.html">how to find your Bitget UID</a> if you cannot spot it.</p></div></li>
  <li><div><b>Send "Bitget + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send your password, 2FA codes or API keys.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>The rebate for the previous week arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p style="margin-top:20px">More on the account itself is on our <a href="../exchanges/bitget.html">Bitget referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Stock perps are leveraged derivatives, not shares. You do not own the stock, receive no shareholder rights, and can lose your whole margin quickly, including on price gaps when the US market reopens. Start with low leverage and only trade money you can afford to lose. A fee rebate lowers your costs; it does not make a losing strategy profitable.</p>
  <p style="margin-top:12px">Bitget decides which countries and products it serves, and stock perps may not be available everywhere, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any share price, and {config['brand']} earns a referral commission, part of which it shares with you as the rebate.</p>
</div>
"""
    faqs39 = [
        ("What are Bitget's stock perps fees?",
         f"On a standard account, Bitget stock perpetuals cost {pct(SP_MAKER)} for maker orders and {pct(SP_TAKER)} for taker orders, the same as its regular USDT-M crypto perpetuals, according to Bitget's stock perps FAQ (checked 10 December 2026). Tokenized stocks on spot are priced separately at 0.1%. VIP tiers, BGB and promotions can lower the rate, and the rate on your contract page applies."),
        ("Do Bitget stock perps charge funding fees?",
         "Yes. Bitget says funding is settled between longs and shorts every eight hours for most stock perps and every four hours for a few. You pay or receive it depending on your side. Funding goes between traders, not to the exchange, so no rebate applies to it."),
        ("Can I get a rebate on Bitget stock perps fees?",
         f"Bitget lists stock perps as USDT-M futures, and through {config['brand']} {rs}% of the Bitget futures fees on an account opened through our link is paid back weekly in USDT. Rebates follow the fees shown in our Bitget partner report, so if stock perps will be most of your volume, send us your UID first and we will confirm they are counted."),
    ]
    out.append(dict(
        slug="bitget-stock-perps-fees",
        venue=bs,
        title=f"Bitget Stock Perps Fees 2026: Maker, Taker, Funding & a {rs}% Rebate | {config['brand']}",
        h1="Bitget stock perps fees, <em>worked out in dollars.</em>",
        crumb="Bitget stock perps fees",
        desc=(f"Bitget stock perps cost {pct(SP_MAKER)} maker / {pct(SP_TAKER)} taker, tokenized stocks 0.1%. A month of trades in dollars, "
              f"funding and weekend gaps, zero-fee promos explained, and a {rs}% rebate."),
        lede=(f"Contracts on Nvidia, Tesla or Apple cost the same {pct(SP_MAKER)} / {pct(SP_TAKER)} as Bitget's crypto perps. "
              "Here is what that means per trade and per month, how funding and the US market close change the picture, and where the zero-fee headlines come from."),
        published="2026-12-10", modified="2026-12-10", checked="10 Dec 2026",
        keyword="bitget stock perps fees",
        body=body39, faqs=faqs39, signup=sgn,
        side_big=pct(net(SP_TAKER, rs)), side_label=f"Bitget taker you effectively pay after the {rs}% rebate (standard {pct(SP_TAKER)})",
    ))
    # ---- OrangeX futures fees (2026-12-11, 서이오) --------------------------------------------
    # Verified 2026-12-11 on OrangeX's own pages:
    #  OX_GUIDE "USDT-M Futures Trading on OrangeX.com: Complete Guide" (updated 2026/09/16): maker 0.02% / taker 0.05%,
    #           fees on notional value, VIP discounts (no table), funding every 8h, "up to 200x on select pairs".
    #  OX_OVER  "Fee Structures on OrangeX.com" (updated 2026/09/16): perpetual 0.02% / 0.06%, spot 0.10/0.10, copy trading 0.06/0.06.
    #           -> the two 2026/09/16 pages disagree on taker (0.05 vs 0.06): both shown, VENUES value (0.05) kept.
    #  OX_CALC  "Futures Fee Structure & Fee Calculations" (support, updated 2023-08-30): 0.02/0.05, fee = notional x rate,
    #           10 BTC @ 40,000 -> maker 80 USDT, taker 200 USDT.
    #  OX_FUND  "Introduction to OrangeX.com Futures Funding Rates" (updated 2026/09/16): 00:00/08:00/16:00 UTC, only positions
    #           open at that time, OrangeX takes no fee, amount = mark price x size x rate, cap/floor +-0.75%, BTCUSDT example 125x.
    #  The fee-rates page itself (agreement/fee-rates) loads numbers by script and showed none to us.
    ox = V["orangex"]
    OX_MAKER, OX_TAKER, OX_TAKER_ALT = 0.02, 0.05, 0.06
    assert (ox["maker"], ox["taker"]) == (OX_MAKER, OX_TAKER), "OrangeX fee in VENUES no longer matches the verified numbers"
    ro = ox["rebate"]
    OX_GUIDE = "https://www.orangex.com/support/faq/articles/1766-usdt-m-futures-trading-complete-guide"
    OX_OVER = "https://www.orangex.com/support/3/articles/371-fee-structure-overview-371"
    OX_CALC = "https://support.orangex.com/hc/en-us/articles/16774208296727-Futures-Fee-Structure-Fee-Calculations"
    OX_FUND = "https://www.orangex.com/support/help/articles/394-introduction-to-orangex-futures-funding-rates"
    OX_RATES = "https://www.orangex.com/agreement/fee-rates"
    oxs = link(ox, "guide-orangex-fees")
    def usd_o(x): return f"${x:,.2f}"
    ox_pos, ox_n = 5000, 20
    ox_m = ox_pos * OX_MAKER / 100
    ox_t, ox_t2 = ox_pos * OX_TAKER / 100, ox_pos * OX_TAKER_ALT / 100
    rows_o = [("Market in, market out", ox_t * 2, ox_t2 * 2), ("Limit in, market out", ox_m + ox_t, ox_m + ox_t2), ("Limit in, limit out", ox_m * 2, ox_m * 2)]
    def _cell(rt): return f"{usd_o(rt * ox_n)} → <b>{usd_o(rt * ox_n * (1 - ro / 100))}</b>"
    tbl_o = "".join(f"<tr><td>{lbl}</td><td>{usd_o(a)}</td><td>{_cell(a)}</td><td>{_cell(b)}</td></tr>" for lbl, a, b in rows_o)
    ox_fund_rate = 0.01
    ox_fund = ox_pos * ox_fund_rate / 100
    body40 = f"""
<h2>The short version</h2>
<p>OrangeX charges <b>{pct(OX_MAKER)} for maker orders</b> on its USDT-margined perpetual futures. For taker orders, OrangeX's own help centre gives two numbers: its USDT-M futures guide says <b>{pct(OX_TAKER)}</b>, while its fee-structure overview, updated on the same day in September 2026, lists <b>{pct(OX_TAKER_ALT)}</b>. We read both on 11 December 2026. The fee-rate page itself fills its table by script and showed us no numbers, so we cannot tell you which of the two is current.</p>
<p>Rather than pick one, this guide works every example at both rates. The difference is one cent per $100 traded, which sounds tiny until you multiply it by a month of market orders. Whichever applies, the figure shown on the order panel and in your fee history after logging in is the one you pay.</p>
<p class="src">Sources: <a href="{OX_GUIDE}" target="_blank" rel="noopener">USDT-M Futures Trading on OrangeX.com: Complete Guide</a> and <a href="{OX_OVER}" target="_blank" rel="noopener">Fee Structures on OrangeX.com</a>, both marked updated 16 Sep 2026, checked 11 Dec 2026. Live table: <a href="{OX_RATES}" target="_blank" rel="noopener">OrangeX fee rates</a>.</p>

<h2>How OrangeX works out a futures fee</h2>
<p>The formula is the standard one. OrangeX's support article on fee calculations puts it as <i>transaction fee = notional value × fee rate</i>, where notional value is the fill price times the amount bought or sold. Margin and leverage do not enter the formula, which is why a 20x position pays twenty times the fee of the same margin used unlevered. Our guide to <a href="futures-fees-leverage.html">futures fees and leverage</a> shows how fast that grows as a share of margin.</p>
<p>OrangeX's own worked example uses 10 BTC of the BTC/USDT perpetual at 40,000 USDT, a notional of 400,000 USDT. Filled as a maker, the fee is 80 USDT; filled as a taker at {pct(OX_TAKER)}, it is 200 USDT. At {pct(OX_TAKER_ALT)} the same taker fill would cost 240 USDT. The fee is charged on each fill, so a trade costs you once on the way in and again on the way out.</p>
<p class="src">Source: <a href="{OX_CALC}" target="_blank" rel="noopener">Futures Fee Structure &amp; Fee Calculations</a> (OrangeX support, updated 30 Aug 2023), checked 11 Dec 2026.</p>

<h2>A month of trading, at both taker rates</h2>
<p>Take a trader who opens and closes a ${ox_pos:,} position {ox_n} times a month. A maker fill costs {usd_o(ox_m)}. A taker fill costs {usd_o(ox_t)} at {pct(OX_TAKER)} or {usd_o(ox_t2)} at {pct(OX_TAKER_ALT)}. The table shows the monthly bill for three order habits, before and after the {ro}% rebate.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Per round trip (at {pct(OX_TAKER)})</th><th>{ox_n} trips, taker {pct(OX_TAKER)}: fee → after {ro}% back</th><th>{ox_n} trips, taker {pct(OX_TAKER_ALT)}: fee → after {ro}% back</th></tr></thead>
  <tbody>{tbl_o}</tbody>
</table></div>
<p class="src">Maker {pct(OX_MAKER)}, taker {pct(OX_TAKER)} or {pct(OX_TAKER_ALT)} from the two OrangeX pages above, checked 11 Dec 2026. Funding and any VIP discount are left out. This is arithmetic on an example, not a forecast of anyone's results.</p>
<p>Two things stand out. First, the order type matters more than the taker dispute: moving both legs to limit orders cuts the bill by more than half under either rate. Second, the rebate halves whatever you pay, so a market-order trader at the higher rate still ends up paying less than a non-rebated trader who uses limit orders on one leg. If you are unsure what makes an order maker or taker, our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> covers it, including why stop-losses usually fill as taker.</p>

<h2>Funding on OrangeX</h2>
<p>Perpetuals have no expiry, so they use funding payments between longs and shorts to stay near the spot price. OrangeX's funding article says payments happen every eight hours, at 00:00, 08:00 and 16:00 UTC, and only for positions that are open at that moment. Close before the timestamp and you neither pay nor receive. The amount is the position's value at the mark price times the funding rate, and OrangeX says it takes no fee from these transfers.</p>
<p>At a funding rate of {pct(ox_fund_rate)}, which is the default interest component OrangeX uses per interval, a ${ox_pos:,} position pays or receives {usd_o(ox_fund)} each time, depending on which side is paying. The rate moves with the market, and OrangeX caps it at 0.75% either way per interval, so in a stretched market a held position can cost far more than its trading fees. Because funding goes from trader to trader rather than to the exchange, no rebate applies to it. Our <a href="how-funding-fees-work.html">funding fees guide</a> explains the mechanics in more detail.</p>
<p class="src">Source: <a href="{OX_FUND}" target="_blank" rel="noopener">Introduction to OrangeX.com Futures Funding Rates</a> (updated 16 Sep 2026), checked 11 Dec 2026.</p>

<h2>Other things that change your OrangeX cost</h2>
<ul>
  <li><b>Leverage limits.</b> OrangeX's futures guide says leverage goes "up to 200x on select pairs", while the BTCUSDT example in its funding article uses 125x. Check the contract you trade. Higher leverage does not change the fee rate, but it does put more notional on the same margin.</li>
  <li><b>VIP tiers.</b> The futures guide says higher volumes unlock VIP discounts but gives no table, and the live fee page did not load for us. Treat any VIP rate as something to confirm in your account.</li>
  <li><b>Copy trading is priced separately.</b> OrangeX's overview lists copy trading at {pct(OX_TAKER_ALT)} for both maker and taker, and spot at 0.10% / 0.10%. The numbers in this guide are for perpetual futures only.</li>
  <li><b>A rebate on top.</b> Through {config['brand']}, {ro}% of the OrangeX futures fees on an account opened through our link is paid back in USDT every Monday. That brings the taker fee you effectively pay to {pct(net(OX_TAKER, ro))} at {pct(OX_TAKER)}, or {pct(net(OX_TAKER_ALT, ro))} at {pct(OX_TAKER_ALT)}, and the maker fee to {pct(net(OX_MAKER, ro))}. <a href="how-fee-rebates-work.html">How fee rebates work</a> explains where the money comes from.</li>
</ul>
<p>To see how OrangeX sits against the other venues we list, use the <a href="../index.html#venues">exchange ranking</a> sorted by fee after rebate, or plug your own volume into the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>. For a broader view, <a href="lowest-futures-fees.html">lowest crypto futures fees, ranked</a> covers six exchanges in the same format as this page.</p>

<h2>How to sign up and claim the {ro}% rebate</h2>
<ol class="gd-steps">
  <li><div><b>Open a new OrangeX account through our link</b><p>Use the sign-up button on this page. The invitation code is already in the link, so there is nothing to type. Rebates only work for an account created through the link, not for an existing one.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Set a strong, unique password and turn on two-factor authentication. Complete any identity checks OrangeX asks for before you deposit.</p></div></li>
  <li><div><b>Copy your UID</b><p>Your UID is the account ID shown in your OrangeX profile. If you cannot find it, message us and we will point you to it.</p></div></li>
  <li><div><b>Send "OrangeX + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm the account is linked within 24 hours. Never send your password, 2FA codes or API keys to anyone, including us.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>The rebate on the previous week's futures fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p style="margin-top:20px">Account details, availability notes and the full FAQ are on our <a href="../exchanges/orangex.html">OrangeX referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Perpetual futures are leveraged and you can lose your entire margin quickly, sometimes in a single move. High leverage makes liquidation more likely, not less. Start small, use stop-losses knowing they can slip, and only trade money you can afford to lose. A fee rebate lowers your trading costs; it does not make a losing strategy profitable.</p>
  <p style="margin-top:12px">OrangeX decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price, and {config['brand']} earns a referral commission, part of which it shares with you as the rebate.</p>
</div>
"""
    faqs40 = [
        ("What are OrangeX futures fees?",
         f"OrangeX charges {pct(OX_MAKER)} for maker orders on USDT-M perpetuals. Its help centre gives the taker fee as {pct(OX_TAKER)} in the futures trading guide and {pct(OX_TAKER_ALT)} in the fee-structure overview, both updated 16 September 2026 (checked 11 December 2026). The rate shown in your logged-in account is the one that applies."),
        ("How is the OrangeX futures fee calculated?",
         f"Fee = notional value × fee rate, charged on each fill, so you pay when you open and again when you close. A ${ox_pos:,} position costs {usd_o(ox_m)} per maker fill and {usd_o(ox_t)} or {usd_o(ox_t2)} per taker fill, depending on which taker rate applies. Funding is separate, every 8 hours at 00:00, 08:00 and 16:00 UTC."),
        ("Can I get a rebate on OrangeX trading fees?",
         f"Yes, for a new account opened through the {config['brand']} link. {ro}% of your OrangeX futures fees is paid back in USDT every Monday after you send your UID on Telegram. Funding payments are between traders and are not rebated."),
    ]
    out.append(dict(
        slug="orangex-futures-fees",
        venue=ox,
        title=f"OrangeX Futures Fees 2026: Maker, Taker, Funding & a {ro}% Rebate | {config['brand']}",
        h1="OrangeX futures fees, <em>at both published rates.</em>",
        crumb="OrangeX futures fees",
        desc=(f"OrangeX perpetuals: {pct(OX_MAKER)} maker, taker listed as {pct(OX_TAKER)} or {pct(OX_TAKER_ALT)} on its own pages. "
              f"Fee formula, a month of trades in dollars, funding times and a {ro}% rebate."),
        lede=(f"OrangeX's help centre lists two different taker fees for the same perpetuals. "
              "We checked both, worked out what each costs per trade and per month, and added how funding and the rebate change the bill."),
        published="2026-12-11", modified="2026-12-11", checked="11 Dec 2026",
        keyword="orangex fees",
        body=body40, faqs=faqs40, signup=oxs,
        side_big=pct(net(OX_TAKER, ro)), side_label=f"OrangeX taker you effectively pay after the {ro}% rebate (at the {pct(OX_TAKER)} rate)",
    ))
    # ---- Binance futures fees (2026-12-11, 서이오) --------------------------------------------
    # Verified 2026-12-11 on Binance's own support pages:
    #  BN_FEES "Binance Futures Fee Structure & Fee Calculations" (updated 2026-05-01): rates vary by VIP level (live table
    #          at fee/futureFee, which we could not read); worked example labelled hypothetical for a Regular User 0.02% maker /
    #          0.05% taker: buy 1 BTC BTCUSDT market @10,104 -> 5.052 USDT, sell limit @11,104 -> 2.2208 USDT.
    #          BNB pays fees -> 10% discount on standard fees for USDS-M futures (BNB must sit in the USDS-M futures wallet).
    #  BN_WHAT "What Fees are Generated in Binance Futures Trading?" (updated 2026-01-05): commission = notional x rate on every
    #          executed order; funding 8h (00/08/16 UTC) or 4h schedules, only positions held at settlement, no service fee;
    #          insurance clearance fee on forced liquidation.
    #  BN_FUND "Introduction to Binance Futures Funding Rates" (updated 2026-03-06): default 8h at 00/08/16 UTC, interest 0.01% per
    #          8h interval, close before the time = no funding, Binance takes no fee; since 2025-05-02 a contract whose last
    #          funding hit the cap/floor moves to 1h settlement; since 2026-01-02 it returns to 4h after 16 cycles at |rate|<=0.025%.
    #  -> VENUES 0.02/0.05 matches the official example; the live schedule itself is unread, so the text says so.
    bn = V["binance"]
    BN_MAKER, BN_TAKER, BN_BNB = 0.02, 0.05, 10
    assert (bn["maker"], bn["taker"]) == (BN_MAKER, BN_TAKER), "Binance fee in VENUES no longer matches the verified numbers"
    rbn = bn["rebate"]
    BN_FEES = "https://www.binance.com/en/support/faq/detail/360033544231"
    BN_WHAT = "https://www.binance.com/en/support/faq/detail/98488a516eb84e3eb34605683dffd554"
    BN_FUND = "https://www.binance.com/en/support/faq/detail/360033525031"
    BN_TABLE = "https://www.binance.com/en/fee/futureFee"
    bns = link(bn, "guide-binance-fees")
    def usd_b(x): return f"${x:,.2f}"
    bn_pos, bn_n = 5000, 20
    bn_m, bn_t = bn_pos * BN_MAKER / 100, bn_pos * BN_TAKER / 100
    bnb = 1 - BN_BNB / 100
    rows_b = [("Market in, market out", bn_t * 2), ("Limit in, market out", bn_m + bn_t), ("Limit in, limit out", bn_m * 2)]
    tbl_b = "".join(
        f"<tr><td>{lbl}</td><td>{usd_b(rt)}</td><td>{usd_b(rt * bn_n)}</td><td>{usd_b(rt * bn_n * bnb)}</td>"
        f"<td><b>{usd_b(rt * bn_n * bnb * (1 - rbn / 100))}</b></td></tr>" for lbl, rt in rows_b)
    bn_fund = bn_pos * 0.01 / 100
    t_bnb = BN_TAKER * bnb
    m_bnb = BN_MAKER * bnb
    def p3(x): return f"{x:.4f}".rstrip("0").rstrip(".") + "%"
    body41 = f"""
<h2>The short version</h2>
<p>On Binance USDⓈ-M perpetuals, a regular account (no VIP level) is priced at <b>{pct(BN_MAKER)} for maker orders</b> and <b>{pct(BN_TAKER)} for taker orders</b>. Those are the rates Binance uses for a "Regular User" in the worked example on its own fee-calculation page, which it updated in May 2026. Binance labels the example rates as hypothetical and keeps the live schedule on a separate fee-rate page that loads by script and showed us no numbers, so treat the order panel in your account as the final word.</p>
<p>Two things can bring the bill down. Paying fees in BNB takes <b>{BN_BNB}% off</b> standard USDⓈ-M futures fees, which puts the taker rate at {p3(t_bnb)}. And on an account opened through {config['brand']}, <b>{rbn}% of the fees you pay</b> comes back in USDT every Monday. Stack both and a taker fill costs you an effective {p3(t_bnb * (1 - rbn / 100))}.</p>
<p class="src">Sources: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance Futures Fee Structure &amp; Fee Calculations</a> (updated 1 May 2026) and <a href="{BN_WHAT}" target="_blank" rel="noopener">What Fees are Generated in Binance Futures Trading?</a> (updated 5 Jan 2026), both checked 11 Dec 2026. Live table: <a href="{BN_TABLE}" target="_blank" rel="noopener">Binance futures fee rates</a>.</p>

<h2>How Binance works out a futures fee</h2>
<p>Binance's help centre spells out the formula as <i>commission fee = notional value × fee rate</i>, where notional value on USDⓈ-M contracts is the number of contracts times the trade price. The fee is charged every time an order executes, so a trade costs you once on the way in and again on the way out. Margin and leverage are not in the formula at all. A 20x position pays the same fee as an unlevered position of the same size, which means it pays twenty times as much relative to the margin you put up. Our guide to <a href="futures-fees-leverage.html">futures fees and leverage</a> works through what that does to small accounts.</p>
<p>Binance's own example is a useful sanity check. A regular user buys 1 BTC of the BTCUSDT perpetual with a market order at 10,104 USDT and pays a taker fee of 10,104 × 0.05% = 5.052 USDT. They later sell the same 1 BTC with a limit order at 11,104 USDT and pay a maker fee of 11,104 × 0.02% = 2.2208 USDT. Notice that the exit fee is based on the exit price, not the entry price: the bigger the position becomes, the more it costs to close.</p>
<p class="src">Source: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance Futures Fee Structure &amp; Fee Calculations</a>, checked 11 Dec 2026.</p>

<h2>A month of trading in dollars</h2>
<p>Take a trader who opens and closes a ${bn_pos:,} position {bn_n} times a month. At the regular rates, a maker fill costs {usd_b(bn_m)} and a taker fill costs {usd_b(bn_t)}. The table shows the monthly bill for three order habits: at the standard rate, with the BNB discount, and with the BNB discount plus the {rbn}% rebate.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Per round trip</th><th>{bn_n} trips, standard</th><th>Paid in BNB (−{BN_BNB}%)</th><th>BNB + {rbn}% back</th></tr></thead>
  <tbody>{tbl_b}</tbody>
</table></div>
<p class="src">Maker {pct(BN_MAKER)} / taker {pct(BN_TAKER)} (Binance's regular-user example rates) and the {BN_BNB}% BNB discount, from the pages above, checked 11 Dec 2026. Funding and VIP discounts left out. This is arithmetic on an example, not a forecast of anyone's results.</p>
<p>The order habit is the biggest lever here. Moving both legs from market to limit orders cuts the standard bill from {usd_b(bn_t * 2 * bn_n)} to {usd_b(bn_m * 2 * bn_n)}. The rebate is the second lever, and it works whatever order type you use, which matters because stop-losses and liquidations nearly always fill as taker. If you are not sure what makes an order maker or taker on Binance, our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> covers it.</p>

<h2>The BNB discount, and its catch</h2>
<p>Binance gives a {BN_BNB}% discount on standard USDⓈ-M futures fees when they are paid in BNB. The catch is where the BNB sits. According to Binance, the BNB has to be in your USDⓈ-M futures account, and the balance has to cover the fee. If it does not, the fee is taken in USDT at the full rate. So it is worth keeping a small BNB buffer in the futures wallet rather than in spot.</p>
<p>The discount and the {config['brand']} rebate do not compete. The rebate is a share of whatever fee you actually paid, so with BNB switched on you get {rbn}% of the already-discounted fee back. Holding BNB does expose you to its price, which can move against you, so weigh the saving against that rather than buying BNB just for the discount.</p>

<h2>Funding on Binance</h2>
<p>Perpetuals have no expiry date, so longs and shorts swap funding payments to keep the contract close to the spot price. Binance's default schedule is every eight hours, at 00:00, 08:00 and 16:00 UTC, and some contracts settle every four hours. You only pay or receive funding if you hold a position at the settlement time; close before it and nothing changes hands. Binance says it takes no fee from these transfers, and because the money goes from trader to trader, no rebate applies to it.</p>
<p>The amount is the position's notional value at the mark price times the funding rate. Binance's default interest component is 0.01% per eight-hour interval, so at that rate a ${bn_pos:,} position would pay or receive {usd_b(bn_fund)} per settlement. Real rates move with the market. One Binance-specific rule to know: since May 2025, a USDⓈ-M contract whose last funding hit its cap or floor switches to hourly settlement, and since January 2026 it returns to every four hours once the rate has stayed small for 16 cycles in a row. In a stretched market, that means funding can hit a held position far more often than three times a day. Our <a href="how-funding-fees-work.html">funding fees guide</a> covers the mechanics.</p>
<p class="src">Source: <a href="{BN_FUND}" target="_blank" rel="noopener">Introduction to Binance Futures Funding Rates</a> (updated 6 Mar 2026), checked 11 Dec 2026.</p>

<h2>Other costs worth knowing</h2>
<ul>
  <li><b>Liquidation.</b> Binance lists a third fee type, the insurance clearance fee, which is taken when a position is forcibly liquidated. It is one more reason to keep leverage low enough that liquidation stays a distant possibility.</li>
  <li><b>VIP tiers.</b> Binance says fees vary by VIP level. Higher tiers pay less, but the schedule is on the live fee page, so check your own tier there.</li>
</ul>
<p>To see how Binance compares with the other venues we list, use the <a href="../index.html#venues">exchange ranking</a> sorted by fee after rebate, or put your own volume into the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>. <a href="lowest-futures-fees.html">Lowest crypto futures fees, ranked</a> lays the main exchanges side by side, and <a href="okx-futures-fees.html">OKX futures fees explained</a> covers the venue with the same headline rates.</p>

<h2>How to sign up and claim the {rbn}% rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that Binance serves your country</b><p>Binance does not operate everywhere, and some countries have their own local entity with different rules. Read its terms for where you live before you open an account.</p></div></li>
  <li><div><b>Open a new Binance account through our link</b><p>Use the sign-up button on this page. The referral ID is already in the link, so there is nothing to type. Rebates only work for an account created through the link, not for an existing one.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Set a strong, unique password, turn on two-factor authentication and complete the identity check Binance asks for before you deposit.</p></div></li>
  <li><div><b>Copy your UID</b><p>Your UID is the user ID shown in your Binance account profile. If you cannot find it, message us and we will point you to it.</p></div></li>
  <li><div><b>Send "Binance + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm the account is linked within 24 hours. Never send your password, 2FA codes or API keys to anyone, including us.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>The rebate on the previous week's futures fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p style="margin-top:20px">Account details, availability notes and the full FAQ are on our <a href="../exchanges/binance.html">Binance referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Perpetual futures are leveraged and you can lose your entire margin quickly, sometimes in a single move. High leverage makes liquidation more likely, not less. Start small, use stop-losses knowing they can slip, and only trade money you can afford to lose. A fee rebate lowers your trading costs; it does not make a losing strategy profitable.</p>
  <p style="margin-top:12px">Binance decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price, and {config['brand']} earns a referral commission, part of which it shares with you as the rebate.</p>
</div>
"""
    faqs41 = [
        ("What are Binance futures fees for a regular user?",
         f"Binance's fee-calculation page uses {pct(BN_MAKER)} maker and {pct(BN_TAKER)} taker for a regular (non-VIP) user on USDⓈ-M futures (checked 11 December 2026). Binance labels these example rates and keeps the live schedule on its fee-rate page, so the rate shown in your account is the one that applies. Paying fees in BNB takes {BN_BNB}% off."),
        ("How is the Binance futures fee calculated?",
         f"Commission fee = notional value × fee rate, charged on every executed order, so you pay when you open and again when you close. A ${bn_pos:,} position costs {usd_b(bn_m)} per maker fill and {usd_b(bn_t)} per taker fill at the regular rates. Funding is separate, by default every 8 hours at 00:00, 08:00 and 16:00 UTC."),
        ("Can I get a rebate on Binance futures fees?",
         f"Yes, for a new account opened through the {config['brand']} link. {rbn}% of the futures fees you pay is returned in USDT every Monday after you send your UID on Telegram, and it works alongside the BNB discount. Funding payments are between traders and are not rebated."),
    ]
    out.append(dict(
        slug="binance-futures-fees",
        venue=bn,
        title=f"Binance Futures Fees 2026: Maker, Taker, BNB Discount & {rbn}% Rebate | {config['brand']}",
        h1="Binance futures fees, <em>and how to pay less.</em>",
        crumb="Binance futures fees",
        desc=(f"Binance USDⓈ-M futures: {pct(BN_MAKER)} maker, {pct(BN_TAKER)} taker for regular users, {BN_BNB}% off in BNB. "
              f"Fee formula, a month of trades in dollars, funding rules and a {rbn}% rebate."),
        lede=("Binance's headline futures fees are simple. What you actually pay depends on order type, whether BNB covers the fee, "
              "how often funding hits and whether part of it comes back. We worked through each in dollars."),
        published="2026-12-11", modified="2026-12-11", checked="11 Dec 2026",
        keyword="binance futures fees",
        body=body41, faqs=faqs41, signup=bns,
        side_big=p3(net(BN_TAKER, rbn)), side_label=f"Binance taker you effectively pay after the {rbn}% rebate (standard {pct(BN_TAKER)})",
    ))
    # ---- BloFin futures fees (2026-12-12, 서이오) ---------------------------------------------
    # Verified 2026-12-12 on BloFin's own pages (read from outside Korea):
    #  BF_FEES  blofin.com/en/fees (no date shown): futures Regular 0.0200% maker / 0.0600% taker (<10M 30d futures vol AND
    #           <1M spot AND <50k assets); VIP1 0.0060/0.0500 (>=10M or >=1M spot or >=50k assets); VIP2 0.0040/0.0450 (25M/2M/500k);
    #           VIP3 0.0020/0.0425 (50M/4M/1M); VIP4 0.0010/0.0400 (200M/6M/2M); VIP5 0.0000/0.0350 (500M/8M/3M). Highest tier met
    #           applies; VIP levels updated daily 1:00 UTC; sub-accounts share the main account's rate.
    #  BF_CALC  FAQ "How are Futures Transaction Fees Calculated?" (dated 15 Jul 2026): fee = position notional x rate,
    #           notional = contract value x contracts x avg price; 0.001 BTC x 2,000 x 20,000 = 40,000 USDT x 0.06% = 24 USDT;
    #           leverage does not change the fee; charged on open and on close.
    #  BF_ACAD  Academy "BloFin fee structure" (05/26/2026): funding 3x/day 00:00, 08:00, 16:00 UTC+8, goes between traders not to
    #           BloFin, none if closed before settlement; example 0.01%; deposits free, withdrawal fee per asset/network.
    #  -> VENUES 0.02/0.06 matches the official schedule.
    bf = V["blofin"]
    BF_MAKER, BF_TAKER = 0.02, 0.06
    assert (bf["maker"], bf["taker"]) == (BF_MAKER, BF_TAKER), "BloFin fee in VENUES no longer matches the verified numbers"
    rbf = bf["rebate"]
    BF_FEES = "https://blofin.com/en/fees"
    BF_CALC = "https://blofin.com/en/support/FAQ/Futures-Trading/8205830348687-How-are-Futures-Transaction-Fees-Calculated"
    BF_ACAD = "https://blofin.com/en/academy/education/blofin-fee-structure/"
    bfs = link(bf, "guide-blofin-fees")
    def usd_f(x): return f"${x:,.2f}"
    def p4(x): return f"{x:.4f}".rstrip("0").rstrip(".") + "%"
    bf_pos, bf_n = 5000, 20
    bf_m, bf_t = bf_pos * BF_MAKER / 100, bf_pos * BF_TAKER / 100
    keep = 1 - rbf / 100
    rows_f = [("Market in, market out", bf_t * 2), ("Limit in, market out", bf_m + bf_t), ("Limit in, limit out", bf_m * 2)]
    tbl_f = "".join(
        f"<tr><td>{lbl}</td><td>{usd_f(rt)}</td><td>{usd_f(rt * bf_n)}</td><td><b>{usd_f(rt * bf_n * keep)}</b></td></tr>"
        for lbl, rt in rows_f)
    BF_VIP = [("Regular", 0.02, 0.06, "Below 10M futures, 1M spot and 50K assets"),
              ("VIP 1", 0.006, 0.05, "10M futures, or 1M spot, or 50K assets"),
              ("VIP 2", 0.004, 0.045, "25M futures, or 2M spot, or 500K assets"),
              ("VIP 3", 0.002, 0.0425, "50M futures, or 4M spot, or 1M assets"),
              ("VIP 4", 0.001, 0.04, "200M futures, or 6M spot, or 2M assets"),
              ("VIP 5", 0.0, 0.035, "500M futures, or 8M spot, or 3M assets")]
    tbl_vip = "".join(f"<tr><td>{n}</td><td>{p4(m)}</td><td>{p4(t)}</td><td>{q}</td></tr>" for n, m, t, q in BF_VIP)
    bf_vol = bf_pos * 2 * bf_n
    bf_fund = bf_pos * 0.01 / 100
    body42 = f"""
<h2>The short version</h2>
<p>BloFin's published fee schedule puts a regular account on its USDT perpetuals at <b>{pct(BF_MAKER)} for maker orders</b> and <b>{pct(BF_TAKER)} for taker orders</b>. Cheaper rates exist, but the first VIP tier starts at 10 million USDT of futures volume in 30 days, so most retail traders will pay the regular rate for as long as they trade there.</p>
<p>The lever that does not depend on volume is a rebate. On a BloFin account opened through {config['brand']}, <b>{rbf}% of the futures fees you pay</b> comes back in USDT every Monday. That brings an effective taker fee of {p4(net(BF_TAKER, rbf))} and an effective maker fee of {p4(net(BF_MAKER, rbf))}. For comparison, the taker rate on BloFin's top tier, VIP 5, is {p4(0.035)}.</p>
<p class="src">Sources: <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin Fee Schedule</a> and <a href="{BF_CALC}" target="_blank" rel="noopener">How are Futures Transaction Fees Calculated?</a> (dated 15 Jul 2026), both checked 12 Dec 2026. The rate shown on your own order panel is the one that applies.</p>

<h2>How BloFin calculates a futures fee</h2>
<p>BloFin's help centre gives the formula in two steps. First, <i>position notional = contract value × number of contracts × average execution price</i>. Then, <i>trading fee = position notional × fee rate</i>. The fee is charged when the position opens and again when it closes, and BloFin states plainly that leverage does not change it. A 25x position and an unlevered one of the same size pay exactly the same dollar fee, but the 25x trader pays it on a much smaller margin. If that sounds abstract, our guide to <a href="futures-fees-leverage.html">futures fees and leverage</a> shows what it does to a small account.</p>
<p>BloFin's own worked example: a market order for 2,000 contracts of a contract worth 0.001 BTC, filled at an average of 20,000 USDT. The notional is 0.001 × 2,000 × 20,000 = 40,000 USDT, and at the {pct(BF_TAKER)} taker rate the fee is 24 USDT. Had the same order rested on the book as a limit order and filled as maker, it would have cost 8 USDT. The exit is priced the same way, on the notional at the exit price.</p>
<p class="src">Source: <a href="{BF_CALC}" target="_blank" rel="noopener">How are Futures Transaction Fees Calculated?</a>, checked 12 Dec 2026.</p>

<h2>A month of trading in dollars</h2>
<p>Picture a trader who opens and closes a ${bf_pos:,} position {bf_n} times a month. At the regular rates, a maker fill costs {usd_f(bf_m)} and a taker fill costs {usd_f(bf_t)}. Here is the monthly bill for three order habits, before and after the {rbf}% rebate.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Per round trip</th><th>{bf_n} trips, standard</th><th>After {rbf}% back</th></tr></thead>
  <tbody>{tbl_f}</tbody>
</table></div>
<p class="src">Regular-tier maker {pct(BF_MAKER)} / taker {pct(BF_TAKER)} from the <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin Fee Schedule</a>, checked 12 Dec 2026. Funding left out. This is arithmetic on a hypothetical pattern, not a forecast of anyone's results.</p>
<p>Two things stand out. Switching both legs from market to limit orders cuts the standard bill by two thirds, because BloFin's taker rate is three times its maker rate. And the rebate applies to whatever fee you actually paid, which matters because stop-losses and liquidations usually fill as taker however careful you are with entries. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains what decides which side of the fee you land on.</p>

<h2>BloFin's VIP tiers, and who actually reaches them</h2>
<p>BloFin sets its tier from three measures: 30-day futures volume, 30-day spot volume and assets held, all in USDT. You qualify for a VIP tier by meeting any one of them, and if you meet different tiers on different measures, BloFin gives you the highest. Levels are refreshed daily at 01:00 UTC, and sub-accounts share the main account's rate.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Tier</th><th>Maker</th><th>Taker</th><th>To qualify (USDT, any one)</th></tr></thead>
  <tbody>{tbl_vip}</tbody>
</table></div>
<p class="src">Source: <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin Fee Schedule</a>, checked 12 Dec 2026. VIP 4 and VIP 5 list lower volume thresholds for non-API trading; see the page for those.</p>
<p>Put the trader above against that table. Twenty round trips of ${bf_pos:,} is about ${bf_vol:,} of futures volume a month, roughly a fiftieth of what VIP 1 asks. Reaching the tier through assets means holding 50,000 USDT on the exchange, which is its own kind of risk. For most people the regular rate is the real rate, and a rebate is the practical way to lower it.</p>

<h2>Funding on BloFin</h2>
<p>Perpetual contracts never expire, so longs and shorts pay each other a funding fee to keep the contract price near the spot price. BloFin's own fee article says funding settles three times a day, at 00:00, 08:00 and 16:00 UTC+8 (16:00, 00:00 and 08:00 UTC), and that the money passes between traders rather than going to BloFin. Hold no position at a settlement time and you neither pay nor receive anything.</p>
<p>The amount is the position's notional value times the funding rate. At a rate of 0.01%, the figure BloFin uses in its example, a ${bf_pos:,} position would pay or receive {usd_f(bf_fund)} per settlement. Real rates move with the market and can be much larger when positioning is one-sided. Because funding is not a trading fee, no rebate applies to it. Our <a href="how-funding-fees-work.html">funding fees guide</a> covers the mechanics.</p>
<p class="src">Source: <a href="{BF_ACAD}" target="_blank" rel="noopener">BloFin Academy: How much does it cost to trade on BloFin?</a> (26 May 2026), checked 12 Dec 2026.</p>

<h2>Other costs worth knowing</h2>
<ul>
  <li><b>Deposits and withdrawals.</b> BloFin says crypto deposits are free. Withdrawals carry a fee that depends on the asset and network, shown on the confirmation screen before you send.</li>
  <li><b>Spread and slippage.</b> These never appear on the fee schedule, but a market order in a thin book can cost more than the fee itself. Limit orders avoid both.</li>
</ul>
<p>To see where BloFin sits among the venues we list, use the <a href="../index.html#venues">exchange ranking</a> sorted by fee after rebate, or try your own numbers in the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>. <a href="lowest-futures-fees.html">Lowest crypto futures fees, ranked</a> puts the main exchanges side by side, and <a href="bitunix-futures-fees.html">Bitunix futures fees explained</a> covers another venue with the same {pct(BF_MAKER)} / {pct(BF_TAKER)} headline rates.</p>

<h2>How to sign up and claim the {rbf}% rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that BloFin serves your country</b><p>BloFin decides where it operates. Read its terms for your country of residence before you open an account.</p></div></li>
  <li><div><b>Open a new BloFin account through our link</b><p>Use the sign-up button on this page. The referral is already in the link, so there is no code to type. The rebate only works on an account created through the link, not on an existing one.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Use a strong, unique password, switch on two-factor authentication and complete any identity check BloFin asks for.</p></div></li>
  <li><div><b>Copy your UID</b><p>Open your BloFin profile. Your UID is the account number shown there.</p></div></li>
  <li><div><b>Send "BloFin + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm the account is linked within 24 hours. Never send your password, 2FA codes or API keys to anyone, including us.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>The rebate on the previous week's futures fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p style="margin-top:20px">Account details, availability notes and the full FAQ are on our <a href="../exchanges/blofin.html">BloFin referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Perpetual futures are leveraged and you can lose your entire margin quickly, sometimes in a single move. Higher leverage makes liquidation more likely. Start small, use stop-losses knowing they can slip, and only trade money you can afford to lose. A fee rebate lowers your trading costs; it does not make a losing strategy profitable.</p>
  <p style="margin-top:12px">BloFin decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price, and {config['brand']} earns a referral commission, part of which it shares with you as the rebate.</p>
</div>
"""
    faqs42 = [
        ("What are BloFin futures fees?",
         f"BloFin's fee schedule lists {pct(BF_MAKER)} maker and {pct(BF_TAKER)} taker for a regular account on its perpetual futures (checked 12 December 2026). VIP tiers go down to {p4(0.0)} maker and {p4(0.035)} taker, but VIP 1 starts at 10 million USDT of 30-day futures volume, 1 million of spot volume or 50,000 USDT in assets."),
        ("How is the BloFin futures fee calculated?",
         f"Trading fee = position notional × fee rate, where notional = contract value × number of contracts × average price. It is charged on opening and on closing, and leverage does not change it. A ${bf_pos:,} position costs {usd_f(bf_m)} per maker fill and {usd_f(bf_t)} per taker fill at the regular rates."),
        ("Can I get a rebate on BloFin trading fees?",
         f"Yes, on a new account opened through the {config['brand']} link. {rbf}% of the futures fees you pay comes back in USDT every Monday after you send your UID on Telegram, which puts the effective taker fee at {p4(net(BF_TAKER, rbf))}. Funding payments go between traders and are not rebated."),
    ]
    out.append(dict(
        slug="blofin-futures-fees",
        venue=bf,
        title=f"BloFin Fees 2026: Futures Maker, Taker, VIP Tiers & {rbf}% Rebate | {config['brand']}",
        h1="BloFin futures fees, <em>worked out in dollars.</em>",
        crumb="BloFin futures fees",
        desc=(f"BloFin perpetuals: {pct(BF_MAKER)} maker, {pct(BF_TAKER)} taker for regular accounts. Fee formula, VIP tiers, "
              f"a month of trades in dollars, funding times and a {rbf}% weekly rebate."),
        lede=("BloFin's futures fees are easy to state and easy to underestimate. We took its published schedule, "
              "ran a month of trades through it, and checked what the VIP tiers and a rebate really change."),
        published="2026-12-12", modified="2026-12-12", checked="12 Dec 2026",
        keyword="blofin fees",
        body=body42, faqs=faqs42, signup=bfs,
        side_big=p4(net(BF_TAKER, rbf)), side_label=f"BloFin taker you effectively pay after the {rbf}% rebate (standard {pct(BF_TAKER)})",
    ))
    # ---- Deepcoin futures fees (2026-12-12, 서이오) -------------------------------------------
    # Verified 2026-12-12 on Deepcoin's own pages:
    #  DC_CALC  helpcenter/article/114 "USDT contract trading fee calculation" (Update Time 2026-09-03): "Contract trading fee rate:
    #           taker 0.06%, maker 0.02%"; Fee = Contract Size x Contract Quantity x Fee Rate x Transaction Price; BTCUSDT size
    #           0.001 BTC; market buy 100 contracts at 18,000 -> 0.001*100*18000*0.06% = 1.08 USDT; order reserves the opening fee,
    #           remainder refunded after full fill; maker and taker fees are both positive (no maker rebate).
    #  DC_PRO   /ps/en/pro: PRO level by 30-day contract volume (fee table is script-rendered, no numbers read), KYC required,
    #           any one criterion sets the level for all pairs, window T-31 01:00 to T-1 01:00 UTC+8, updated 01:00 UTC+8 daily,
    #           application review usually within 3 business days.
    #  DC_SPOT  helpcenter/article/115 (Update Time 2026-04-06): spot 0.1% taker / 0.1% maker.
    #  DC_FUND  API docs "Get Funding Rate": settlement interval is set per pair (examples 28,800 s = 8 h and 14,400 s = 4 h).
    #  DC_PHISH helpcenter/article/111 (2026-04-06): avatar -> Security Settings -> Anti-Phishing Code (up to 20 digits/letters).
    #  -> VENUES corrected from 0.04/0.06 (CoinGecko) to the official 0.02/0.06 the same day.
    dc = V["deepcoin"]
    DC_MAKER, DC_TAKER = 0.02, 0.06
    assert (dc["maker"], dc["taker"]) == (DC_MAKER, DC_TAKER), "Deepcoin fee in VENUES no longer matches the verified numbers"
    rdc = dc["rebate"]
    DC_CALC = "https://www.deepcoin.com/ps/en/helpcenter/article/114"
    DC_PRO = "https://www.deepcoin.com/ps/en/pro"
    DC_SPOT = "https://www.deepcoin.com/ps/en/helpcenter/article/115"
    DC_FUND = "https://www.deepcoin.com/docs/DeepCoinTrade/fundingRate"
    DC_PHISH = "https://www.deepcoin.com/ps/en/helpcenter/article/111"
    dcs = link(dc, "guide-deepcoin-fees")
    def usd_d(x): return f"${x:,.2f}"
    def p4d(x): return f"{x:.4f}".rstrip("0").rstrip(".") + "%"
    dc_pos, dc_n = 5000, 20
    dc_m, dc_t = dc_pos * DC_MAKER / 100, dc_pos * DC_TAKER / 100
    keep_d = 1 - rdc / 100
    rows_d = [("Market in, market out", dc_t * 2), ("Limit in, market out", dc_m + dc_t), ("Limit in, limit out", dc_m * 2)]
    tbl_d = "".join(
        f"<tr><td>{lbl}</td><td>{usd_d(rt)}</td><td>{usd_d(rt * dc_n)}</td><td><b>{usd_d(rt * dc_n * keep_d)}</b></td></tr>"
        for lbl, rt in rows_d)
    ex_notional = 0.001 * 100 * 18000
    ex_t, ex_m = ex_notional * DC_TAKER / 100, ex_notional * DC_MAKER / 100
    assert round(ex_t, 2) == 1.08, "Deepcoin's own worked example no longer adds up"
    dc_vol = dc_pos * 2 * dc_n
    dc_save = (dc_t * 2 - dc_m * 2) * dc_n
    body43 = f"""
<h2>The short version</h2>
<p>Deepcoin's help centre lists one headline rate for its USDT-margined perpetual contracts: <b>{pct(DC_MAKER)} for maker orders</b> and <b>{pct(DC_TAKER)} for taker orders</b>. Both are charges. There is no negative maker fee, so even an order that adds liquidity to the book costs you something.</p>
<p>Lower rates exist through Deepcoin's PRO programme, but that requires identity verification and an application, and the level is set by your 30-day contract volume. For a typical retail account the headline rate is the rate. The part you can change on day one is the rebate: on a Deepcoin account opened through {config['brand']}, <b>{rdc}% of the futures fees you pay</b> comes back in USDT every Monday, which puts the effective taker fee at {p4d(net(DC_TAKER, rdc))} and the effective maker fee at {p4d(net(DC_MAKER, rdc))}.</p>
<p class="src">Source: <a href="{DC_CALC}" target="_blank" rel="noopener">Deepcoin Help Center: USDT contract trading fee calculation</a> (updated 3 Sep 2026), checked 12 Dec 2026. Some third-party review sites still quote a higher maker fee for Deepcoin; we go by the exchange's own page, and the rate on your order panel is the one that applies.</p>

<h2>How Deepcoin works out a futures fee</h2>
<p>Deepcoin quotes positions in contracts rather than coins, so its formula has four parts: <i>fee = contract size × number of contracts × fee rate × fill price</i>. Contract size is how much of the coin one contract represents. On BTCUSDT, Deepcoin puts it at 0.001 BTC.</p>
<p>The help centre's own example: a market order to buy 100 BTCUSDT contracts that fills at 18,000 USDT. That position is worth 0.001 × 100 × 18,000 = {ex_notional:,.0f} USDT, and at the {pct(DC_TAKER)} taker rate the fee is {ex_t:.2f} USDT. Had the same order rested on the book and filled as a maker, it would have cost {ex_m:.2f} USDT. The exit is charged the same way, on the value at the exit price.</p>
<p>One detail catches people out. When you place an order, Deepcoin sets aside the opening fee on top of your margin, and it reserves it at the taker rate. If the order fills as a maker, or fills at a better price, the unused part is released back to your available balance once the order has fully filled. So a margin calculation that leaves nothing spare can make an order fail even though the fee you finally pay is lower.</p>
<p>Leverage does not enter the formula. Deepcoin's margin rule divides the same position value by your leverage, so a 20x position uses a twentieth of the margin but pays the full fee on the full position. Our guide to <a href="futures-fees-leverage.html">futures fees and leverage</a> shows how quickly that eats into a small account.</p>
<p class="src">Source: <a href="{DC_CALC}" target="_blank" rel="noopener">USDT contract trading fee calculation</a>, checked 12 Dec 2026.</p>

<h2>A month of trading in dollars</h2>
<p>Take a trader who opens and closes a ${dc_pos:,} position {dc_n} times a month. At the headline rates, each maker fill costs {usd_d(dc_m)} and each taker fill costs {usd_d(dc_t)}. Here is the monthly bill for three order habits, before and after the {rdc}% rebate.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Per round trip</th><th>{dc_n} trips, standard</th><th>After {rdc}% back</th></tr></thead>
  <tbody>{tbl_d}</tbody>
</table></div>
<p class="src">Maker {pct(DC_MAKER)} / taker {pct(DC_TAKER)} from <a href="{DC_CALC}" target="_blank" rel="noopener">Deepcoin's fee article</a>, checked 12 Dec 2026. Funding left out. This is arithmetic on a hypothetical pattern, not a forecast of anyone's results.</p>
<p>Because Deepcoin's taker rate is three times its maker rate, order type is the biggest lever you control. Moving both legs from market to limit orders saves {usd_d(dc_save)} a month on this pattern before any rebate. In practice not every exit can be a limit order: stop-losses and liquidations usually fill as taker. The rebate is paid on whatever fee you actually paid, so it covers those fills too. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which side of the fee an order lands on.</p>

<h2>Deepcoin PRO: the volume route to lower fees</h2>
<p>Deepcoin's lower rates sit behind a programme it calls PRO. According to its PRO page:</p>
<ul>
  <li>Only verified (KYC) accounts can apply, and the application asks for supporting material such as a VIP-level screenshot from another exchange or proof of assets or volume. Review usually takes up to three business days.</li>
  <li>The level is based on 30-day contract trading volume, counted from 01:00 on day T-31 to 01:00 on day T-1 (UTC+8), and updated daily at 01:00 UTC+8. Once you meet a criterion, the level and its fee rates apply across all trading pairs.</li>
  <li>Deepcoin can adjust a PRO level if trading activity triggers its risk controls, and reserves the right to change fees and benefits.</li>
</ul>
<p>The PRO fee table itself loads inside the page and did not show any figures when we checked, so we have not printed tier rates here. Ask Deepcoin's PRO team for the current table if your volume is in that range. For scale, the trader above does about ${dc_vol:,} of contract volume a month. Programmes like this are usually aimed at much larger accounts, which is why a rebate tends to be the practical discount for everyone else.</p>
<p class="src">Source: <a href="{DC_PRO}" target="_blank" rel="noopener">Deepcoin PRO</a>, checked 12 Dec 2026.</p>

<h2>Funding on Deepcoin</h2>
<p>Perpetual contracts have no expiry date, so longs and shorts pay each other a periodic funding fee that keeps the contract price close to the spot price. The payment is the position's value times the funding rate at settlement. If you hold no position at that moment, you pay and receive nothing.</p>
<p>Deepcoin sets the funding interval pair by pair. Its API documentation shows both an eight-hour interval (28,800 seconds) and a four-hour one (14,400 seconds) in its examples, so check the countdown on the contract page of the pair you trade. A four-hour pair settles six times a day instead of three. At an illustrative rate of 0.01%, a ${dc_pos:,} position pays or receives {usd_d(dc_pos * 0.0001)} per settlement; real rates move with the market and can be far larger when positioning is lopsided. Funding is not a trading fee, so no rebate applies to it. Our <a href="how-funding-fees-work.html">funding fees guide</a> covers the mechanics.</p>
<p class="src">Source: <a href="{DC_FUND}" target="_blank" rel="noopener">Deepcoin API: Get Funding Rate</a>, checked 12 Dec 2026.</p>

<h2>Other costs worth knowing</h2>
<ul>
  <li><b>Spot trading.</b> Deepcoin's spot fee is a flat 0.1% for both maker and taker, charged in the asset you receive. Unfilled orders cost nothing (<a href="{DC_SPOT}" target="_blank" rel="noopener">source</a>, updated 6 Apr 2026). The rebate on this page applies to futures fees.</li>
  <li><b>Spread and slippage.</b> They never appear on a fee schedule, but a market order in a thin book can cost more than the fee itself, especially on smaller coins. Limit orders avoid both.</li>
</ul>
<p>Deepcoin's {pct(DC_MAKER)} / {pct(DC_TAKER)} headline matches <a href="blofin-futures-fees.html">BloFin</a> and <a href="bitunix-futures-fees.html">Bitunix</a>. To see where it sits among every venue we list, sort the <a href="../index.html#venues">exchange ranking</a> by fee after rebate, read <a href="lowest-futures-fees.html">lowest crypto futures fees, ranked</a>, or run your own numbers through the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the {rdc}% rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that Deepcoin serves your country</b><p>Deepcoin decides where it operates. Read its terms for your country of residence before you open an account.</p></div></li>
  <li><div><b>Open a new Deepcoin account through our link</b><p>Use the sign-up button on this page. The referral is built into the link, so there is no code to type. The rebate only works on an account created through the link, not on one you already have.</p></div></li>
  <li><div><b>Secure the account</b><p>Use a strong, unique password and two-factor authentication. Deepcoin also lets you set an anti-phishing code under avatar → Security Settings; every genuine Deepcoin email then carries it (<a href="{DC_PHISH}" target="_blank" rel="noopener">how to set it</a>). Complete identity verification if Deepcoin asks for it.</p></div></li>
  <li><div><b>Copy your UID</b><p>Your UID is your Deepcoin account number. Deepcoin's help centre explains where to find it under Account Settings, in the article "How to view my UID / invitation link".</p></div></li>
  <li><div><b>Send "Deepcoin + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm the account is linked within 24 hours. Never send your password, 2FA codes or API keys to anyone, including us.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>The rebate on the previous week's futures fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p style="margin-top:20px">Account details, availability notes and the full FAQ are on our <a href="../exchanges/deepcoin.html">Deepcoin referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Perpetual futures are leveraged and you can lose your entire margin quickly, sometimes in a single move. Higher leverage makes liquidation more likely. Start small, use stop-losses knowing they can slip, and only trade money you can afford to lose. A fee rebate lowers your trading costs; it does not make a losing strategy profitable.</p>
  <p style="margin-top:12px">Deepcoin decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price, and {config['brand']} earns a referral commission, part of which it shares with you as the rebate.</p>
</div>
"""
    faqs43 = [
        ("What are Deepcoin futures fees?",
         f"Deepcoin's help centre lists {pct(DC_MAKER)} maker and {pct(DC_TAKER)} taker for its USDT-margined perpetual contracts (page updated 3 September 2026, checked 12 December 2026). Both are charges; there is no negative maker fee. Lower rates are available through Deepcoin PRO, which requires KYC and is based on 30-day contract volume."),
        ("How is the Deepcoin futures fee calculated?",
         f"Fee = contract size × number of contracts × fee rate × fill price. Deepcoin's own example: 100 BTCUSDT contracts of 0.001 BTC filled at 18,000 USDT cost {ex_t:.2f} USDT as a taker. Leverage does not change the fee, and it is charged on both the opening and the closing trade."),
        ("Can I get a rebate on Deepcoin trading fees?",
         f"Yes, on a new account opened through the {config['brand']} link. {rdc}% of the futures fees you pay comes back in USDT every Monday after you send your UID on Telegram, which puts the effective taker fee at {p4d(net(DC_TAKER, rdc))}. Funding payments pass between traders and are not rebated."),
    ]
    out.append(dict(
        slug="deepcoin-futures-fees",
        venue=dc,
        title=f"Deepcoin Fees 2026: Futures Maker, Taker, Funding & {rdc}% Rebate | {config['brand']}",
        h1="Deepcoin futures fees, <em>worked out in dollars.</em>",
        crumb="Deepcoin futures fees",
        desc=(f"Deepcoin USDT perpetuals: {pct(DC_MAKER)} maker, {pct(DC_TAKER)} taker. The fee formula with Deepcoin's own example, "
              f"a month of trades in dollars, PRO tiers, funding and a {rdc}% weekly rebate."),
        lede=("Deepcoin's futures fee is quoted in contracts, reserved at the taker rate and charged on both legs. "
              "We took its own fee article, ran a month of trades through it and checked what a rebate changes."),
        published="2026-12-12", modified="2026-12-12", checked="12 Dec 2026",
        keyword="deepcoin fees",
        body=body43, faqs=faqs43, signup=dcs,
        side_big=p4d(net(DC_TAKER, rdc)), side_label=f"Deepcoin taker you effectively pay after the {rdc}% rebate (standard {pct(DC_TAKER)})",
    ))
    # ---- BloFin sign-up (2026-12-13, 서이오) ------------------------------------------------
    # Verified 2026-12-13 on BloFin's own pages:
    #  BS_ACAD  Academy "How to Create a BloFin Account: Sign Up in a Few Minutes" (dated 11/12/2026): web "Sign up" top right,
    #           Email or Phone Number tab (country code first for phone); password 8-32 chars mixing numbers, letters, symbols,
    #           upper/lower case; "Referral code (optional)" expands on web form, app "add a referral code if you have one";
    #           tick Terms of service / Privacy Policy / Risk Disclosure; 6-digit code, "works for five minutes", 30-second resend
    #           countdown, SMS "wait 15 minutes"; Continue with Google / Apple; app "Sign up/Log in" -> "Create an account" -> Confirm.
    #           Referral can be added later "only if your account doesn't already have an inviter" (Account & Security > My Referrer).
    #           Security: avatar -> "Account & Security", level "1 out of 4"; phone or Google Authenticator; anti-phishing code.
    #           UID "sits under your username" (web, Account & Security); app: tap the BloFin logo on the home screen.
    #           One account per person under Terms of Use; restricted locations incl. the United States; 18+.
    #           Welcome rewards "up to 5,000 USDT" + 14-day Futures Bonus challenge, bonuses are margin not cash -> mentioned
    #           only as "BloFin advertises", with terms.
    #  BS_KYC   FAQ "How to Complete Identity Verification on BloFin?" (March 6, 2026): avatar -> Identification -> Verify Now;
    #           ID card, Passport, Residence permit, Driver's license + selfie; Lv0 Basic 20,000 USDT/24h withdrawal,
    #           Lv1 1,000,000, Lv2 (address proof) 2,000,000; futures and leverage "No limit" at every level; no review time stated.
    #  Fees: reuse BF_MAKER/BF_TAKER (blofin.com/en/fees, checked 12 Dec 2026).
    BS_ACAD = "https://blofin.com/en/academy/guides/blofin-account/create-a-blofin-account"
    BS_KYC = "https://blofin.com/en/support/FAQ/Account-Functions/8178099418127-How-to-Complete-Identity-Verification-on-BloFin"
    BS_KYC_LV = [("Basic (Lv 0)", "None beyond sign-up", 20_000), ("Personal information (Lv 1)", "ID document + selfie", 1_000_000),
                 ("Address proof (Lv 2)", "Proof of address", 2_000_000)]
    tbl_kyc = "".join(f"<tr><td>{n}</td><td>{d}</td><td>{w:,} USDT</td></tr>" for n, d, w in BS_KYC_LV)
    sign44 = link(bf, "guide-blofin-signup")
    pos44, n44 = 5000, 20
    rt44 = pos44 * BF_TAKER / 100 * 2
    mix44 = pos44 * (BF_MAKER + BF_TAKER) / 100
    mo44, momix44 = rt44 * n44, mix44 * n44
    body44 = f"""
<h2>The short version</h2>
<p>A BloFin account takes about as long as it takes to find your phone: choose email or phone number, set a password, type the six-digit code BloFin sends you, and you are in. Google and Apple sign-in work too. What deserves more care than the form is the order of things around it. The referral, identity check and two-factor security all have a right moment, and getting the referral wrong is the one mistake that is hard to undo.</p>
<p>This guide follows BloFin's own help pages step by step, then shows what {rbf}% of your futures fees back is worth in dollars on a standard account.</p>
<p class="src">Sources: BloFin Academy, <a href="{BS_ACAD}" target="_blank" rel="noopener">How to Create a BloFin Account</a> (page dated 11/12/2026), and BloFin FAQ, <a href="{BS_KYC}" target="_blank" rel="noopener">How to Complete Identity Verification on BloFin</a> (dated 6 Mar 2026), both read 13 Dec 2026. Labels can change after an app update.</p>

<h2>Before you start</h2>
<ul>
  <li><b>Check that BloFin serves you.</b> BloFin's terms bar people who live in restricted locations, and its site names the United States as one of them. You must be at least 18. {config['brand']} is not for residents of the Republic of Korea or the United States either.</li>
  <li><b>One person, one account.</b> BloFin's guide says its Terms of Use allow each person to keep one account at a time, and a second sign-up with another email breaks them. If you need separate pots for different strategies, BloFin offers sub-accounts inside the main account instead.</li>
  <li><b>Have an ID nearby.</b> You can register without one, but you will want it for the higher withdrawal limits covered in step 3.</li>
</ul>

<h2>Step 1: register on the website or app</h2>
<p>Open our <a href="{sign44}" target="_blank" rel="sponsored nofollow noopener">BloFin sign-up link</a> on the device you plan to use. The referral travels with the link, so there is nothing to copy or type.</p>
<ol class="gd-steps">
  <li><div><b>Click Sign up</b><p>On the website it sits at the top right of the homepage. In the app, tap <b>Sign up/Log in</b> to reach the "Create an account" page.</p></div></li>
  <li><div><b>Pick Email or Phone Number</b><p>For a phone number, choose your country code first. Or use "Continue with Google" or "Continue with Apple" below the form.</p></div></li>
  <li><div><b>Set a password</b><p>BloFin asks for 8 to 32 characters that mix numbers, letters, symbols and upper and lower case. Use one you do not use anywhere else.</p></div></li>
  <li><div><b>Leave the referral field as the link filled it</b><p>The web form has an expandable "Referral code (optional)" line. Opened through our link, the referral is already attached, so you do not need to touch it.</p></div></li>
  <li><div><b>Accept the terms and enter the code</b><p>Tick the box for BloFin's Terms of Service, Privacy Policy and Risk Disclosure Statement, press Sign up, then type the six-digit code. BloFin says the code works for five minutes; a resend button unlocks after 30 seconds. If an SMS does not arrive, BloFin suggests waiting 15 minutes before trying again.</p></div></li>
</ol>

<h2>Can you add a referral after signing up?</h2>
<p>BloFin is more flexible here than most exchanges. Its guide says a referral code can still be added after registration, but only if the account does not already have an inviter, and points to <b>Account &amp; Security → My Referrer</b> to check. Two practical points follow. If you signed up through someone else's link, that inviter is fixed. And if you are unsure whether your existing account is eligible, message us on Telegram before you trade on it, so we can confirm whether it will show up in our BloFin partner report. A new account opened through our link is the case we can confirm with certainty.</p>

<h2>Step 2: secure the account before you deposit</h2>
<p>Hover over the avatar at the top right and open <b>Account &amp; Security</b>. A new account starts at security level 1 out of 4, which tells you there is work left. BloFin's guide names two settings to add:</p>
<ul>
  <li><b>Two-factor authentication</b> by phone number or Google Authenticator. An authenticator app is the stronger choice, since it does not depend on your mobile carrier. Keep its backup key offline.</li>
  <li><b>An anti-phishing code</b>, a short phrase of your own that BloFin prints in every genuine email it sends. A message claiming to be BloFin without it is not from BloFin.</li>
</ul>

<h2>Step 3: verify your identity (and what changes if you don't)</h2>
<p>From the avatar menu choose <b>Identification</b>, then <b>Verify Now</b> under personal information verification. BloFin accepts four document types: ID card, passport, residence permit and driver's license. You select the issuing country, photograph the document and finish with a selfie. BloFin's app says the form takes about two minutes; the FAQ does not give a review time.</p>
<p>What makes BloFin's FAQ useful is its level table. Futures trading and maximum leverage are listed as "No limit" at every level, including the default one. What verification changes is how much you can withdraw in 24 hours:</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Level</th><th>What you provide</th><th>24h withdrawal limit</th></tr></thead>
  <tbody>{tbl_kyc}</tbody>
</table></div>
<p class="src">Source: <a href="{BS_KYC}" target="_blank" rel="noopener">How to Complete Identity Verification on BloFin</a>, read 13 Dec 2026. BloFin's account guide adds that KYC is needed for full withdrawal limits and "certain features", so check your own account page for what applies to you.</p>
<p>Our advice is to verify before you deposit anything meaningful. Discovering a withdrawal limit on the day you want your money out is the worst time to start an identity check.</p>

<h2>Step 4: find your UID</h2>
<p>On the website, open <b>Account &amp; Security</b> from the avatar menu; BloFin's guide says the UID sits under your username (new usernames start with "Blofin_"). In the app, tap the BloFin logo on the home screen. The UID is an account number. It lets us match your account in our partner report, but it cannot be used to log in or move funds. Screens and the My Referrer check are in <a href="blofin-uid.html">how to find your BloFin UID</a>.</p>

<h2>Step 5: register the UID for your rebate</h2>
<p>Send "BloFin + your UID" to <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a> on Telegram. We confirm the account is linked within 24 hours. After that, {rbf}% of the futures trading fees you pay on BloFin comes back in USDT every Monday. The minimum payout is 10 USDT; smaller amounts roll into the next week. Never send a password, 2FA code, backup key or API key to anyone, including us.</p>

<h2>What {rbf}% back is worth</h2>
<p>BloFin's fee schedule lists {pct(BF_MAKER)} maker and {pct(BF_TAKER)} taker on perpetual futures for a regular account, charged on the full position value each time an order fills. Here is a ${pos44:,} position opened and closed {n44} times in a month:</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Per month</th><th>Market in, market out</th><th>Limit in, market out</th></tr></thead>
  <tbody>
    <tr><td>Fee per round trip</td><td>{usd_f(rt44)}</td><td>{usd_f(mix44)}</td></tr>
    <tr><td>Fees paid to BloFin ({n44} round trips)</td><td>{usd_f(mo44)}</td><td>{usd_f(momix44)}</td></tr>
    <tr><td>{config['brand']} rebate ({rbf}%)</td><td>+{usd_f(mo44 * rbf / 100)}</td><td>+{usd_f(momix44 * rbf / 100)}</td></tr>
    <tr class="tot"><td>Net trading cost</td><td>{usd_f(mo44 * keep)}</td><td>{usd_f(momix44 * keep)}</td></tr>
  </tbody>
</table></div>
<p class="src">Regular-tier rates from <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin's fee schedule</a>, checked 12 Dec 2026. Funding, slippage and VIP discounts are not included. This is arithmetic on costs, not a forecast of anyone's trading.</p>
<p>In rate terms the rebate takes the taker fee you effectively pay from {pct(BF_TAKER)} to <b>{p4(net(BF_TAKER, rbf))}</b>. Our <a href="blofin-futures-fees.html">BloFin futures fees guide</a> covers the VIP tiers, the fee formula and funding times, and the <a href="lowest-futures-fees.html">lowest futures fees ranking</a> puts BloFin next to the other exchanges we list.</p>
<p>BloFin also advertises welcome rewards for new users, including futures bonuses tied to deposit and trading tasks in the first days after sign-up. Its guide is clear that futures bonuses work as trading margin, not withdrawable cash, and its own terms apply. Treat them as a separate promotion from BloFin; our rebate is paid in USDT on the fees you actually pay.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Perpetual futures are leveraged, and BloFin lets even an unverified account use high leverage. That makes it easy to lose your whole margin in one move. Start small, keep leverage low and only trade money you can afford to lose. A fee rebate lowers your costs; it does not make a losing strategy profitable, and it is not income.</p>
  <p style="margin-top:12px">BloFin decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from BloFin and shares part of it with you as the rebate.</p>
</div>
"""
    faqs44 = [
        ("Do I need a referral code to sign up on BloFin?",
         f"No. BloFin's sign-up form marks the referral code as optional. But the {config['brand']} rebate needs the account to sit under our referral, so register through our link; the referral is carried by the link and there is nothing to type. Then send your UID on Telegram."),
        ("Can I add a referral code to an existing BloFin account?",
         "BloFin's guide says a referral can be added after registration only if the account does not already have an inviter, and you can check under Account & Security > My Referrer. If your account already has an inviter, it cannot be changed. Message us before trading if you are unsure whether your account qualifies."),
        ("Is KYC required on BloFin?",
         "Not to register or to trade futures: BloFin's verification FAQ lists futures trading and leverage as unlimited at the default Basic level. Verification raises the 24-hour withdrawal limit from 20,000 USDT (Basic) to 1,000,000 USDT (ID and selfie) and 2,000,000 USDT (proof of address), and BloFin says some features need it."),
    ]
    out.append(dict(
        slug="blofin-sign-up",
        venue=bf,
        title=f"BloFin Sign Up 2026: Register, Verify (KYC) and Get {rbf}% of Your Fees Back | {config['brand']}",
        h1="Signing up on BloFin, <em>with the referral in the right place.</em>",
        crumb="BloFin sign-up guide",
        desc=(f"How to sign up on BloFin by email, phone, Google or Apple, add 2FA, verify your ID, find your UID and get "
              f"{rbf}% of your futures fees back weekly. Steps and KYC limits from BloFin's own pages."),
        lede=("One form, one six-digit code, then three settings that each have a right moment. Here is every step as BloFin describes it, "
              "what verification really changes, and when a referral can still be added."),
        published="2026-12-13", modified="2026-12-13", checked="13 Dec 2026 (sign-up steps) · 12 Dec 2026 (fees)",
        keyword="blofin sign up",
        body=body44, faqs=faqs44, signup=sign44,
        side_big=p4(net(BF_TAKER, rbf)), side_label=f"BloFin taker you effectively pay after the {rbf}% rebate (standard {pct(BF_TAKER)})",
    ))
    # ---- BloFin vs Bitget futures fees (2026-12-13, 서이오) ------------------------------------------
    # Target query: "blofin vs bitget" / "bitget vs blofin" (12/13 SERP: iseoptions, airdropalert, cryptofeediscount, cryptowinrate,
    #  madeonsol, sourceforge, bitdegree stubs — none doing the dollar maths after rebates).
    # No new numbers. 12/13 re-read of both official pages was blocked (fetch permission), so each fact keeps its check date:
    #  BloFin (blofin.com/en/fees, BF_CALC, BF_ACAD checked 12 Dec 2026): Regular 0.02/0.06, VIP1 0.006/0.05 at 10M futures OR 1M
    #   spot OR 50K assets, fee = notional x rate, leverage does not change it, funding 00/08/16 UTC+8, deposits free.
    #   UID under username in Account & Security (BS_ACAD, checked 13 Dec 2026).
    #  Bitget (FAQ 12560603892734, updated 20 Aug 2026, checked 23 Nov 2026): standard futures 0.02/0.06, spot 0.1/0.1,
    #   VIP by volume/assets/BGB, funding every 8 hours; UID steps (12560603808647, checked 19/23 Nov 2026).
    #  Bitget VIP rates and both liquidation rules not verified -> not stated.
    xf45, xg45 = V["blofin"], V["bitget"]
    assert (xf45["maker"], xf45["taker"]) == (BF_MAKER, BF_TAKER), "BloFin fee in VENUES no longer matches the verified numbers"
    assert (xg45["maker"], xg45["taker"]) == (MAKER, TAKER) == (0.02, 0.06), "Bitget fee in VENUES no longer matches the verified numbers"
    rf45, rg45 = xf45["rebate"], xg45["rebate"]
    assert rf45 > rg45, "rebate order changed: rewrite the prose (BloFin assumed higher)"
    BG45_FAQ = "https://www.bitget.com/support/articles/12560603892734"
    BG45_UID = "https://www.bitget.com/support/articles/12560603808647"
    sign45f, sign45g = link(xf45, "guide-blofin-vs-bitget"), link(xg45, "guide-blofin-vs-bitget")
    def s45(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos45, n45 = 5000, 20
    fn_m, fn_t = net(BF_MAKER, rf45), net(BF_TAKER, rf45)
    gn_m, gn_t = net(MAKER, rg45), net(TAKER, rg45)
    rows45, diff45 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        lst = pos45 * (BF_MAKER * k + BF_TAKER * (2 - k)) / 100 * n45
        f_, g_ = lst * (1 - rf45 / 100), lst * (1 - rg45 / 100)
        diff45.append(g_ - f_)
        rows45 += f"<tr><td>{h}</td><td>{s45(lst)}</td><td>{s45(g_)}</td><td><b>{s45(f_)}</b></td><td>{s45(g_ - f_)}</td></tr>"
    yr45 = diff45[1] * 12
    vol45 = pos45 * 2 * n45
    body45 = f"""
<h2>The short version</h2>
<p>On paper, BloFin and Bitget charge exactly the same for perpetual futures. A regular BloFin account and a standard Bitget account both pay <b>{pct(MAKER)} for maker orders and {pct(TAKER)} for taker orders</b> on USDT-margined perpetuals. Both work the fee out on the full position value, both charge it on the way in and on the way out, and on both the taker rate is three times the maker rate. If you compare the two on their published fee pages alone, there is nothing to choose between them.</p>
<p>The difference shows up after a rebate. Through {config['brand']}, {rf45}% of your BloFin futures fees and {rg45}% of your Bitget futures fees come back in USDT every Monday. That puts the taker rate you effectively pay at <b>{p4(fn_t)} on BloFin</b> against <b>{p4(gn_t)} on Bitget</b>, and the maker rate at {p4(fn_m)} against {p4(gn_m)}. Same list price, so the larger rebate wins on every fill.</p>
<p class="src">Sources: <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin Fee Schedule</a> (checked 12 Dec 2026) and <a href="{BG45_FAQ}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a> (updated 20 Aug 2026, checked 23 Nov 2026). We could not re-open either page on 13 Dec 2026, so each figure carries the date we actually read it. The rate in your own logged-in order panel always takes precedence.</p>

<h2>Fees side by side</h2>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>BloFin (Regular)</td><td>{pct(BF_MAKER)}</td><td>{pct(BF_TAKER)}</td><td>{rf45}%</td><td>{p4(fn_m)}</td><td>{p4(fn_t)}</td></tr>
    <tr><td>Bitget (standard)</td><td>{pct(MAKER)}</td><td>{pct(TAKER)}</td><td>{rg45}%</td><td>{p4(gn_m)}</td><td>{p4(gn_t)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for new accounts opened through our links.</p>
<p>The fee basis is the same on both venues. BloFin's help centre writes it as <i>position notional × fee rate</i>, where notional is contract value × number of contracts × average fill price, and states that leverage does not change the fee. Bitget's fee guide puts it as order value × fee rate. In practice that means a {s45(250)} margin at 20x is a {s45(pos45)} position, and every fill is charged on {s45(pos45)}: {s45(pos45 * TAKER / 100)} for a taker fill and {s45(pos45 * MAKER / 100)} for a maker fill, on either exchange, before any rebate. Our guide to <a href="futures-fees-leverage.html">futures fees and leverage</a> shows what that does to a small account.</p>
<p class="src">Fee basis: <a href="{BF_CALC}" target="_blank" rel="noopener">BloFin: How are Futures Transaction Fees Calculated?</a> (dated 15 Jul 2026, checked 12 Dec 2026).</p>

<h2>One month of trading on each</h2>
<p>A gap of {p4(gn_t - fn_t)} per taker fill is hard to feel, so here is a month. Take a trader who opens and closes a {s45(pos45)} position {n45} times, roughly once every working day. That is {s45(vol45)} of futures volume, far below where either exchange starts handing out VIP rates, so both accounts stay at their entry rates.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>List price (both)</th><th>Bitget after {rg45}%</th><th>BloFin after {rf45}%</th><th>BloFin saves</th></tr></thead>
  <tbody>{rows45}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, VIP or token discounts and promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>The middle row is how most people actually trade: a resting limit order to get in, then a market order or a triggered stop to get out. On that habit BloFin works out {s45(diff45[1])} a month cheaper, or about {s45(yr45)} over a year, purely because of the rebate share. Notice, though, that the gap between the top and bottom rows on either exchange is bigger than the gap between the exchanges. Moving from market orders to limit orders saves more than moving venue. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders land on which side of the fee, including when a limit order still fills as taker.</p>

<h2>VIP tiers: where the two schedules part ways</h2>
<p>BloFin publishes its whole ladder. The first step, VIP 1, cuts the rate to {p4(0.006)} maker and {p4(0.05)} taker, and you reach it with any one of 10 million USDT of 30-day futures volume, 1 million USDT of spot volume or 50,000 USDT held on the exchange. Levels refresh daily at 01:00 UTC. For the trader above that is roughly fifty times their monthly volume, and the asset route means parking 50,000 USDT on a single exchange, which is a risk of its own. It is also worth seeing that the rebated Regular taker rate, {p4(fn_t)}, is already lower than BloFin's VIP 1 taker rate.</p>
<p>Bitget says its VIP levels depend on trading volume, assets or holdings of its BGB token, and that holding BGB can bring further discounts. We have not quoted a Bitget VIP rate here because we did not read a current futures tier table on Bitget's own pages. If you already trade at VIP size, compare your actual tier on each exchange rather than the entry rates in this guide.</p>
<p class="src">BloFin tiers from the <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin Fee Schedule</a> (checked 12 Dec 2026). Bitget VIP basis from the <a href="{BG45_FAQ}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a> (checked 23 Nov 2026).</p>

<h2>Funding is separate on both</h2>
<p>Perpetuals also carry funding, a payment between long and short holders that keeps the contract price near spot. It is your position value times the live funding rate, and it passes from trader to trader rather than to the exchange, so no rebate applies to it on either venue. BloFin settles at 00:00, 08:00 and 16:00 UTC+8 (16:00, 00:00 and 08:00 UTC). Bitget's FAQ says funding is exchanged every eight hours. At an illustrative rate of 0.01%, a {s45(pos45)} position pays or receives {s45(pos45 * 0.0001)} per settlement; real rates can be far larger when the market leans one way. For a position held over several days, the live rate on the contract page can matter more than the fee gap above. The <a href="how-funding-fees-work.html">funding fees guide</a> covers the mechanics. Liquidation is charged separately, and the rules differ a lot: see <a href="crypto-liquidation-fees.html">crypto liquidation fees on eight exchanges</a>.</p>
<p class="src">Funding: <a href="{BF_ACAD}" target="_blank" rel="noopener">BloFin Academy: BloFin fee structure</a> (26 May 2026, checked 12 Dec 2026) and the <a href="{BG45_FAQ}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a> (checked 23 Nov 2026).</p>

<h2>So which one?</h2>
<p>On fees alone, BloFin. With identical list prices and a {rf45}% against {rg45}% rebate, it costs less on every maker fill and every taker fill: {s45(pos45 * (gn_t - fn_t) / 100)} less per {s45(pos45)} taker fill.</p>
<p>Fees are not the whole decision. Bitget has a larger product range, including copy trading and <a href="bitget-stock-perps-fees.html">stock perpetuals</a>, and some traders will value that over a few dollars a month. Check that the exchange serves your country, lists the contracts you trade and supports the order types you rely on. If you already have an account you are happy with, remember a rebate only works on a new account opened through a referral link. For each venue in depth, read the <a href="blofin-futures-fees.html">BloFin futures fees guide</a> and the <a href="bitget-futures-fees.html">Bitget futures fees guide</a>, or see <a href="bitget-vs-bitunix-futures-fees.html">Bitget vs Bitunix</a>, which shares the same {pct(TAKER)} headline taker rate. To compare every venue we list, use the <a href="../index.html#venues">exchange ranking</a> or put your own numbers into the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that the exchange serves your country</b><p>BloFin and Bitget each decide where they operate. Read their terms for your country of residence first.</p></div></li>
  <li><div><b>Open a new account through our link</b><p><a href="{sign45f}" target="_blank" rel="sponsored nofollow noopener">Sign up to BloFin ({rf45}% back)</a> or <a href="{sign45g}" target="_blank" rel="sponsored nofollow noopener">sign up to Bitget ({rg45}% back)</a>. The referral is carried by the link, so there is nothing to type. It only works for a new account, not one you already have. Step-by-step help: <a href="blofin-sign-up.html">BloFin sign-up guide</a> · <a href="bitget-sign-up.html">Bitget sign-up guide</a>.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>BloFin website: open Account &amp; Security from the avatar menu; the UID sits under your username. BloFin app: tap the BloFin logo on the home screen. Bitget website: hover over the profile icon at the top right and click the UID to copy it. Bitget app: tap the profile icon at the top left of the Home page, then Profile.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "BloFin + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">UID steps from <a href="{BS_ACAD}" target="_blank" rel="noopener">BloFin Academy: How to create a BloFin account</a> (checked 13 Dec 2026) and <a href="{BG45_UID}" target="_blank" rel="noopener">Bitget: How to check your Bitget account UID</a> (checked 23 Nov 2026). More: <a href="../exchanges/blofin.html">BloFin referral page</a> · <a href="../exchanges/bitget.html">Bitget referral page</a> · <a href="bitget-uid.html">How to find your Bitget UID</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">BloFin and Bitget each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs45 = [
        ("Is BloFin or Bitget cheaper for futures trading?",
         f"At list price they are the same: {pct(MAKER)} maker and {pct(TAKER)} taker on a regular BloFin account and a standard Bitget account. After {config['brand']}'s rebates ({rf45}% on BloFin, {rg45}% on Bitget), the effective taker rate is {p4(fn_t)} on BloFin and {p4(gn_t)} on Bitget, and maker is {p4(fn_m)} against {p4(gn_m)}. Rates from each exchange's own fee pages, checked 23 November and 12 December 2026."),
        ("Does leverage change the fee on BloFin or Bitget?",
         "Not the rate. Both charge the fee on the full position value, so more leverage on the same margin means a bigger position and a bigger fee in dollars. BloFin's help centre states that leverage does not change the fee for a given position."),
        ("Does the rebate cover funding fees on BloFin or Bitget?",
         "No. Funding passes between long and short holders, three times a day on BloFin and every 8 hours on Bitget, and it is not a fee paid to the exchange. Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="blofin-vs-bitget-futures-fees",
        venue=xf45,
        title=f"BloFin vs Bitget Futures Fees 2026: Same List Price, Different Real Cost | {config['brand']}",
        h1="BloFin vs Bitget: <em>the same price tag, a different bill.</em>",
        crumb="BloFin vs Bitget fees",
        desc=(f"BloFin vs Bitget futures fees: both {pct(MAKER)} maker / {pct(TAKER)} taker. A month of trades in dollars, VIP tiers, "
              f"funding, and the rate you pay after {rf45}% / {rg45}% rebates."),
        lede=(f"Both exchanges charge {pct(MAKER)} to make and {pct(TAKER)} to take. With a {rf45}% rebate on BloFin and {rg45}% on Bitget, "
              "one of them ends up cheaper on every fill. Here is the gap per trade and per month."),
        published="2026-12-13", modified="2026-12-13", checked="23 Nov – 12 Dec 2026",
        keyword="blofin vs bitget",
        body=body45, faqs=faqs45, signup=sign45f,
        side_big=p4(fn_t), side_label=f"BloFin taker you effectively pay after the {rf45}% rebate (Bitget: {p4(gn_t)})",
    ))
    # ---- Binance vs OKX futures fees (2026-12-14, 서이오) ---------------------------------------------
    # Target query: "binance vs okx fees" / "okx vs binance futures fees" (12/14 SERP: OKX Learn "crypto futures fees compared"
    #  in a dozen locales + cryptoslate overview; no page doing the dollar maths after a rebate).
    # No new numbers. 12/14 re-read of the official pages was blocked (fetch permission), so each fact keeps its check date:
    #  Binance (BN_FEES updated 2026-05-01, BN_WHAT 2026-01-05, BN_FUND 2026-03-06, all checked 11 Dec 2026): Regular User example
    #   0.02/0.05, BNB -10% on standard USDS-M fees (BNB in the USDS-M futures wallet), commission = notional x rate on every fill,
    #   funding default 8h 00/08/16 UTC (some 4h), cap/floor -> 1h since 2025-05-02, back to 4h after 16 calm cycles since 2026-01-02,
    #   interest 0.01%/8h, no Binance fee on funding; insurance clearance fee on liquidation. Live tier table unread.
    #  OKX (OKX_CALC updated 2026-08-26, OKX_RULES_US 2026-09-09, OKX_VIPN 2026-03-24, OKX_FUND 2026-10-28, read 1 Dec 2026):
    #   Lv1 0.02/0.05, fee = contract value x contracts x price x rate, liquidation charged at taker rate, VIP by assets OR 30-day
    #   volume (best applies), Regular volume trigger < 5,000,000 USD, funding default 8h 00/08/16 UTC (1/2/4h possible), interest
    #   0.01%, no service fee. UID steps OKX_UID (checked 20 Nov 2026). OKB discounts and VIP rates not verified -> not stated.
    xb46, xo46 = V["binance"], V["okx"]
    assert (xb46["maker"], xb46["taker"]) == (BN_MAKER, BN_TAKER) == (O_MAKER, O_TAKER), "Binance/OKX fee in VENUES no longer matches the verified numbers"
    rb46, ro46 = xb46["rebate"], xo46["rebate"]
    assert rb46 > ro46, "rebate order changed: rewrite the prose (Binance assumed higher)"
    sign46b, sign46o = link(xb46, "guide-binance-vs-okx"), link(xo46, "guide-binance-vs-okx")
    def s46(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p46(x): return f"{x:.4f}".rstrip("0").rstrip(".") + "%"
    pos46, n46 = 5000, 20
    bn_m46, bn_t46 = net(BN_MAKER, rb46), net(BN_TAKER, rb46)
    ok_m46, ok_t46 = net(O_MAKER, ro46), net(O_TAKER, ro46)
    bnb46 = 1 - BN_BNB / 100
    rows46, diff46 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        lst = pos46 * (BN_MAKER * k + BN_TAKER * (2 - k)) / 100 * n46
        o_, b_ = lst * (1 - ro46 / 100), lst * (1 - rb46 / 100)
        bb_ = lst * bnb46 * (1 - rb46 / 100)
        diff46.append(o_ - b_)
        rows46 += f"<tr><td>{h}</td><td>{s46(lst)}</td><td>{s46(o_)}</td><td><b>{s46(b_)}</b></td><td>{s46(bb_)}</td></tr>"
    yr46 = diff46[1] * 12
    vol46 = pos46 * 2 * n46
    body46 = f"""
<h2>The short version</h2>
<p>Binance and OKX publish the same entry-level price for perpetual futures. A regular Binance account and an OKX account at fee level Lv1 both pay <b>{pct(BN_MAKER)} for maker orders and {pct(BN_TAKER)} for taker orders</b>. Both charge the fee on the full position value, on the way in and again on the way out. Compare the two fee pages and there is nothing between them.</p>
<p>Two things split them. Binance takes {BN_BNB}% off standard USDⓈ-M futures fees paid in BNB, and OKX has no equivalent that we have confirmed. And through {config['brand']}, {rb46}% of your Binance futures fees and {ro46}% of your OKX futures fees come back in USDT every Monday. That puts the taker rate you effectively pay at <b>{p46(bn_t46)} on Binance</b> against <b>{p46(ok_t46)} on OKX</b>, and the maker rate at {p46(bn_m46)} against {p46(ok_m46)}, before any BNB discount.</p>
<p class="src">Sources: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance Futures Fee Structure &amp; Fee Calculations</a> (updated 1 May 2026, checked 11 Dec 2026) and <a href="{OKX_CALC}" target="_blank" rel="noopener">OKX: How are futures trading fees calculated?</a> (updated 26 Aug 2026, read 1 Dec 2026). We could not re-open either page on 14 Dec 2026, so each figure carries the date we actually read it. Binance labels its rates as an example and keeps the live table on a separate <a href="{BN_TABLE}" target="_blank" rel="noopener">fee-rate page</a>; the rate in your own order panel always wins.</p>

<h2>Fees side by side</h2>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>Binance (regular)</td><td>{pct(BN_MAKER)}</td><td>{pct(BN_TAKER)}</td><td>{rb46}%</td><td>{p46(bn_m46)}</td><td>{p46(bn_t46)}</td></tr>
    <tr><td>Binance, fees in BNB</td><td>{p46(BN_MAKER * bnb46)}</td><td>{p46(BN_TAKER * bnb46)}</td><td>{rb46}%</td><td>{p46(BN_MAKER * bnb46 * (1 - rb46 / 100))}</td><td>{p46(BN_TAKER * bnb46 * (1 - rb46 / 100))}</td></tr>
    <tr><td>OKX (Lv1)</td><td>{pct(O_MAKER)}</td><td>{pct(O_TAKER)}</td><td>{ro46}%</td><td>{p46(ok_m46)}</td><td>{p46(ok_t46)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for new accounts opened through our links. The rebate is a share of the fee you actually paid, so with BNB switched on it is {rb46}% of the discounted fee.</p>
<p>The way each exchange arrives at a fee is the same in substance. Binance writes it as <i>notional value × fee rate</i>. OKX writes it as contract value × number of contracts × price × fee rate, which is the same position value spelled out. Leverage is in neither formula. A {s46(250)} margin at 20x is a {s46(pos46)} position, and every fill is charged on {s46(pos46)}: {s46(pos46 * BN_TAKER / 100)} for a taker fill and {s46(pos46 * BN_MAKER / 100)} for a maker fill on either venue, before any discount. Our guide to <a href="futures-fees-leverage.html">futures fees and leverage</a> shows what that does to a small account.</p>

<h2>One month of trading on each</h2>
<p>Take a trader who opens and closes a {s46(pos46)} position {n46} times a month, about once every working day. That is {s46(vol46)} of futures volume, well inside the entry tier on both exchanges. OKX, for example, keeps an account at the Regular level below 5,000,000 USD of 30-day volume unless its assets qualify it for more.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>List price (both)</th><th>OKX after {ro46}%</th><th>Binance after {rb46}%</th><th>Binance, BNB + {rb46}%</th></tr></thead>
  <tbody>{rows46}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, VIP tiers and other promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>The middle row is how most people trade: a resting limit order to get in, then a market order or a triggered stop to get out. On that habit Binance works out {s46(diff46[1])} a month cheaper than OKX from the rebate share alone, about {s46(yr46)} over a year. Paying in BNB widens the gap a little more, but holding BNB means holding a coin whose price moves, so it is not free money. And look down each column: switching from market to limit orders saves more than switching exchange. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains when a limit order still fills as taker.</p>

<h2>The BNB discount, in practice</h2>
<p>Binance applies the {BN_BNB}% discount when the BNB sits in your USDⓈ-M futures wallet and covers the fee. If it does not, the fee is taken in USDT at the full rate. Keep a small buffer there rather than in your spot wallet if you use it. We have not confirmed a matching OKB discount on OKX futures, so we have left it out; if you hold OKB, check OKX's fee page for your account.</p>

<h2>VIP tiers</h2>
<p>OKX sets your level from either your assets on the exchange or your 30-day trading volume, and the better of the two applies. Binance says its futures fees vary by VIP level but keeps the current table on a page that loads by script and showed us no numbers, so we have not quoted any tier rates for either exchange. If you already trade at VIP size, compare the tier you actually hold on each venue, not the entry rates here.</p>
<p class="src">OKX VIP rules from the <a href="{OKX_RULES_US}" target="_blank" rel="noopener">OKX Trading Fee Rules FAQ</a> (updated 9 Sep 2026) and the <a href="{OKX_VIPN}" target="_blank" rel="noopener">VIP threshold notice</a> (24 Mar 2026), read 1 Dec 2026.</p>

<h2>Funding and liquidation</h2>
<p>Funding is the payment that passes between long and short holders to keep a perpetual near the spot price. On both exchanges the default is every eight hours at 00:00, 08:00 and 16:00 UTC, the default interest component is 0.01% per interval, and the exchange takes no cut. You only pay or receive it if you hold a position at the settlement time. Because the money goes from trader to trader, no rebate applies to it on either venue. At an illustrative 0.01%, a {s46(pos46)} position pays or receives {s46(pos46 * 0.0001)} per settlement; real rates can be far larger when the market leans one way.</p>
<p>The intervals can change. OKX says a contract can settle every one, two or four hours. Binance runs some contracts every four hours, moves a contract to hourly settlement when its last funding hit the cap or floor, and moves it back to four hours after 16 calm cycles. For a position held over days, the live funding rate on the contract page can matter more than the fee gap above. See <a href="how-funding-fees-work.html">how funding fees work</a>.</p>
<p>Liquidation is costed differently. OKX charges a forced liquidation at the current taker rate. Binance takes an insurance clearance fee on a forced liquidation. Either way, liquidation is the most expensive way to leave a trade.</p>
<p class="src">Funding: <a href="{BN_FUND}" target="_blank" rel="noopener">Introduction to Binance Futures Funding Rates</a> (updated 6 Mar 2026, checked 11 Dec 2026) and <a href="{OKX_FUND}" target="_blank" rel="noopener">OKX perpetual funding fee mechanism</a> (updated 28 Oct 2026, read 1 Dec 2026). Liquidation: <a href="{BN_WHAT}" target="_blank" rel="noopener">What Fees are Generated in Binance Futures Trading?</a> (checked 11 Dec 2026) and the <a href="{OKX_RULES_US}" target="_blank" rel="noopener">OKX Trading Fee Rules FAQ</a> (read 1 Dec 2026).</p>

<h2>So which one?</h2>
<p>On fees alone, Binance. With identical entry rates and a {rb46}% against {ro46}% rebate, it costs {s46(pos46 * (ok_t46 - bn_t46) / 100)} less per {s46(pos46)} taker fill and {s46(pos46 * (ok_m46 - bn_m46) / 100)} less per maker fill, and the BNB option adds a little on top.</p>
<p>Fees are rarely the whole decision. Both exchanges run separate regional entities with their own rules, so check which one serves the country you live in, whether it lists the contracts you trade, and whether you are happy holding funds there. If you already have an account you like on one of them, remember a rebate only works on a new account opened through a referral link. For each venue in depth, read the <a href="binance-futures-fees.html">Binance futures fees guide</a> and the <a href="okx-futures-fees.html">OKX futures fees guide</a>, or see <a href="okx-vs-bitget-futures-fees.html">OKX vs Bitget</a>. To compare every venue we list, use the <a href="../index.html#venues">exchange ranking</a> or the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that the exchange serves your country</b><p>Binance and OKX each decide where they operate, and some countries have a local entity with different rules. Read their terms for your country of residence first.</p></div></li>
  <li><div><b>Open a new account through our link</b><p><a href="{sign46b}" target="_blank" rel="sponsored nofollow noopener">Sign up to Binance ({rb46}% back)</a> or <a href="{sign46o}" target="_blank" rel="sponsored nofollow noopener">sign up to OKX ({ro46}% back)</a>. The referral is carried by the link, so there is nothing to type. It only works for a new account. Step-by-step help for OKX: <a href="okx-sign-up.html">OKX sign-up guide</a>.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication and complete the identity check the exchange asks for before you deposit.</p></div></li>
  <li><div><b>Copy your UID</b><p>Binance: the user ID shown in your account profile; message us if you cannot find it. OKX website: hover over the profile option, or open Profile &gt; Personal info and use the copy button. OKX app: open the menu to reach the User Center; the UID is in the Profile section.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "Binance + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">OKX UID steps from <a href="{OKX_UID}" target="_blank" rel="noopener">How do I find my user ID (UID)?</a> (checked 20 Nov 2026). More: <a href="../exchanges/binance.html">Binance referral page</a> · <a href="../exchanges/okx.html">OKX referral page</a> · <a href="okx-uid.html">How to find your OKX UID</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Binance and OKX each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs46 = [
        ("Is Binance or OKX cheaper for futures trading?",
         f"At the entry level they charge the same: {pct(BN_MAKER)} maker and {pct(BN_TAKER)} taker for a regular Binance account and an OKX Lv1 account. After {config['brand']}'s rebates ({rb46}% on Binance, {ro46}% on OKX) the effective taker rate is {p46(bn_t46)} on Binance and {p46(ok_t46)} on OKX, and paying Binance fees in BNB takes a further {BN_BNB}% off. Rates from each exchange's own help pages, read 1 and 11 December 2026."),
        ("Does leverage change futures fees on Binance or OKX?",
         "Not the rate. Both charge the fee on the full position value, so more leverage on the same margin means a bigger position and a bigger fee in dollars, paid on opening and again on closing."),
        ("Does the rebate cover funding fees on Binance or OKX?",
         "No. Funding passes between long and short holders, by default every 8 hours on both exchanges, and neither exchange takes a fee from it. Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="binance-vs-okx-futures-fees",
        venue=xb46,
        title=f"Binance vs OKX Futures Fees 2026: Same Rates, Different Real Cost | {config['brand']}",
        h1="Binance vs OKX: <em>one price list, two different bills.</em>",
        crumb="Binance vs OKX fees",
        desc=(f"Binance vs OKX futures fees: both {pct(BN_MAKER)} maker / {pct(BN_TAKER)} taker at entry level. BNB discount, "
              f"a month of trades in dollars, funding, and the rate after {rb46}% / {ro46}% rebates."),
        lede=(f"Both exchanges charge {pct(BN_MAKER)} to make and {pct(BN_TAKER)} to take. A BNB discount and a {rb46}% versus {ro46}% rebate "
              "decide which one is cheaper in practice. Here is the gap per fill and per month."),
        published="2026-12-14", modified="2026-12-14", checked="1 – 11 Dec 2026",
        keyword="binance vs okx",
        body=body46, faqs=faqs46, signup=sign46b,
        side_big=p46(bn_t46), side_label=f"Binance taker you effectively pay after the {rb46}% rebate (OKX: {p46(ok_t46)})",
    ))
    # ---- BloFin vs OKX futures fees (2026-12-14, 서이오) ----------------------------------------------
    # Target query: "blofin vs okx" / "okx vs blofin fees" (12/14 SERP: airdropalert, iseoptions, cryptowinrate, madeonsol,
    #  bitdegree stubs + BloFin's own academy comparison — none doing the dollar maths after a rebate).
    # No new numbers. 12/14 re-read of the official pages was blocked (fetch permission), so each fact keeps its check date:
    #  BloFin (BF_FEES, BF_CALC, BF_ACAD checked 12 Dec 2026): Regular 0.02/0.06, VIP1 0.006/0.05 at 10M futures OR 1M spot OR
    #   50K assets, refresh 01:00 UTC, fee = notional x rate, leverage does not change it, funding 00/08/16 UTC+8 (=16/00/08 UTC).
    #   UID under username in Account & Security, app: tap BloFin logo (BS_ACAD, checked 13 Dec 2026).
    #  OKX (OKX_CALC updated 2026-08-26, OKX_RULES_US 2026-09-09, OKX_VIPN 2026-03-24, OKX_FUND 2026-10-28, read 1 Dec 2026):
    #   Lv1 0.02/0.05, liquidation at taker rate, VIP by assets OR 30-day volume (better applies), Regular below 5,000,000 USD,
    #   funding default 8h 00/08/16 UTC (1/2/4h possible), no service fee. UID steps OKX_UID (checked 20 Nov 2026).
    #  OKX VIP rates, OKB discount and BloFin liquidation rule not verified -> not stated.
    xf47, xo47 = V["blofin"], V["okx"]
    assert (xf47["maker"], xf47["taker"]) == (BF_MAKER, BF_TAKER) == (0.02, 0.06), "BloFin fee in VENUES no longer matches the verified numbers"
    assert (xo47["maker"], xo47["taker"]) == (O_MAKER, O_TAKER) == (0.02, 0.05), "OKX fee in VENUES no longer matches the verified numbers"
    rf47, ro47 = xf47["rebate"], xo47["rebate"]
    fn_m47, fn_t47 = net(BF_MAKER, rf47), net(BF_TAKER, rf47)
    on_m47, on_t47 = net(O_MAKER, ro47), net(O_TAKER, ro47)
    assert fn_t47 < on_t47 and fn_m47 < on_m47, "after-rebate order changed: rewrite the prose (BloFin assumed cheaper on both sides)"
    sign47f, sign47o = link(xf47, "guide-blofin-vs-okx"), link(xo47, "guide-blofin-vs-okx")
    def s47(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p47(x): return f"{x:.4f}".rstrip("0").rstrip(".") + "%"
    pos47, n47 = 5000, 20
    rows47, diff47 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        lf = pos47 * (BF_MAKER * k + BF_TAKER * (2 - k)) / 100 * n47
        lo = pos47 * (O_MAKER * k + O_TAKER * (2 - k)) / 100 * n47
        f_, o_ = lf * (1 - rf47 / 100), lo * (1 - ro47 / 100)
        diff47.append(o_ - f_)
        rows47 += f"<tr><td>{h}</td><td>{s47(lf)} / {s47(lo)}</td><td>{s47(o_)}</td><td><b>{s47(f_)}</b></td><td>{s47(o_ - f_)}</td></tr>"
    assert all(d > 0 for d in diff47), "monthly winner changed: rewrite the prose"
    yr47 = diff47[1] * 12
    vol47 = pos47 * 2 * n47
    body47 = f"""
<h2>The short version</h2>
<p>Read the two fee pages side by side and OKX looks like the cheaper place to trade perpetual futures. Both charge <b>{pct(O_MAKER)} for maker orders</b> at entry level, but an OKX account at fee level Lv1 pays <b>{pct(O_TAKER)} as a taker</b>, while a regular BloFin account pays <b>{pct(BF_TAKER)}</b>. On a market order, OKX's list price is a sixth lower.</p>
<p>A rebate turns that around. Through {config['brand']}, {rf47}% of your BloFin futures fees and {ro47}% of your OKX futures fees come back in USDT every Monday. After that, the taker rate you effectively pay is <b>{p47(fn_t47)} on BloFin</b> against <b>{p47(on_t47)} on OKX</b>, and the maker rate is {p47(fn_m47)} against {p47(on_m47)}. The exchange with the higher sticker price ends up with the smaller bill on both sides of the order book.</p>
<p class="src">Sources: <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin Fee Schedule</a> (checked 12 Dec 2026) and <a href="{OKX_CALC}" target="_blank" rel="noopener">OKX: How are futures trading fees calculated?</a> (updated 26 Aug 2026, read 1 Dec 2026). We could not re-open either page on 14 Dec 2026, so each figure carries the date we actually read it. The rate in your own logged-in order panel always takes precedence.</p>

<h2>Fees side by side</h2>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>BloFin (Regular)</td><td>{pct(BF_MAKER)}</td><td>{pct(BF_TAKER)}</td><td>{rf47}%</td><td>{p47(fn_m47)}</td><td>{p47(fn_t47)}</td></tr>
    <tr><td>OKX (Lv1)</td><td>{pct(O_MAKER)}</td><td>{pct(O_TAKER)}</td><td>{ro47}%</td><td>{p47(on_m47)}</td><td>{p47(on_t47)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for new accounts opened through our links.</p>
<p>Both exchanges work the fee out the same way. BloFin's help centre writes it as <i>position notional × fee rate</i> and states that leverage does not change the fee. OKX writes it as contract value × number of contracts × price × fee rate, which is the same position value spelled out. So a {s47(250)} margin at 20x is a {s47(pos47)} position, and each fill is charged on {s47(pos47)}. Before any rebate a taker fill costs {s47(pos47 * BF_TAKER / 100)} on BloFin and {s47(pos47 * O_TAKER / 100)} on OKX; a maker fill costs {s47(pos47 * O_MAKER / 100)} on either. You pay on the way in and again on the way out. Our guide to <a href="futures-fees-leverage.html">futures fees and leverage</a> shows what that does to a small account.</p>
<p class="src">Fee basis: <a href="{BF_CALC}" target="_blank" rel="noopener">BloFin: How are Futures Transaction Fees Calculated?</a> (dated 15 Jul 2026, checked 12 Dec 2026) and <a href="{OKX_CALC}" target="_blank" rel="noopener">OKX help centre</a> (read 1 Dec 2026).</p>

<h2>One month of trading on each</h2>
<p>Per-fill differences of a few thousandths of a percent are hard to feel, so here is a month. Take a trader who opens and closes a {s47(pos47)} position {n47} times, roughly once every working day. That is {s47(vol47)} of futures volume. OKX keeps an account at its Regular level below 5,000,000 USD of 30-day volume unless its assets qualify it for more, and BloFin's first VIP step needs 10 million USDT, so both accounts stay at entry rates.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>List price (BloFin / OKX)</th><th>OKX after {ro47}%</th><th>BloFin after {rf47}%</th><th>BloFin saves</th></tr></thead>
  <tbody>{rows47}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, VIP or token discounts and promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>Before the rebate, OKX is cheaper on every habit that uses market orders. After it, BloFin is cheaper on all three. On the middle row, which is how most people trade (a resting limit order in, a market order or triggered stop out), BloFin works out {s47(diff47[1])} a month cheaper, or about {s47(yr47)} over a year at that pace. That is not a fortune. Notice that the gap between the top and bottom rows on either exchange is far bigger than the gap between the exchanges: moving from market to limit orders saves more than moving venue. The <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders land on which side, including when a limit order still fills as taker.</p>

<h2>VIP tiers and discounts</h2>
<p>BloFin publishes its whole ladder. VIP 1 cuts the futures rate to {p47(0.006)} maker and {p47(0.05)} taker, and you reach it with any one of 10 million USDT of 30-day futures volume, 1 million USDT of spot volume or 50,000 USDT held on the exchange. Levels refresh daily at 01:00 UTC. Even that first VIP taker rate is above the rebated Regular rate of {p47(fn_t47)}, so for most traders the rebate does more than the tier.</p>
<p>OKX sets your level from either your assets on the exchange or your 30-day trading volume, whichever gives the better tier. We have not quoted OKX VIP rates or any OKB discount here, because we did not confirm a current futures table on OKX's own pages. If you already trade at VIP size, compare the tier you actually hold on each exchange rather than the entry rates in this guide.</p>
<p class="src">BloFin tiers from the <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin Fee Schedule</a> (checked 12 Dec 2026). OKX VIP rules from the <a href="{OKX_RULES_US}" target="_blank" rel="noopener">OKX Trading Fee Rules FAQ</a> (updated 9 Sep 2026) and the <a href="{OKX_VIPN}" target="_blank" rel="noopener">VIP threshold notice</a> (24 Mar 2026), read 1 Dec 2026.</p>

<h2>Funding and liquidation</h2>
<p>Perpetuals also carry funding, a payment between long and short holders that keeps the contract near spot. It is your position value times the live funding rate and it passes from trader to trader, not to the exchange, so no rebate applies to it on either venue. The default timing happens to line up. BloFin settles at 00:00, 08:00 and 16:00 UTC+8, which is 16:00, 00:00 and 08:00 UTC. OKX settles every eight hours at 00:00, 08:00 and 16:00 UTC by default, and says a contract can switch to one, two or four hours. At an illustrative rate of 0.01%, a {s47(pos47)} position pays or receives {s47(pos47 * 0.0001)} per settlement; real rates can be far larger when the market leans one way. See <a href="how-funding-fees-work.html">how funding fees work</a>.</p>
<p>OKX charges a forced liquidation at your current taker rate. We did not confirm BloFin's liquidation fee rule for this guide, so we leave it out rather than guess. On either exchange, being liquidated is the most expensive way to leave a trade.</p>
<p class="src">Funding: <a href="{BF_ACAD}" target="_blank" rel="noopener">BloFin Academy: BloFin fee structure</a> (checked 12 Dec 2026) and <a href="{OKX_FUND}" target="_blank" rel="noopener">OKX perpetual funding fee mechanism</a> (updated 28 Oct 2026, read 1 Dec 2026). Liquidation: <a href="{OKX_RULES_US}" target="_blank" rel="noopener">OKX Trading Fee Rules FAQ</a> (read 1 Dec 2026).</p>

<h2>So which one?</h2>
<p>Without a rebate, OKX: its {pct(O_TAKER)} taker rate beats BloFin's {pct(BF_TAKER)} and the maker rates are equal. With {config['brand']}'s rebates, BloFin: {p47(fn_t47)} against {p47(on_t47)} as a taker and {p47(fn_m47)} against {p47(on_m47)} as a maker, or {s47(pos47 * (on_t47 - fn_t47) / 100)} less per {s47(pos47)} taker fill.</p>
<p>Fees are rarely the whole decision. OKX runs separate regional entities with their own rules, so the OKX you can open depends on where you live. Check which one serves your country, lists the contracts you trade and supports the order types you rely on, and think about how much you are comfortable holding on any single exchange. A rebate only works on a new account opened through a referral link, so it will not help an account you already have. For each venue in depth, read the <a href="blofin-futures-fees.html">BloFin futures fees guide</a> and the <a href="okx-futures-fees.html">OKX futures fees guide</a>, or see <a href="blofin-vs-bitget-futures-fees.html">BloFin vs Bitget</a> and <a href="binance-vs-okx-futures-fees.html">Binance vs OKX</a>. To compare every venue we list, use the <a href="../index.html#venues">exchange ranking</a> or the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that the exchange serves your country</b><p>BloFin and OKX each decide where they operate, and OKX has local entities with different rules. Read their terms for your country of residence first.</p></div></li>
  <li><div><b>Open a new account through our link</b><p><a href="{sign47f}" target="_blank" rel="sponsored nofollow noopener">Sign up to BloFin ({rf47}% back)</a> or <a href="{sign47o}" target="_blank" rel="sponsored nofollow noopener">sign up to OKX ({ro47}% back)</a>. The referral is carried by the link, so there is nothing to type. It only works for a new account. Step-by-step help: <a href="blofin-sign-up.html">BloFin sign-up guide</a> · <a href="okx-sign-up.html">OKX sign-up guide</a>.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication and complete identity verification if the exchange asks for it where you live.</p></div></li>
  <li><div><b>Copy your UID</b><p>BloFin website: open Account &amp; Security from the avatar menu; the UID sits under your username. BloFin app: tap the BloFin logo on the home screen. OKX website: hover over the profile option, or open Profile &gt; Personal info and use the copy button. OKX app: open the menu to reach the User Center; the UID is in the Profile section.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "OKX + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">UID steps from <a href="{BS_ACAD}" target="_blank" rel="noopener">BloFin Academy: How to create a BloFin account</a> (checked 13 Dec 2026) and <a href="{OKX_UID}" target="_blank" rel="noopener">OKX: How do I find my user ID (UID)?</a> (checked 20 Nov 2026). More: <a href="../exchanges/blofin.html">BloFin referral page</a> · <a href="../exchanges/okx.html">OKX referral page</a> · <a href="okx-uid.html">How to find your OKX UID</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">BloFin and OKX each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs47 = [
        ("Is BloFin or OKX cheaper for futures trading?",
         f"At list price OKX is cheaper for takers: {pct(O_TAKER)} on an OKX Lv1 account against {pct(BF_TAKER)} on a regular BloFin account, with maker at {pct(O_MAKER)} on both. After {config['brand']}'s rebates ({rf47}% on BloFin, {ro47}% on OKX) BloFin comes out cheaper: {p47(fn_t47)} against {p47(on_t47)} as a taker and {p47(fn_m47)} against {p47(on_m47)} as a maker. Rates from each exchange's own pages, read 1 and 12 December 2026."),
        ("Does leverage change the fee on BloFin or OKX?",
         "Not the rate. Both charge the fee on the full position value, so more leverage on the same margin means a bigger position and a bigger fee in dollars. BloFin's help centre states that leverage does not change the fee for a given position."),
        ("Does the rebate cover funding fees on BloFin or OKX?",
         "No. Funding passes between long and short holders, by default three times a day on both exchanges, and it is not a fee paid to the exchange. Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="blofin-vs-okx-futures-fees",
        venue=xf47,
        title=f"BloFin vs OKX Futures Fees 2026: Which Is Cheaper After Rebates? | {config['brand']}",
        h1="BloFin vs OKX: <em>the higher price tag, the smaller bill.</em>",
        crumb="BloFin vs OKX fees",
        desc=(f"BloFin vs OKX futures fees: {pct(BF_TAKER)} vs {pct(O_TAKER)} taker, {pct(O_MAKER)} maker on both. A month of trades in dollars, "
              f"VIP tiers, funding, and the rate after {rf47}% / {ro47}% rebates."),
        lede=(f"OKX lists a lower taker fee than BloFin. Add a {rf47}% rebate on BloFin and {ro47}% on OKX and the order flips. "
              "Here is the gap per fill and per month, with every rate sourced."),
        published="2026-12-14", modified="2026-12-14", checked="20 Nov – 13 Dec 2026",
        keyword="blofin vs okx",
        body=body47, faqs=faqs47, signup=sign47f,
        side_big=p47(fn_t47), side_label=f"BloFin taker you effectively pay after the {rf47}% rebate (OKX: {p47(on_t47)})",
    ))
    # ---- BloFin vs Bitunix futures fees (2026-12-15, 서이오) ------------------------------------------
    # Target query: "blofin vs bitunix" / "bitunix vs blofin fees" (12/15 SERP: iseoptions, airdropalert, cryptowinrate stubs;
    #  none works out that both list the same rate and what actually separates them for a small account).
    # No new numbers. 12/15 re-read of the official pages was blocked again (fetch permission), so each fact keeps its check date:
    #  BloFin (BF_FEES, BF_CALC, BF_ACAD checked 12 Dec 2026): Regular 0.02/0.06; VIP1 0.006/0.05 at 10M futures OR 1M spot OR
    #   50K assets; levels refresh 01:00 UTC; fee = notional x rate, leverage does not change it; funding 00/08/16 UTC+8, none if
    #   closed before settlement. UID under username (Account & Security), app: tap BloFin logo (BS_ACAD 13 Dec). KYC: BS_KYC.
    #  Bitunix (U_FEE dated 2026-09-07, checked 2026-11-26): VIP0 0.02/0.06, VIP1 0.02/0.05 reached by ANY ONE of 100,000 spot /
    #   1,000,000 futures (30d) / 1,000 USDT balance; fee = trading amount x rate. U_TERMS (22 Sep 2026, checked 26 Nov): funding
    #   typically 8h at 00/08/16 UTC+8, some low-liquidity pairs hourly. Registration guide (U_REG_WEB, checked 7 Dec 2026):
    #   "Bitunix requires all users to complete" identity verification. No official page showing where the UID sits -> generic.
    #  Bitunix VIP2+ thresholds and either exchange's liquidation fee not verified -> not stated.
    xf48, xu48 = V["blofin"], V["bitunix"]
    assert (xf48["maker"], xf48["taker"]) == (BF_MAKER, BF_TAKER) == (0.02, 0.06), "BloFin fee in VENUES no longer matches the verified numbers"
    assert (xu48["maker"], xu48["taker"]) == (U_MAKER, U_TAKER) == (0.02, 0.06), "Bitunix fee in VENUES no longer matches the verified numbers"
    rf48, ru48 = xf48["rebate"], xu48["rebate"]
    assert rf48 == ru48, "rebate shares differ now: the 'identical after rebate' prose must be rewritten"
    U1_MAKER, U1_TAKER = 0.02, 0.05      # Bitunix VIP 1 (U_FEE, checked 26 Nov 2026)
    B1_MAKER, B1_TAKER = 0.006, 0.05     # BloFin VIP 1 (BF_FEES, checked 12 Dec 2026)
    r48 = rf48
    e_m48, e_t48 = net(BF_MAKER, r48), net(BF_TAKER, r48)
    e1_m48, e1_t48 = net(U1_MAKER, r48), net(U1_TAKER, r48)
    sign48f, sign48u = link(xf48, "guide-blofin-vs-bitunix"), link(xu48, "guide-blofin-vs-bitunix")
    def s48(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p48(x): return f"{x:.4f}".rstrip("0").rstrip(".") + "%"
    pos48, n48 = 5000, 20
    rows48, gap48 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        base = pos48 * (BF_MAKER * k + BF_TAKER * (2 - k)) / 100 * n48        # identical on both at entry level
        v1 = pos48 * (U1_MAKER * k + U1_TAKER * (2 - k)) / 100 * n48
        a0, a1 = base * (1 - r48 / 100), v1 * (1 - r48 / 100)
        gap48.append(a0 - a1)
        rows48 += f"<tr><td>{h}</td><td>{s48(base)}</td><td>{s48(a0)}</td><td><b>{s48(a1)}</b></td><td>{s48(a0 - a1)}</td></tr>"
    vol48 = pos48 * 2 * n48
    body48 = f"""
<h2>The short version</h2>
<p>On paper this is a tie. A regular BloFin account and a standard (VIP 0) Bitunix account pay exactly the same for perpetual futures: <b>{pct(BF_MAKER)} maker and {pct(BF_TAKER)} taker</b>, charged on the full position value each time an order fills. Through {config['brand']} the rebate is also the same on both, {r48}% of your futures fees back in USDT every Monday, which leaves an effective <b>{p48(e_t48)} taker and {p48(e_m48)} maker</b> on either exchange.</p>
<p>So the useful question is not which list price is lower. It is which account moves off the entry rate first. Here the two exchanges are very different. Bitunix lets a trader reach its first VIP level by holding 1,000 USDT on the platform, and that level cuts the taker rate to {pct(U1_TAKER)}. BloFin's first VIP level gives a much lower maker rate, but it starts at 10 million USDT of monthly futures volume or 50,000 USDT of assets.</p>
<p class="src">Sources: <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin Fee Schedule</a> (checked 12 Dec 2026) and <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix: Bitunix Fees 2026, Spot, Futures and VIP Rates</a> (page dated 7 Sep 2026, checked 26 Nov 2026). We could not re-open either page on 15 Dec 2026, so each figure carries the date we actually read it. The rate in your own order panel always takes precedence.</p>

<h2>Entry rates side by side</h2>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>BloFin (Regular)</td><td>{pct(BF_MAKER)}</td><td>{pct(BF_TAKER)}</td><td>{rf48}%</td><td>{p48(e_m48)}</td><td>{p48(e_t48)}</td></tr>
    <tr><td>Bitunix (VIP 0)</td><td>{pct(U_MAKER)}</td><td>{pct(U_TAKER)}</td><td>{ru48}%</td><td>{p48(e_m48)}</td><td>{p48(e_t48)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for new accounts opened through our links.</p>
<p>Both exchanges also describe the calculation the same way. BloFin's help centre puts it as position notional times the fee rate and says leverage does not change the fee. Bitunix writes "trading fee = trading amount × fee rate", where the trading amount is the notional value. In practice: {s48(250)} of margin at 20x is a {s48(pos48)} position, and a taker fill on it costs {s48(pos48 * BF_TAKER / 100)} on either exchange before the rebate, {s48(pos48 * e_t48 / 100)} after it. You pay once to open and once to close. If leverage is new to you, our guide to <a href="futures-fees-leverage.html">futures fees and leverage</a> shows how quickly that adds up against a small margin.</p>
<p class="src">Fee basis: <a href="{BF_CALC}" target="_blank" rel="noopener">BloFin: How are Futures Transaction Fees Calculated?</a> (dated 15 Jul 2026, checked 12 Dec 2026) and <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix fee page</a> (checked 26 Nov 2026).</p>

<h2>Where they split: the first VIP step</h2>
<p>Both exchanges run VIP ladders, and both say you qualify by meeting any one of several conditions. The conditions are where the two part ways.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>First VIP level</th><th>Maker</th><th>Taker</th><th>Reached by any one of</th></tr></thead>
  <tbody>
    <tr><td>Bitunix VIP 1</td><td>{pct(U1_MAKER)}</td><td>{pct(U1_TAKER)}</td><td>1,000 USDT account balance · 1,000,000 USDT 30-day futures volume · 100,000 USDT 30-day spot volume</td></tr>
    <tr><td>BloFin VIP 1</td><td>{p48(B1_MAKER)}</td><td>{pct(B1_TAKER)}</td><td>50,000 USDT assets · 10,000,000 USDT 30-day futures volume · 1,000,000 USDT 30-day spot volume</td></tr>
  </tbody>
</table></div>
<p class="src">Bitunix VIP 1 from the <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix fee page</a> (checked 26 Nov 2026). BloFin VIP 1 from the <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin Fee Schedule</a> (checked 12 Dec 2026); BloFin refreshes levels daily at 01:00 UTC. Programmes change, so confirm the current conditions on each exchange before you rely on them.</p>
<p>For most retail traders the Bitunix balance route is the one that matters. Someone who keeps 1,000 USDT or more on Bitunix sits at VIP 1 without trading any more than they already do, and pays {pct(U1_TAKER)} as a taker instead of {pct(U_TAKER)}. The maker rate does not move at that level. BloFin's VIP 1 is more generous once you get there, with the maker rate falling to {p48(B1_MAKER)}, but 50,000 USDT of assets or 10 million USDT a month of futures volume puts it out of reach for a typical account.</p>
<p>The rebate is a share of the fee you actually pay, so it follows you up the ladder. At Bitunix VIP 1 a {r48}% rebate leaves an effective taker rate of <b>{p48(e1_t48)}</b>, against {p48(e_t48)} on a regular BloFin account. The dollar rebate gets smaller when your fee falls, but your total cost is still lower. The two do not cancel out.</p>

<h2>One month on each, in dollars</h2>
<p>Take a trader who opens and closes a {s48(pos48)} position {n48} times in a month, about once per working day. That is {s48(vol48)} of futures volume, far below either exchange's volume thresholds, so only the Bitunix balance route can change the rate. The last column is what holding 1,000 USDT on Bitunix is worth to that trader each month.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>List price (either)</th><th>BloFin Regular or Bitunix VIP 0, after {r48}%</th><th>Bitunix VIP 1, after {r48}%</th><th>VIP 1 saves</th></tr></thead>
  <tbody>{rows48}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, promotions and bonuses are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>The honest reading: the gap is small. On the market-in, market-out row it is {s48(gap48[0])} a month, and it disappears entirely for a trader who uses limit orders on both legs, because Bitunix VIP 1 keeps the maker rate at {pct(U1_MAKER)}. Meanwhile the difference between the top and bottom rows on either exchange is several times larger than the difference between the exchanges. Changing how you enter and exit saves more than changing venue. The <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders count as which, including stop orders that fill as taker.</p>
<p>Do not move funds onto an exchange just to reach a fee tier. The saving in the table is a few dollars a month; the balance sitting on the platform carries its own risk.</p>

<h2>Funding works the same way on both</h2>
<p>Perpetual contracts also charge funding, a payment between long and short holders that keeps the contract price close to spot. Both exchanges settle by default three times a day at 00:00, 08:00 and 16:00 UTC+8, which is 16:00, 00:00 and 08:00 UTC. Bitunix notes that some low-liquidity pairs settle every hour. BloFin says no funding applies if you close before the settlement time. Funding passes from trader to trader rather than to the exchange, so no rebate applies to it on either venue. At an illustrative rate of 0.01%, a {s48(pos48)} position pays or receives {s48(pos48 * 0.0001)} per settlement; real rates swing much further when the market leans one way. More in <a href="how-funding-fees-work.html">how funding fees work</a>.</p>
<p class="src">Funding: <a href="{BF_ACAD}" target="_blank" rel="noopener">BloFin Academy: BloFin fee structure</a> (checked 12 Dec 2026) and <a href="{U_TERMS}" target="_blank" rel="noopener">Bitunix Academy: futures page terms</a> (page dated 22 Sep 2026, checked 26 Nov 2026).</p>

<h2>So which one?</h2>
<p>At entry level, neither: the list price, the rebate and the effective rate are identical. If you will keep 1,000 USDT or more on the exchange anyway and you mostly trade with market orders, Bitunix's VIP 1 makes it slightly cheaper, {p48(e1_t48)} against {p48(e_t48)} as a taker after the rebate. If you trade at serious size, BloFin's VIP ladder lowers the maker rate much further than Bitunix's first step does. For everyone else, the choice should come down to the things fees do not cover: whether the exchange serves your country, which contracts it lists, how its app suits you, and how much you are willing to hold on any one platform.</p>
<p>Both venues in depth: the <a href="blofin-futures-fees.html">BloFin futures fees guide</a> and the <a href="bitunix-futures-fees.html">Bitunix futures fees guide</a>. Related comparisons: <a href="blofin-vs-bitget-futures-fees.html">BloFin vs Bitget</a>, <a href="blofin-vs-okx-futures-fees.html">BloFin vs OKX</a> and <a href="bitget-vs-bitunix-futures-fees.html">Bitget vs Bitunix</a>. To see every exchange we list sorted by the fee left after the rebate, use the <a href="../index.html#venues">exchange ranking</a> or try your own numbers in the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that the exchange serves your country</b><p>BloFin and Bitunix each decide where they operate. BloFin lists the United States among its restricted locations. Read each exchange's terms for your country of residence before you open anything.</p></div></li>
  <li><div><b>Open a new account through our link</b><p><a href="{sign48f}" target="_blank" rel="sponsored nofollow noopener">Sign up to BloFin ({rf48}% back)</a> or <a href="{sign48u}" target="_blank" rel="sponsored nofollow noopener">sign up to Bitunix ({ru48}% back)</a>. The referral travels with the link, so there is no code to type, and it only works for a new account. Step-by-step help: <a href="blofin-sign-up.html">BloFin sign-up guide</a> · <a href="bitunix-sign-up.html">Bitunix sign-up guide</a>.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication. Bitunix's registration guide says it requires all users to complete identity verification; BloFin's verification is under Identification in the avatar menu.</p></div></li>
  <li><div><b>Copy your UID</b><p>BloFin website: open Account &amp; Security from the avatar menu; the UID sits under your username. BloFin app: tap the BloFin logo on the home screen. Bitunix: open your profile; the UID is the account number shown there.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "Bitunix + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">Steps from <a href="{BS_ACAD}" target="_blank" rel="noopener">BloFin Academy: How to create a BloFin account</a> (checked 13 Dec 2026), <a href="{BS_KYC}" target="_blank" rel="noopener">BloFin identity verification FAQ</a> (checked 13 Dec 2026) and <a href="{U_REG_WEB}" target="_blank" rel="noopener">Bitunix: how to register on the web</a> (checked 7 Dec 2026). More: <a href="../exchanges/blofin.html">BloFin referral page</a> · <a href="../exchanges/bitunix.html">Bitunix referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">BloFin and Bitunix each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs48 = [
        ("Is BloFin or Bitunix cheaper for futures?",
         f"At entry level they cost the same: {pct(BF_MAKER)} maker and {pct(BF_TAKER)} taker on a regular BloFin account and a VIP 0 Bitunix account, and {p48(e_m48)} / {p48(e_t48)} on both after {config['brand']}'s {r48}% rebate. Bitunix pulls slightly ahead for takers who hold 1,000 USDT or more on the exchange, because that balance alone qualifies for VIP 1 at {pct(U1_TAKER)} taker ({p48(e1_t48)} after the rebate). Rates read on each exchange's own pages on 26 November (Bitunix) and 12 December 2026 (BloFin)."),
        ("Does the rebate still apply at a VIP level?",
         f"Yes. The rebate is a share of the trading fees you actually pay, so at a lower VIP rate the rebate in dollars is smaller but your total cost is still lower. At Bitunix VIP 1 the effective taker rate is {p48(e1_t48)}."),
        ("Does the rebate cover funding fees on BloFin or Bitunix?",
         "No. Funding passes between long and short holders, by default three times a day on both exchanges, and it is not a fee paid to the exchange. Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="blofin-vs-bitunix-futures-fees",
        venue=xf48,
        title=f"BloFin vs Bitunix Futures Fees 2026: Same Rate, Different VIP Path | {config['brand']}",
        h1="BloFin vs Bitunix: <em>the same price, until you hold 1,000 USDT.</em>",
        crumb="BloFin vs Bitunix fees",
        desc=(f"BloFin vs Bitunix futures fees: both {pct(BF_MAKER)} maker, {pct(BF_TAKER)} taker and {r48}% back through us. "
              f"Where they differ: VIP 1 thresholds, a month of trades in dollars, funding, and how to sign up."),
        lede=("Same list price, same rebate, same effective rate. The difference is how each exchange lets you off the entry rate, "
              "and for a small account only one of them makes that realistic. Every rate below is sourced."),
        published="2026-12-15", modified="2026-12-15", checked="26 Nov – 13 Dec 2026",
        keyword="blofin vs bitunix",
        body=body48, faqs=faqs48, signup=sign48f,
        side_big=p48(e_t48), side_label=f"Taker you effectively pay on BloFin or Bitunix after the {r48}% rebate (Bitunix VIP 1: {p48(e1_t48)})",
    ))
    # ---- Binance vs Bitget futures fees (2026-12-15, 서이오) ------------------------------------------
    # Target query: "binance vs bitget" / "bitget vs binance fees" (12/15 SERP: cryptoslate, coinbureau, traderssecondbrain,
    #  dev.to, iseoptions, tradersunion, cryptofeediscount, OKX Learn — reviews and feature lists, none doing the dollar maths
    #  after a rebate). Both venues carry Perpline referrals.
    # No new numbers. 12/15 re-read of both official pages was blocked (fetch permission), so each fact keeps its check date:
    #  Binance (BN_FEES updated 2026-05-01, BN_WHAT 2026-01-05, BN_FUND 2026-03-06, all checked 11 Dec 2026): Regular User example
    #   0.02/0.05, BNB -10% on standard USDS-M fees (BNB in the USDS-M futures wallet), commission = notional x rate on every fill,
    #   funding default 8h 00/08/16 UTC (some 4h), cap/floor -> 1h, interest 0.01%/8h, no Binance fee on funding,
    #   insurance clearance fee on liquidation. Live tier table unread.
    #  Bitget (FAQ 12560603892734 updated 2026-08-20, checked 3 & 23 Nov 2026): standard futures 0.02/0.06, VIP by volume/assets/BGB,
    #   funding every 8 hours; fee = order value x rate (academy fee guide, checked 3 Nov 2026); UID steps (12560603808647,
    #   checked 23 Nov 2026). Bitget VIP rates, BGB discount size and liquidation rule not verified -> not stated.
    xb49, xg49 = V["binance"], V["bitget"]
    assert (xb49["maker"], xb49["taker"]) == (BN_MAKER, BN_TAKER) == (0.02, 0.05), "Binance fee in VENUES no longer matches the verified numbers"
    assert (xg49["maker"], xg49["taker"]) == (MAKER, TAKER) == (0.02, 0.06), "Bitget fee in VENUES no longer matches the verified numbers"
    rb49, rg49 = xb49["rebate"], xg49["rebate"]
    bn_m49, bn_t49 = net(BN_MAKER, rb49), net(BN_TAKER, rb49)
    bg_m49, bg_t49 = net(MAKER, rg49), net(TAKER, rg49)
    assert bn_t49 < bg_t49 and bn_m49 < bg_m49, "after-rebate order changed: rewrite the prose (Binance assumed cheaper on both sides)"
    BG49_FAQ = "https://www.bitget.com/support/articles/12560603892734"
    BG49_UID = "https://www.bitget.com/support/articles/12560603808647"
    BG49_CALC = "https://www.bitget.com/academy/Fee-Structure-and-Fee-Calculations-on-Bitget"
    sign49b, sign49g = link(xb49, "guide-binance-vs-bitget"), link(xg49, "guide-binance-vs-bitget")
    def s49(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p49(x): return f"{x:.4f}".rstrip("0").rstrip(".") + "%"
    pos49, n49 = 5000, 20
    bnb49 = 1 - BN_BNB / 100
    rows49, diff49 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        lb = pos49 * (BN_MAKER * k + BN_TAKER * (2 - k)) / 100 * n49
        lg = pos49 * (MAKER * k + TAKER * (2 - k)) / 100 * n49
        b_, g_ = lb * (1 - rb49 / 100), lg * (1 - rg49 / 100)
        diff49.append(g_ - b_)
        rows49 += f"<tr><td>{h}</td><td>{s49(lb)} / {s49(lg)}</td><td>{s49(g_)}</td><td><b>{s49(b_)}</b></td><td>{s49(g_ - b_)}</td></tr>"
    assert all(d > 0 for d in diff49), "monthly winner changed: rewrite the prose"
    yr49 = diff49[1] * 12
    vol49 = pos49 * 2 * n49
    body49 = f"""
<h2>The short version</h2>
<p>Binance and Bitget charge the same to make liquidity on perpetual futures and different amounts to take it. A regular Binance account pays <b>{pct(BN_MAKER)} maker and {pct(BN_TAKER)} taker</b>. A standard Bitget account pays <b>{pct(MAKER)} maker and {pct(TAKER)} taker</b>. So on list price alone, every market order, stop-loss and fast exit costs a fifth more on Bitget.</p>
<p>A rebate does not close that gap. Through {config['brand']}, {rb49}% of your Binance futures fees and {rg49}% of your Bitget futures fees come back in USDT every Monday. After that, the taker rate you effectively pay is <b>{p49(bn_t49)} on Binance</b> against <b>{p49(bg_t49)} on Bitget</b>, and the maker rate is {p49(bn_m49)} against {p49(bg_m49)}. Binance is cheaper before the rebate and cheaper after it, and its BNB discount can take a little more off.</p>
<p class="src">Sources: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance Futures Fee Structure &amp; Fee Calculations</a> (updated 1 May 2026, checked 11 Dec 2026) and the <a href="{BG49_FAQ}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a> (updated 20 Aug 2026, checked 23 Nov 2026). We could not re-open either page on 15 Dec 2026, so each figure carries the date we actually read it. Binance labels its rates as an example and keeps the live table on a separate <a href="{BN_TABLE}" target="_blank" rel="noopener">fee-rate page</a>. The rate in your own logged-in order panel always wins.</p>

<h2>Fees side by side</h2>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>Binance (regular)</td><td>{pct(BN_MAKER)}</td><td>{pct(BN_TAKER)}</td><td>{rb49}%</td><td>{p49(bn_m49)}</td><td>{p49(bn_t49)}</td></tr>
    <tr><td>Binance, fees in BNB</td><td>{p49(BN_MAKER * bnb49)}</td><td>{p49(BN_TAKER * bnb49)}</td><td>{rb49}%</td><td>{p49(BN_MAKER * bnb49 * (1 - rb49 / 100))}</td><td>{p49(BN_TAKER * bnb49 * (1 - rb49 / 100))}</td></tr>
    <tr><td>Bitget (standard)</td><td>{pct(MAKER)}</td><td>{pct(TAKER)}</td><td>{rg49}%</td><td>{p49(bg_m49)}</td><td>{p49(bg_t49)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for new accounts opened through our links. The rebate is a share of the fee you actually paid, so with BNB switched on it is {rb49}% of the discounted fee.</p>
<p>The fee itself is worked out the same way on both exchanges. Binance's help centre writes it as <i>notional value × fee rate</i>, charged every time an order executes. Bitget's fee guide puts it as order value × fee rate. Leverage appears in neither. A {s49(250)} margin at 20x opens a {s49(pos49)} position, and each fill is charged on the full {s49(pos49)}: before any rebate, a taker fill costs {s49(pos49 * BN_TAKER / 100)} on Binance and {s49(pos49 * TAKER / 100)} on Bitget, and a maker fill costs {s49(pos49 * MAKER / 100)} on either. You pay once to open and again to close. Our guide to <a href="futures-fees-leverage.html">futures fees and leverage</a> shows what that means for a small account.</p>
<p class="src">Fee basis: <a href="{BN_WHAT}" target="_blank" rel="noopener">What Fees are Generated in Binance Futures Trading?</a> (checked 11 Dec 2026) and <a href="{BG49_CALC}" target="_blank" rel="noopener">Bitget: Fee Structure and Fee Calculations</a> (checked 3 Nov 2026).</p>

<h2>One month of trading on each</h2>
<p>A gap of a hundredth of a percent is hard to picture, so here is a month. Take a trader who opens and closes a {s49(pos49)} position {n49} times, roughly once every working day. That is {s49(vol49)} of futures volume, which stays at the entry rate on both exchanges for most retail accounts.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>List price (Binance / Bitget)</th><th>Bitget after {rg49}%</th><th>Binance after {rb49}%</th><th>Binance saves</th></tr></thead>
  <tbody>{rows49}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above, without the BNB discount. Funding, slippage, VIP tiers and promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>The middle row is how most people trade: a resting limit order to get in, then a market order or a triggered stop to get out. On that habit Binance works out {s49(diff49[1])} a month cheaper, or about {s49(yr49)} over a year at the same pace. Traders who use market orders on both legs see the biggest gap, because that is where Bitget's higher taker rate bites twice. Read down either column, though, and you will see that switching from market to limit orders saves more than switching exchange. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders land on which side, including when a limit order still fills as taker.</p>

<h2>Token discounts and VIP tiers</h2>
<p>Binance takes {BN_BNB}% off standard USDⓈ-M futures fees when they are paid in BNB. The BNB has to sit in your USDⓈ-M futures wallet and cover the fee; if it does not, the fee is charged in USDT at the full rate. Holding BNB means holding a coin whose price moves, so weigh that against a saving of a few cents per fill.</p>
<p>Bitget says its VIP levels depend on trading volume, assets or holdings of its BGB token, and that BGB can bring further discounts. We have not quoted a size for that discount, or any Bitget VIP rate, because we did not read a current futures tier table on Bitget's own pages. Binance also says its fees vary by VIP level, but its live table loads by script and showed us no numbers. If you already trade at VIP size, compare the tier you actually hold on each exchange rather than the entry rates here.</p>
<p class="src">BNB discount: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance fee page</a> (checked 11 Dec 2026). Bitget VIP basis: <a href="{BG49_FAQ}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a> (checked 23 Nov 2026).</p>

<h2>Funding and liquidation</h2>
<p>Perpetuals also carry funding, the payment between long and short holders that keeps the contract near the spot price. It is your position value times the live funding rate, and it passes from trader to trader rather than to the exchange, so no rebate applies to it on either venue. Binance's default schedule is every eight hours at 00:00, 08:00 and 16:00 UTC, with some contracts every four hours, and a contract whose last funding hit its cap or floor moves to hourly settlement until things calm down. Bitget's FAQ says funding is exchanged every eight hours. At an illustrative rate of 0.01%, a {s49(pos49)} position pays or receives {s49(pos49 * 0.0001)} per settlement; real rates can be much larger when the market leans one way. For a position held over several days, the live rate on the contract page can matter more than the fee gap above. See <a href="how-funding-fees-work.html">how funding fees work</a>.</p>
<p>On liquidation, Binance takes an insurance clearance fee from a forcibly closed position. We did not confirm Bitget's liquidation fee rule for this guide, so we leave it out rather than guess. On either exchange, being liquidated is the most expensive way to leave a trade.</p>
<p class="src">Funding: <a href="{BN_FUND}" target="_blank" rel="noopener">Introduction to Binance Futures Funding Rates</a> (updated 6 Mar 2026, checked 11 Dec 2026) and the <a href="{BG49_FAQ}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a> (checked 23 Nov 2026). Liquidation: <a href="{BN_WHAT}" target="_blank" rel="noopener">Binance help centre</a> (checked 11 Dec 2026).</p>

<h2>So which one?</h2>
<p>On fees alone, Binance. It has the lower taker rate at list price and the larger rebate through {config['brand']}, so it costs {s49(pos49 * (bg_t49 - bn_t49) / 100)} less per {s49(pos49)} taker fill and {s49(pos49 * (bg_m49 - bn_m49) / 100)} less per maker fill, before the BNB option.</p>
<p>Fees are rarely the whole decision, and the amounts here are small next to a single bad trade. Bitget has its own reasons to exist, including copy trading and <a href="bitget-stock-perps-fees.html">stock perpetuals</a>, and some traders will value those over a few dollars a month. Both exchanges decide where they operate, and Binance runs local entities in some countries with their own rules, so check which one serves the country you live in and lists the contracts you trade. A rebate only works on a new account opened through a referral link, so it will not help an account you already have. For each venue in depth, read the <a href="binance-futures-fees.html">Binance futures fees guide</a> and the <a href="bitget-futures-fees.html">Bitget futures fees guide</a>, or see <a href="binance-vs-okx-futures-fees.html">Binance vs OKX</a> and <a href="okx-vs-bitget-futures-fees.html">OKX vs Bitget</a>. To compare every venue we list, use the <a href="../index.html#venues">exchange ranking</a> or the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that the exchange serves your country</b><p>Binance and Bitget each decide where they operate, and some countries have a local entity with different rules. Read their terms for your country of residence first.</p></div></li>
  <li><div><b>Open a new account through our link</b><p><a href="{sign49b}" target="_blank" rel="sponsored nofollow noopener">Sign up to Binance ({rb49}% back)</a> or <a href="{sign49g}" target="_blank" rel="sponsored nofollow noopener">sign up to Bitget ({rg49}% back)</a>. The referral is carried by the link, so there is nothing to type. It only works for a new account. Step-by-step help for Bitget: <a href="bitget-sign-up.html">Bitget sign-up guide</a>.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication and complete the identity check the exchange asks for before you deposit.</p></div></li>
  <li><div><b>Copy your UID</b><p>Binance: the user ID shown in your account profile; message us if you cannot find it. Bitget website: hover over the profile icon at the top right and click the UID to copy it. Bitget app: tap the profile icon at the top left of the Home page, then Profile.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "Bitget + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">Bitget UID steps from <a href="{BG49_UID}" target="_blank" rel="noopener">How to check your Bitget account UID</a> (checked 23 Nov 2026). More: <a href="../exchanges/binance.html">Binance referral page</a> · <a href="../exchanges/bitget.html">Bitget referral page</a> · <a href="bitget-uid.html">How to find your Bitget UID</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Binance and Bitget each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs49 = [
        ("Is Binance or Bitget cheaper for futures trading?",
         f"Binance, at list price and after rebates. A regular Binance account pays {pct(BN_MAKER)} maker and {pct(BN_TAKER)} taker; a standard Bitget account pays {pct(MAKER)} maker and {pct(TAKER)} taker. After {config['brand']}'s rebates ({rb49}% on Binance, {rg49}% on Bitget) the effective taker rate is {p49(bn_t49)} against {p49(bg_t49)}, and maker is {p49(bn_m49)} against {p49(bg_m49)}. Rates from each exchange's own pages, checked 23 November and 11 December 2026."),
        ("Does leverage change futures fees on Binance or Bitget?",
         "Not the rate. Both charge the fee on the full position value, so more leverage on the same margin means a bigger position and a bigger fee in dollars, paid on opening and again on closing."),
        ("Does the rebate cover funding fees on Binance or Bitget?",
         "No. Funding passes between long and short holders, by default every 8 hours on both exchanges, and it is not a fee paid to the exchange. Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="binance-vs-bitget-futures-fees",
        venue=xb49,
        title=f"Binance vs Bitget Futures Fees 2026: Which Is Cheaper After Rebates? | {config['brand']}",
        h1="Binance vs Bitget: <em>cheaper on the price list, cheaper after it.</em>",
        crumb="Binance vs Bitget fees",
        desc=(f"Binance vs Bitget futures fees: {pct(BN_MAKER)}/{pct(BN_TAKER)} against {pct(MAKER)}/{pct(TAKER)}. "
              f"A month of trades in dollars, BNB and BGB, funding, and the rate after {rb49}% / {rg49}% rebates."),
        lede=(f"Same maker rate, a fifth more for takers on Bitget, and a {rb49}% versus {rg49}% rebate on top. "
              "Here is what that gap is worth per fill and per month, with every rate sourced."),
        published="2026-12-15", modified="2026-12-15", checked="23 Nov – 11 Dec 2026",
        keyword="binance vs bitget",
        body=body49, faqs=faqs49, signup=sign49b,
        side_big=p49(bn_t49), side_label=f"Binance taker you effectively pay after the {rb49}% rebate (Bitget: {p49(bg_t49)})",
    ))
    # ---- Binance vs BloFin futures fees (2026-12-16, 서이오) ------------------------------------------
    # Target query: "blofin vs binance" / "binance vs blofin fees" (12/16 SERP: BloFin academy, airdropalert, datawallet,
    #  iseoptions, cryptofeediscount, cryptowinrate, madeonsol — reviews and feature tables, none working out that the
    #  after-rebate winner depends on the share of taker fills). Both venues carry Perpline referrals.
    # No new numbers. 12/16 Deepcoin/official re-reads were blocked (fetch permission), so each fact keeps its check date:
    #  Binance (BN_FEES upd 2026-05-01, BN_WHAT 2026-01-05, BN_FUND 2026-03-06, all checked 11 Dec 2026): Regular example 0.02/0.05,
    #   BNB -10% on standard USDS-M fees (BNB in USDS-M futures wallet), commission = notional x rate per fill, funding 8h
    #   00/08/16 UTC (some 4h, cap/floor -> 1h), insurance clearance fee on liquidation. Live tier table unread.
    #  BloFin (BF_FEES, BF_CALC, BF_ACAD checked 12 Dec 2026): Regular 0.02/0.06, VIP1 0.006/0.05 at 10M futures OR 1M spot OR
    #   50K assets, refresh 01:00 UTC, fee = notional x rate, leverage does not change it, funding 00/08/16 UTC+8.
    #   UID/KYC from BS_ACAD/BS_KYC (13 Dec 2026). BloFin liquidation rule not verified -> not stated.
    xb50, xf50 = V["binance"], V["blofin"]
    assert (xb50["maker"], xb50["taker"]) == (BN_MAKER, BN_TAKER) == (0.02, 0.05), "Binance fee in VENUES no longer matches the verified numbers"
    assert (xf50["maker"], xf50["taker"]) == (BF_MAKER, BF_TAKER) == (0.02, 0.06), "BloFin fee in VENUES no longer matches the verified numbers"
    rb50, rf50 = xb50["rebate"], xf50["rebate"]
    bn_m50, bn_t50 = net(BN_MAKER, rb50), net(BN_TAKER, rb50)
    bf_m50, bf_t50 = net(BF_MAKER, rf50), net(BF_TAKER, rf50)
    assert bn_t50 < bf_t50 and bf_m50 < bn_m50, "after-rebate split changed: rewrite the prose (Binance cheaper taker, BloFin cheaper maker)"
    # share of taker fills at which the two cost the same: bn_m + x(bn_t-bn_m) = bf_m + x(bf_t-bf_m)
    x50 = (bn_m50 - bf_m50) / ((bf_t50 - bf_m50) - (bn_t50 - bn_m50))
    assert 0 < x50 < 1
    bnb50 = 1 - BN_BNB / 100
    bq_m50, bq_t50 = BN_MAKER * bnb50 * (1 - rb50 / 100), BN_TAKER * bnb50 * (1 - rb50 / 100)
    sign50b, sign50f = link(xb50, "guide-binance-vs-blofin"), link(xf50, "guide-binance-vs-blofin")
    def s50(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p50(x): return f"{x:.4f}".rstrip("0").rstrip(".") + "%"
    pos50, n50 = 5000, 20
    rows50, diff50 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        lb = pos50 * (BN_MAKER * k + BN_TAKER * (2 - k)) / 100 * n50
        lf = pos50 * (BF_MAKER * k + BF_TAKER * (2 - k)) / 100 * n50
        b_, f_ = lb * (1 - rb50 / 100), lf * (1 - rf50 / 100)
        diff50.append(f_ - b_)
        win = "Binance" if f_ > b_ else "BloFin"
        rows50 += f"<tr><td>{h}</td><td>{s50(lb)} / {s50(lf)}</td><td>{s50(b_)}</td><td>{s50(f_)}</td><td><b>{win}</b>, {s50(abs(f_ - b_))}</td></tr>"
    assert diff50[0] > 0 and diff50[1] > 0 and diff50[2] < 0, "monthly winners changed: rewrite the prose"
    vol50 = pos50 * 2 * n50
    body50 = f"""
<h2>The short version</h2>
<p>Binance and BloFin charge the same to make liquidity on perpetual futures and different amounts to take it. A regular Binance account pays <b>{pct(BN_MAKER)} maker and {pct(BN_TAKER)} taker</b>. A regular BloFin account pays <b>{pct(BF_MAKER)} maker and {pct(BF_TAKER)} taker</b>. On the price list, Binance is cheaper for anyone who uses market orders and level for anyone who doesn't.</p>
<p>The rebates are where it gets interesting, because they are not the same size. Through {config['brand']}, {rb50}% of your Binance futures fees and {rf50}% of your BloFin futures fees come back in USDT every Monday. That leaves an effective taker rate of <b>{p50(bn_t50)} on Binance</b> against <b>{p50(bf_t50)} on BloFin</b>, but an effective maker rate of <b>{p50(bf_m50)} on BloFin</b> against <b>{p50(bn_m50)} on Binance</b>. Each exchange wins one side of the order book. Which one is cheaper for you depends on how you place your orders, and we work out exactly where the line sits below.</p>
<p class="src">Sources: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance Futures Fee Structure &amp; Fee Calculations</a> (updated 1 May 2026, checked 11 Dec 2026) and the <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin Fee Schedule</a> (checked 12 Dec 2026). We could not re-open either page on 16 Dec 2026, so each figure carries the date we actually read it. Binance labels its rates as an example for a regular user and keeps the live table on a separate <a href="{BN_TABLE}" target="_blank" rel="noopener">fee-rate page</a>. The rate in your own logged-in order panel always wins.</p>

<h2>Fees side by side</h2>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>Binance (regular)</td><td>{pct(BN_MAKER)}</td><td>{pct(BN_TAKER)}</td><td>{rb50}%</td><td>{p50(bn_m50)}</td><td>{p50(bn_t50)}</td></tr>
    <tr><td>Binance, fees in BNB</td><td>{p50(BN_MAKER * bnb50)}</td><td>{p50(BN_TAKER * bnb50)}</td><td>{rb50}%</td><td>{p50(bq_m50)}</td><td>{p50(bq_t50)}</td></tr>
    <tr><td>BloFin (Regular)</td><td>{pct(BF_MAKER)}</td><td>{pct(BF_TAKER)}</td><td>{rf50}%</td><td>{p50(bf_m50)}</td><td>{p50(bf_t50)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for new accounts opened through our links. The rebate is a share of the fee you actually paid, so with BNB switched on it is {rb50}% of the discounted fee.</p>
<p>Both exchanges charge the rate on the full position value, on the way in and again on the way out, and BloFin's help centre says outright that leverage does not change the fee. So {s50(250)} of margin at 20x is a {s50(pos50)} position: a taker fill costs {s50(pos50 * BN_TAKER / 100)} on Binance and {s50(pos50 * BF_TAKER / 100)} on BloFin before any rebate, a maker fill {s50(pos50 * BN_MAKER / 100)} on either. More in <a href="futures-fees-leverage.html">futures fees and leverage</a>.</p>
<p class="src">Fee basis: <a href="{BN_WHAT}" target="_blank" rel="noopener">What Fees are Generated in Binance Futures Trading?</a> (checked 11 Dec 2026) and <a href="{BF_CALC}" target="_blank" rel="noopener">BloFin: How are Futures Transaction Fees Calculated?</a> (dated 15 Jul 2026, checked 12 Dec 2026).</p>

<h2>The break-even point: one taker fill in three</h2>
<p>Because each exchange wins one side, the useful number is the mix of your fills. Call the share of your fills that are taker fills <i>x</i>. Per {s50(10000)} of fills, your cost after the rebate is:</p>
<ul>
  <li>Binance: {p50(bn_m50)} on maker fills and {p50(bn_t50)} on taker fills.</li>
  <li>BloFin: {p50(bf_m50)} on maker fills and {p50(bf_t50)} on taker fills.</li>
</ul>
<p>BloFin saves {p50(bn_m50 - bf_m50)} on every maker fill and gives back {p50(bf_t50 - bn_t50)} on every taker fill. The two balance when <b>about {x50 * 100:.0f}% of your fills, one in three, are taker fills</b>. Trade more aggressively than that and Binance is cheaper. Trade more patiently and BloFin is.</p>
<p>Most retail traders sit above that line without noticing. Stop-losses, market exits in a fast move and limit orders priced through the book all usually fill as taker. Enter with a limit order and exit with a stop, and you are already at one taker fill in two. Only traders who use limit orders on both legs most of the time end up below one in three. The <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders land on which side.</p>

<h2>One month of trading on each</h2>
<p>Take a trader who opens and closes a {s50(pos50)} position {n50} times a month, about once per working day: {s50(vol50)} of volume, well below BloFin's first VIP threshold.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>List price (Binance / BloFin)</th><th>Binance after {rb50}%</th><th>BloFin after {rf50}%</th><th>Cheaper, by</th></tr></thead>
  <tbody>{rows50}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above, without the BNB discount. Funding, slippage, VIP tiers and promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>The honest reading: the gaps are small. Binance wins the middle row, how most people trade, by {s50(diff50[1])} a month; BloFin wins the all-limit row by {s50(-diff50[2])}. Neither is a reason to move exchange. What the table does show is that the distance between the top and bottom rows on either exchange, {s50(pos50 * (BN_TAKER - BN_MAKER) / 100 * 2 * n50 * (1 - rb50 / 100))} a month on Binance and {s50(pos50 * (BF_TAKER - BF_MAKER) / 100 * 2 * n50 * (1 - rf50 / 100))} on BloFin, is far bigger than the distance between the exchanges. How you enter and exit matters more than where.</p>

<h2>BNB, VIP tiers and other discounts</h2>
<p>Binance takes {BN_BNB}% off standard USDⓈ-M futures fees when they are paid in BNB. The BNB has to sit in your USDⓈ-M futures wallet and cover the fee; if it doesn't, the fee is charged in USDT at the full rate. With BNB switched on, the rebated Binance maker rate falls to {p50(bq_m50)}, level with BloFin's {p50(bf_m50)}, and the taker rate to {p50(bq_t50)}. So BNB removes BloFin's maker advantage, at the cost of holding a coin whose price moves.</p>
<p>BloFin publishes its full VIP ladder. VIP 1 cuts the futures rate to {p50(0.006)} maker and {p50(0.05)} taker, and you qualify with any one of 10 million USDT of 30-day futures volume, 1 million USDT of spot volume or 50,000 USDT held on the exchange. Levels refresh daily at 01:00 UTC. Binance says its rates vary by VIP level, but its live table loads by script and showed us no numbers, so we have not quoted Binance VIP rates. If you already trade at VIP size, compare the tier you actually hold on each exchange rather than the entry rates here.</p>
<p class="src">BNB discount: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance fee page</a> (checked 11 Dec 2026). BloFin tiers: <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin Fee Schedule</a> (checked 12 Dec 2026).</p>

<h2>Funding and liquidation</h2>
<p>Funding is the payment between long and short holders that keeps a perpetual near the spot price. It passes from trader to trader, not to the exchange, so no rebate applies to it on either venue. Binance settles by default every eight hours at 00:00, 08:00 and 16:00 UTC (some contracts every four, and hourly after a funding hits its cap or floor). BloFin settles at 00:00, 08:00 and 16:00 UTC+8, and charges nothing if you close before the settlement time. At an illustrative 0.01%, a {s50(pos50)} position pays or receives {s50(pos50 * 0.0001)} per settlement; real rates swing much further, and for a position held over days they can matter more than any fee gap above. See <a href="how-funding-fees-work.html">how funding fees work</a>.</p>
<p>On liquidation, Binance takes an insurance clearance fee from a forcibly closed position. We did not confirm BloFin's liquidation fee rule for this guide, so we leave it out rather than guess. On either exchange, being liquidated is the most expensive way to leave a trade.</p>
<p class="src">Funding: <a href="{BN_FUND}" target="_blank" rel="noopener">Introduction to Binance Futures Funding Rates</a> (updated 6 Mar 2026, checked 11 Dec 2026) and <a href="{BF_ACAD}" target="_blank" rel="noopener">BloFin Academy: BloFin fee structure</a> (checked 12 Dec 2026). Liquidation: <a href="{BN_WHAT}" target="_blank" rel="noopener">Binance help centre</a> (checked 11 Dec 2026).</p>

<h2>So which one?</h2>
<p>If more than about one fill in three is a taker fill, which covers most people who use stop-losses or market exits, Binance is cheaper after the rebate: {p50(bn_t50)} against {p50(bf_t50)} per taker fill, or {s50(pos50 * (bf_t50 - bn_t50) / 100)} less on a {s50(pos50)} taker fill. If you are a patient limit-order trader, BloFin's larger rebate gives it the lower maker rate, {p50(bf_m50)} against {p50(bn_m50)}, unless you pay Binance fees in BNB.</p>
<p>Fees are rarely the whole decision, and these amounts are small next to a single bad trade. Check which exchange serves the country you live in (Binance runs local entities in some countries; BloFin restricts the United States), lists the contracts you trade, and how much you want to hold on any one platform. A rebate only works on a new account opened through a referral link. For each venue in depth, read the <a href="binance-futures-fees.html">Binance futures fees guide</a> and the <a href="blofin-futures-fees.html">BloFin futures fees guide</a>, or see <a href="binance-vs-okx-futures-fees.html">Binance vs OKX</a> and <a href="blofin-vs-okx-futures-fees.html">BloFin vs OKX</a>. To compare every venue we list, use the <a href="../index.html#venues">exchange ranking</a> or put your own mix into the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that the exchange serves your country</b><p>Binance and BloFin each decide where they operate, and Binance has local entities with different rules in some countries. Read their terms for your country of residence first.</p></div></li>
  <li><div><b>Open a new account through our link</b><p><a href="{sign50b}" target="_blank" rel="sponsored nofollow noopener">Sign up to Binance ({rb50}% back)</a> or <a href="{sign50f}" target="_blank" rel="sponsored nofollow noopener">sign up to BloFin ({rf50}% back)</a>. The referral is carried by the link, so there is nothing to type. It only works for a new account. Step-by-step help for BloFin: <a href="blofin-sign-up.html">BloFin sign-up guide</a>.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, preferably with an authenticator app, and complete the identity check the exchange asks for before you deposit. On BloFin, verification is under Identification in the avatar menu and mainly raises the 24-hour withdrawal limit.</p></div></li>
  <li><div><b>Copy your UID</b><p>BloFin website: open Account &amp; Security from the avatar menu; the UID sits under your username. BloFin app: tap the BloFin logo on the home screen. Binance: the user ID shown in your account profile; message us if you cannot find it.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "BloFin + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">BloFin steps from <a href="{BS_ACAD}" target="_blank" rel="noopener">BloFin Academy: How to create a BloFin account</a> and the <a href="{BS_KYC}" target="_blank" rel="noopener">BloFin identity verification FAQ</a> (both checked 13 Dec 2026). More: <a href="../exchanges/binance.html">Binance referral page</a> · <a href="../exchanges/blofin.html">BloFin referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Binance and BloFin each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs50 = [
        ("Is Binance or BloFin cheaper for futures trading?",
         f"It depends on your order mix. At list price Binance is cheaper for takers ({pct(BN_TAKER)} against {pct(BF_TAKER)}) and both charge {pct(BN_MAKER)} for makers. After {config['brand']}'s rebates ({rb50}% on Binance, {rf50}% on BloFin) Binance is cheaper per taker fill ({p50(bn_t50)} vs {p50(bf_t50)}) and BloFin per maker fill ({p50(bf_m50)} vs {p50(bn_m50)}). If more than about one fill in three is a taker fill, Binance costs less overall. Rates from each exchange's own pages, checked 11 and 12 December 2026."),
        ("Does paying fees in BNB change the comparison?",
         f"Yes. Binance takes {BN_BNB}% off standard USDⓈ-M futures fees paid in BNB held in the futures wallet. With the rebate on top, the Binance maker rate becomes {p50(bq_m50)}, level with BloFin's {p50(bf_m50)}, and the taker rate {p50(bq_t50)}."),
        ("Does the rebate cover funding fees on Binance or BloFin?",
         "No. Funding passes between long and short holders, by default three times a day on both exchanges, and it is not a fee paid to the exchange. Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="binance-vs-blofin-futures-fees",
        venue=xb50,
        title=f"Binance vs BloFin Futures Fees 2026: Which Is Cheaper After Rebates? | {config['brand']}",
        h1="Binance vs BloFin: <em>it comes down to one fill in three.</em>",
        crumb="Binance vs BloFin fees",
        desc=(f"Binance vs BloFin futures fees: {pct(BN_MAKER)}/{pct(BN_TAKER)} against {pct(BF_MAKER)}/{pct(BF_TAKER)}. After "
              f"{rb50}% / {rf50}% rebates each wins one side. The break-even mix, a month in dollars, BNB and funding."),
        lede=(f"Binance has the lower taker fee, BloFin the larger rebate. After both, Binance wins on taker fills and BloFin on maker fills. "
              "Here is the order mix where they cost the same, with every rate sourced."),
        published="2026-12-16", modified="2026-12-16", checked="11 – 13 Dec 2026",
        keyword="blofin vs binance",
        body=body50, faqs=faqs50, signup=sign50b,
        side_big=p50(bn_t50), side_label=f"Binance taker you effectively pay after the {rb50}% rebate (BloFin: {p50(bf_t50)}; BloFin wins on maker fills)",
    ))

    # ---- Binance vs BingX futures fees (2026-12-16 PM, 서이오) ----------------------------------------------
    # Target query: "binance vs bingx" / "bingx vs binance fees" (SERP 12/16: TradingView broker compare, BingX's own Learn
    #  article, cryptowinrate, nftevening, tradingbrokers, madeonsol — none works the numbers after a fee rebate).
    # No new numbers. 12/16 re-reads of both official fee pages were blocked (fetch permission), so each fact keeps its check date:
    #  Binance (BN_FEES upd 2026-05-01, BN_WHAT, BN_FUND upd 2026-03-06, all checked 11 Dec 2026): Regular 0.02/0.05, BNB -10%
    #   on standard USDS-M fees (BNB in USDS-M futures wallet), fee = notional x rate per fill, funding 00/08/16 UTC by default
    #   (some 4h, 1h after cap/floor), insurance clearance fee on liquidation. Live tier table unread -> no VIP numbers.
    #  BingX (B_FEE checked 25 Nov, re-read 1 Dec 2026): 0.02/0.05, VIP discount mentioned without a table, funding
    #   00/08/16 UTC+8 (= 16/00/08 UTC), rate clamped -0.3%..0.3%, liquidation when margin rate <= MMR 0.5% + taker fee rate.
    #   Sign-up (X_REG, read 8 Dec): web bingx.com/register, phone or email, password 8-30 chars with number and letter, tick
    #   Customer Agreement, code; referral relationship cannot be changed after sign-up. KYC (X_KYC, read 8 Dec): unverified =
    #   no deposit/trading/fiat. UID (B_UID, checked 27 Nov): web hover profile icon top right; app tap Profile icon upper left.
    xb51, xx51 = V["binance"], V["bingx"]
    assert (xb51["maker"], xb51["taker"]) == (BN_MAKER, BN_TAKER) == (0.02, 0.05), "Binance fee in VENUES no longer matches the verified numbers"
    assert (xx51["maker"], xx51["taker"]) == (B_MAKER, B_TAKER) == (0.02, 0.05), "BingX fee in VENUES no longer matches the verified numbers"
    rb51, rx51 = xb51["rebate"], xx51["rebate"]
    assert rb51 > rx51, "rebate order changed: rewrite the prose (Binance rebate larger than BingX)"
    bn_m51, bn_t51 = net(BN_MAKER, rb51), net(BN_TAKER, rb51)
    bx_m51, bx_t51 = net(B_MAKER, rx51), net(B_TAKER, rx51)
    bnb51 = 1 - BN_BNB / 100
    bq_m51, bq_t51 = BN_MAKER * bnb51 * (1 - rb51 / 100), BN_TAKER * bnb51 * (1 - rb51 / 100)
    sign51b, sign51x = link(xb51, "guide-binance-vs-bingx"), link(xx51, "guide-binance-vs-bingx")
    def s51(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p51(x): return f"{x:.4f}".rstrip("0").rstrip(".") + "%"
    pos51, n51 = 5000, 20
    rows51, diff51 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        lst = pos51 * (BN_MAKER * k + BN_TAKER * (2 - k)) / 100 * n51  # same list price on both
        b_, x_ = lst * (1 - rb51 / 100), lst * (1 - rx51 / 100)
        diff51.append(x_ - b_)
        rows51 += f"<tr><td>{h}</td><td>{s51(lst)}</td><td><b>{s51(b_)}</b></td><td>{s51(x_)}</td><td>{s51(x_ - b_)}</td></tr>"
    assert all(d > 0 for d in diff51)
    vol51 = pos51 * 2 * n51
    gap_pts51 = rb51 - rx51
    body51 = f"""
<h2>The short version</h2>
<p>On the price list, Binance and BingX are the same exchange. A regular Binance account pays <b>{pct(BN_MAKER)} maker and {pct(BN_TAKER)} taker</b> on perpetual futures. BingX's fee schedule lists <b>{pct(B_MAKER)} maker and {pct(B_TAKER)} taker</b>. Not a basis point apart.</p>
<p>So the only fee difference a new account will notice is the rebate. Through {config['brand']}, {rb51}% of your Binance futures fees and {rx51}% of your BingX futures fees come back in USDT every Monday. That leaves <b>{p51(bn_t51)} per taker fill on Binance</b> against <b>{p51(bx_t51)} on BingX</b>, and {p51(bn_m51)} against {p51(bx_m51)} per maker fill. Binance is a little cheaper on both sides, and its BNB discount can take a little more off. The gap is small enough that the rest of this guide is mostly about what else should decide it.</p>
<p class="src">Sources: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance Futures Fee Structure &amp; Fee Calculations</a> (updated 1 May 2026, checked 11 Dec 2026) and <a href="{B_FEE}" target="_blank" rel="noopener">BingX: Perpetual Futures | Fee Schedule</a> (checked 25 Nov 2026, re-read 1 Dec 2026). We could not re-open either page on 16 Dec 2026, so each figure carries the date we actually read it. Binance labels its rates as an example for a regular user and keeps the live table on a separate <a href="{BN_TABLE}" target="_blank" rel="noopener">fee-rate page</a>. The rate in your own logged-in order panel always wins.</p>

<h2>Fees side by side</h2>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>Binance (regular)</td><td>{pct(BN_MAKER)}</td><td>{pct(BN_TAKER)}</td><td>{rb51}%</td><td>{p51(bn_m51)}</td><td>{p51(bn_t51)}</td></tr>
    <tr><td>Binance, fees in BNB</td><td>{p51(BN_MAKER * bnb51)}</td><td>{p51(BN_TAKER * bnb51)}</td><td>{rb51}%</td><td>{p51(bq_m51)}</td><td>{p51(bq_t51)}</td></tr>
    <tr><td>BingX (standard)</td><td>{pct(B_MAKER)}</td><td>{pct(B_TAKER)}</td><td>{rx51}%</td><td>{p51(bx_m51)}</td><td>{p51(bx_t51)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for new accounts opened through our links. The rebate is a share of the fee you actually paid, so with BNB switched on it is {rb51}% of the discounted fee.</p>
<p>Both exchanges charge the rate on the full position value, when you open and again when you close. Leverage changes how much margin you put up, not the fee. {s51(250)} of margin at 20x is a {s51(pos51)} position, and a taker fill on it costs {s51(pos51 * BN_TAKER / 100)} on either exchange before the rebate, a maker fill {s51(pos51 * BN_MAKER / 100)}. After the rebate that taker fill is {s51(pos51 * bn_t51 / 100)} on Binance and {s51(pos51 * bx_t51 / 100)} on BingX. More in <a href="futures-fees-leverage.html">futures fees and leverage</a>.</p>
<p class="src">Fee basis: <a href="{BN_WHAT}" target="_blank" rel="noopener">What Fees are Generated in Binance Futures Trading?</a> (checked 11 Dec 2026) and the <a href="{B_FEE}" target="_blank" rel="noopener">BingX fee schedule</a> (checked 25 Nov 2026).</p>

<h2>One month of trading on each</h2>
<p>Take a trader who opens and closes a {s51(pos51)} position {n51} times a month, about once per working day. That is {s51(vol51)} of volume, an ordinary retail month, not a VIP one.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>List price (both)</th><th>Binance after {rb51}%</th><th>BingX after {rx51}%</th><th>Binance cheaper by</th></tr></thead>
  <tbody>{rows51}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above, without the BNB discount. Funding, slippage, VIP tiers and promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>Read it honestly: a {gap_pts51}-percentage-point difference in rebate share is worth {s51(diff51[2])} to {s51(diff51[0])} a month at this size. That is real money over a year ({s51(diff51[1] * 12)} for the middle row) but it is not a reason on its own to leave an exchange you already know. The bigger lever sits inside each column. Going from market orders on both legs to limit orders on both legs saves {s51(pos51 * (BN_TAKER - BN_MAKER) / 100 * 2 * n51 * (1 - rb51 / 100))} a month on Binance and {s51(pos51 * (B_TAKER - B_MAKER) / 100 * 2 * n51 * (1 - rx51 / 100))} on BingX, several times the gap between the two. The <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders land on which side.</p>

<h2>BNB, VIP tiers and other discounts</h2>
<p>Binance takes {BN_BNB}% off standard USDⓈ-M futures fees when they are paid in BNB. The BNB has to sit in your USDⓈ-M futures wallet and cover the fee; if it doesn't, the fee is charged in USDT at the full rate. With BNB on and the rebate applied, Binance comes to {p51(bq_m51)} maker and {p51(bq_t51)} taker, which widens its lead over BingX a little. The catch is that you hold a coin whose price moves, and a 10% saving on a small fee does not cover much of a drop in BNB.</p>
<p>Both exchanges cut fees for high-volume VIP accounts. BingX's fee schedule says VIP users get a discount without listing the levels on that page, and Binance's live tier table loads by script and showed us no numbers. We have not quoted VIP rates for either. If you already trade at VIP size, compare the tier you actually hold on each exchange rather than the entry rates here.</p>
<p class="src">BNB discount: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance fee page</a> (checked 11 Dec 2026). BingX VIP wording: <a href="{B_FEE}" target="_blank" rel="noopener">BingX fee schedule</a> (checked 25 Nov 2026).</p>

<h2>Funding and liquidation</h2>
<p>Funding is the payment between long and short holders that keeps a perpetual near the spot price. It moves from trader to trader rather than to the exchange, so no rebate applies to it on either venue. The schedules line up more closely than they first look. Binance settles by default at 00:00, 08:00 and 16:00 UTC, with some contracts every four hours and hourly after a rate hits its cap or floor. BingX quotes 00:00, 08:00 and 16:00 in UTC+8, which is 16:00, 00:00 and 08:00 UTC: the same three moments. BingX's schedule also clamps the rate between −0.3% and 0.3% per settlement. At an illustrative 0.01%, a {s51(pos51)} position pays or receives {s51(pos51 * 0.0001)} per settlement; real rates move far more, and on a position held for days they can matter more than the fee gap above. See <a href="how-funding-fees-work.html">how funding fees work</a>.</p>
<p>On liquidation, BingX's fee page says a position is liquidated when its margin rate falls to the maintenance margin rate (0.5%) plus the taker fee rate, so the cost of the closing fill is built into the trigger. Binance charges an insurance clearance fee on a forcibly closed position. On either exchange, liquidation is the most expensive way to leave a trade, and lower leverage is the simplest way to stay clear of it.</p>
<p class="src">Funding: <a href="{BN_FUND}" target="_blank" rel="noopener">Introduction to Binance Futures Funding Rates</a> (updated 6 Mar 2026, checked 11 Dec 2026) and the <a href="{B_FEE}" target="_blank" rel="noopener">BingX fee schedule</a> (checked 25 Nov 2026). Liquidation: <a href="{BN_WHAT}" target="_blank" rel="noopener">Binance help centre</a> (checked 11 Dec 2026) and the BingX fee schedule.</p>

<h2>So which one?</h2>
<p>If fees are the only thing you care about, Binance is cheaper after the rebate on every kind of fill: {p51(bn_t51)} against {p51(bx_t51)} per taker fill and {p51(bn_m51)} against {p51(bx_m51)} per maker fill, a bit more with BNB. The difference is about a tenth of your rebated fee.</p>
<p>That is a narrow margin, so let the other differences decide. BingX builds copy trading into the same account as its standard perpetuals, which matters if you want to follow other traders. Binance runs the largest futures market by volume and has local entities with their own rules in some countries. Check which of the two serves the country you live in, lists the contracts you actually trade, and how much you are comfortable holding on any one platform. A rebate only applies to a new account opened through a referral link. For each venue in depth, read the <a href="binance-futures-fees.html">Binance futures fees guide</a> and the <a href="bingx-futures-fees.html">BingX futures fees guide</a>, or see <a href="binance-vs-okx-futures-fees.html">Binance vs OKX</a> and <a href="okx-vs-bingx-futures-fees.html">OKX vs BingX</a>. To compare every venue we list, use the <a href="../index.html#venues">exchange ranking</a> or try your own order mix in the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that the exchange serves your country</b><p>Binance and BingX each decide where they operate, and Binance has local entities with different rules in some countries. Read their terms for your country of residence first.</p></div></li>
  <li><div><b>Open a new account through our link</b><p><a href="{sign51b}" target="_blank" rel="sponsored nofollow noopener">Sign up to Binance ({rb51}% back)</a> or <a href="{sign51x}" target="_blank" rel="sponsored nofollow noopener">sign up to BingX ({rx51}% back)</a>. The referral travels with the link, so there is nothing to type. On BingX you choose phone or email, set a password of 8 to 30 characters with both letters and numbers, accept the Customer Agreement and enter the code it sends. BingX says a referral cannot be changed once the account exists, so use the link from the start. Full walkthrough: <a href="bingx-sign-up.html">BingX sign-up guide</a>.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, preferably with an authenticator app, and complete the identity check before you deposit. On BingX this is not optional: an unverified account cannot deposit or trade, so do Advanced verification (ID document and selfie) first.</p></div></li>
  <li><div><b>Copy your UID</b><p>BingX website: hover over the profile icon at the top right; the UID is in the dropdown with a copy icon. BingX app: tap the Profile icon at the upper left; the UID sits beside your avatar. Binance: the user ID shown in your account profile; message us if you cannot find it. Details: <a href="bingx-uid.html">how to find your BingX UID</a>.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "BingX + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">BingX steps from <a href="{X_REG}" target="_blank" rel="noopener">How to Download and Sign Up on BingX</a> and <a href="{X_KYC}" target="_blank" rel="noopener">BingX identity verification</a> (both read 8 Dec 2026) and <a href="{B_UID}" target="_blank" rel="noopener">BingX: How to Find My UID?</a> (checked 27 Nov 2026). More: <a href="../exchanges/binance.html">Binance referral page</a> · <a href="../exchanges/bingx.html">BingX referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Binance and BingX each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs51 = [
        ("Is Binance or BingX cheaper for futures trading?",
         f"At list price they are the same: {pct(BN_MAKER)} maker and {pct(BN_TAKER)} taker on both, from each exchange's own fee page (Binance checked 11 Dec 2026, BingX 25 Nov 2026). After {config['brand']}'s rebates ({rb51}% on Binance, {rx51}% on BingX) Binance is slightly cheaper on both sides: {p51(bn_t51)} against {p51(bx_t51)} per taker fill and {p51(bn_m51)} against {p51(bx_m51)} per maker fill."),
        ("Does paying fees in BNB change the comparison?",
         f"It widens Binance's lead. Binance takes {BN_BNB}% off standard USDⓈ-M futures fees paid in BNB held in the futures wallet, so with the rebate the Binance rates become {p51(bq_m51)} maker and {p51(bq_t51)} taker. BingX's fee schedule mentions no token discount, only VIP discounts."),
        ("Does the rebate cover funding fees on Binance or BingX?",
         "No. Funding passes between long and short holders, three times a day on both exchanges at the same UTC moments by default, and it is not a fee paid to the exchange. Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="binance-vs-bingx-futures-fees",
        venue=xb51,
        title=f"Binance vs BingX Futures Fees 2026: Same Rates, Different Rebate | {config['brand']}",
        h1="Binance vs BingX: <em>same price list, different rebate.</em>",
        crumb="Binance vs BingX fees",
        desc=(f"Binance vs BingX futures fees: both {pct(BN_MAKER)} maker / {pct(BN_TAKER)} taker. After {rb51}% / {rx51}% rebates "
              "Binance edges ahead. A month in dollars, BNB, funding, liquidation and how to claim."),
        lede=("Binance and BingX publish identical futures fees, so the rebate is the only fee difference. "
              "Here is what that is worth in dollars, and what should decide it instead, with every rate sourced."),
        published="2026-12-16", modified="2026-12-16", checked="25 Nov – 11 Dec 2026",
        keyword="binance vs bingx",
        body=body51, faqs=faqs51, signup=sign51b,
        side_big=p51(bn_t51), side_label=f"Binance taker you effectively pay after the {rb51}% rebate (BingX after {rx51}%: {p51(bx_t51)})",
    ))
    # ---- BloFin vs BingX futures fees (2026-12-17, 서이오) ----------------------------------------------
    # Target query: "blofin vs bingx" / "bingx vs blofin fees" (12/17 SERP: iseoptions, madeonsol compare widgets, BloFin's own
    #  "fees vs other exchanges" academy page, review sites — none works out that BingX's lower list taker loses after rebates).
    # No new numbers. 12/17 re-reads of both official fee pages were blocked (fetch permission), so each fact keeps its check date:
    #  BloFin (BF_FEES, BF_CALC, BF_ACAD checked 12 Dec 2026): Regular 0.02/0.06, VIP1 0.006/0.05 at 10M 30d futures OR 1M spot
    #   OR 50K assets, fee = notional x rate on open and close, leverage does not change it, funding 00/08/16 UTC+8.
    #   Sign-up/UID/KYC (BS_ACAD, BS_KYC checked 13 Dec 2026): referral can be added later only if no inviter yet
    #   (Account & Security > My Referrer); UID under username in Account & Security; app: tap BloFin logo. Liquidation rule unverified.
    #  BingX (B_FEE checked 25 Nov, re-read 1 Dec 2026): 0.02/0.05, VIP discount without a table, funding 00/08/16 UTC+8,
    #   clamp -0.3%..0.3%, liquidation at margin rate <= MMR 0.5% + taker fee rate. X_REG/X_KYC read 8 Dec, B_UID checked 27 Nov.
    xf52, xx52 = V["blofin"], V["bingx"]
    assert (xf52["maker"], xf52["taker"]) == (BF_MAKER, BF_TAKER) == (0.02, 0.06), "BloFin fee in VENUES no longer matches the verified numbers"
    assert (xx52["maker"], xx52["taker"]) == (B_MAKER, B_TAKER) == (0.02, 0.05), "BingX fee in VENUES no longer matches the verified numbers"
    rf52, rx52 = xf52["rebate"], xx52["rebate"]
    bf_m52, bf_t52 = net(BF_MAKER, rf52), net(BF_TAKER, rf52)
    bx_m52, bx_t52 = net(B_MAKER, rx52), net(B_TAKER, rx52)
    assert BF_TAKER > B_TAKER and bf_t52 < bx_t52 and bf_m52 < bx_m52, "after-rebate order changed: rewrite the prose (BloFin cheaper on both sides after rebate)"
    sign52f, sign52x = link(xf52, "guide-blofin-vs-bingx"), link(xx52, "guide-blofin-vs-bingx")
    def s52(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p52(x): return f"{x:.4f}".rstrip("0").rstrip(".") + "%"
    pos52, n52 = 5000, 20
    rows52, diff52 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        lf = pos52 * (BF_MAKER * k + BF_TAKER * (2 - k)) / 100 * n52
        lx = pos52 * (B_MAKER * k + B_TAKER * (2 - k)) / 100 * n52
        f_, x_ = lf * (1 - rf52 / 100), lx * (1 - rx52 / 100)
        diff52.append(x_ - f_)
        rows52 += f"<tr><td>{h}</td><td>{s52(lf)}</td><td>{s52(lx)}</td><td><b>{s52(f_)}</b></td><td>{s52(x_)}</td><td>{s52(x_ - f_)}</td></tr>"
    assert all(d > 0 for d in diff52)
    vol52 = pos52 * 2 * n52
    BF_V1M, BF_V1T = 0.006, 0.05
    body52 = f"""
<h2>The short version</h2>
<p>Read the two price lists and BingX looks cheaper. A standard BingX account pays <b>{pct(B_MAKER)} maker and {pct(B_TAKER)} taker</b> on perpetual futures. A regular BloFin account pays <b>{pct(BF_MAKER)} maker and {pct(BF_TAKER)} taker</b>. Same maker rate, and BloFin charges one basis point more every time you take liquidity.</p>
<p>The rebate turns that around. Through {config['brand']}, {rf52}% of your BloFin futures fees and {rx52}% of your BingX futures fees come back in USDT every Monday. After that, BloFin costs <b>{p52(bf_t52)} per taker fill against {p52(bx_t52)} on BingX</b>, and {p52(bf_m52)} against {p52(bx_m52)} per maker fill. BloFin comes out a hair cheaper on both sides. A hair is the right word: the gap is a few dollars a month for most traders, so most of this guide is about what else should decide it.</p>
<p class="src">Sources: <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin Fee Schedule</a> (checked 12 Dec 2026) and <a href="{B_FEE}" target="_blank" rel="noopener">BingX: Perpetual Futures | Fee Schedule</a> (checked 25 Nov 2026, re-read 1 Dec 2026). We could not re-open either page on 17 Dec 2026, so each figure carries the date we actually read it. The rate shown in your own logged-in order panel always wins.</p>

<h2>Fees side by side</h2>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>BloFin (regular)</td><td>{pct(BF_MAKER)}</td><td>{pct(BF_TAKER)}</td><td>{rf52}%</td><td>{p52(bf_m52)}</td><td>{p52(bf_t52)}</td></tr>
    <tr><td>BingX (standard)</td><td>{pct(B_MAKER)}</td><td>{pct(B_TAKER)}</td><td>{rx52}%</td><td>{p52(bx_m52)}</td><td>{p52(bx_t52)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for new accounts opened through our links.</p>
<p>Both exchanges work the fee out the same way: position value times the rate, charged when you open and again when you close. BloFin's help centre spells it out as contract value × number of contracts × average price, then × fee rate, and says plainly that leverage does not change it. So {s52(250)} of margin at 20x is a {s52(pos52)} position, and a taker fill on it costs {s52(pos52 * BF_TAKER / 100)} on BloFin and {s52(pos52 * B_TAKER / 100)} on BingX before the rebate. After the rebate it is {s52(pos52 * bf_t52 / 100)} against {s52(pos52 * bx_t52 / 100)}. More in <a href="futures-fees-leverage.html">futures fees and leverage</a>.</p>
<p class="src">Fee formula: <a href="{BF_CALC}" target="_blank" rel="noopener">BloFin: How are Futures Transaction Fees Calculated?</a> (dated 15 Jul 2026, checked 12 Dec 2026) and the <a href="{B_FEE}" target="_blank" rel="noopener">BingX fee schedule</a>.</p>

<h2>One month of trading on each</h2>
<p>Take a trader who opens and closes a {s52(pos52)} position {n52} times a month, roughly once per working day. That is {s52(vol52)} of volume: an ordinary retail month, nowhere near VIP territory.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>BloFin list</th><th>BingX list</th><th>BloFin after {rf52}%</th><th>BingX after {rx52}%</th><th>BloFin cheaper by</th></tr></thead>
  <tbody>{rows52}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, VIP tiers and promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>The pattern is worth noticing. BingX's lower taker rate keeps it close when every fill is a market order, and the gap is just {s52(diff52[0])} a month. The more you use limit orders, the more BloFin's bigger rebate counts, up to {s52(diff52[2])} a month when both legs are maker fills. Either way the difference between the exchanges is small next to the difference inside each column: switching from market to limit orders on both legs cuts the BloFin bill from {s52(pos52 * BF_TAKER * 2 / 100 * n52 * (1 - rf52 / 100))} to {s52(pos52 * BF_MAKER * 2 / 100 * n52 * (1 - rf52 / 100))}. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders land on which side.</p>

<h2>VIP tiers: one table you can read, one you can't</h2>
<p>BloFin publishes its whole VIP ladder. VIP 1 drops the rate to {p52(BF_V1M)} maker and {pct(BF_V1T)} taker, and you qualify with any one of three things: 10 million USDT of 30-day futures volume, 1 million USDT of spot volume, or 50,000 USDT in assets on the account. Levels are refreshed daily at 01:00 UTC and the highest tier you meet applies. The asset route is the unusual part. A trader with a large balance but modest volume can reach a lower rate without trading more.</p>
<p>BingX's fee schedule says only that VIP users get a trading fee discount, without listing the levels on that page, so we have not quoted BingX VIP rates. If you already trade at VIP size on BingX, compare the tier you actually hold with BloFin's table rather than using the entry rates here.</p>
<p class="src">VIP tiers: <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin Fee Schedule</a> (checked 12 Dec 2026). BingX wording: <a href="{B_FEE}" target="_blank" rel="noopener">BingX fee schedule</a> (checked 25 Nov 2026).</p>

<h2>Funding and liquidation</h2>
<p>Funding is the payment between long and short holders that keeps a perpetual close to the spot price. It passes from trader to trader rather than to the exchange, so no rebate applies to it on either venue. Here the two exchanges line up exactly: both settle at 00:00, 08:00 and 16:00 in UTC+8, which is 16:00, 00:00 and 08:00 UTC. BloFin's academy adds that you pay or receive nothing if the position is closed before a settlement. BingX's schedule clamps the rate between −0.3% and 0.3% per settlement. At an illustrative 0.01%, a {s52(pos52)} position pays or receives {s52(pos52 * 0.0001)} per settlement. Real rates move far more, and on a position held for days they can outweigh the fee gap above. See <a href="how-funding-fees-work.html">how funding fees work</a>.</p>
<p>On liquidation, BingX's fee page says a position is liquidated when its margin rate falls to the maintenance margin rate (0.5%) plus the taker fee rate, so the cost of the closing fill is built into the trigger. We have not checked BloFin's liquidation rule on its own pages, so we do not describe it here. On any exchange, liquidation is the most expensive way out of a trade, and lower leverage is the simplest way to stay clear of it.</p>
<p class="src">Funding: <a href="{BF_ACAD}" target="_blank" rel="noopener">BloFin Academy: BloFin fee structure</a> (checked 12 Dec 2026) and the <a href="{B_FEE}" target="_blank" rel="noopener">BingX fee schedule</a> (checked 25 Nov 2026).</p>

<h2>So which one?</h2>
<p>On fees alone, BloFin is slightly cheaper after the rebate on every kind of fill: {p52(bf_t52)} against {p52(bx_t52)} per taker fill and {p52(bf_m52)} against {p52(bx_m52)} per maker fill. If you mostly use limit orders, or hold enough on the account to reach BloFin's asset-based VIP 1, the case for BloFin gets a little stronger.</p>
<p>The margin is thin, so let the rest decide. BingX builds copy trading into the same account as its standard perpetuals. BloFin keeps a futures-first product with a fully published fee ladder. Check which of the two serves the country you live in, lists the contracts you actually trade, and how much you are comfortable holding on any one platform. For each venue in depth, read the <a href="blofin-futures-fees.html">BloFin futures fees guide</a> and the <a href="bingx-futures-fees.html">BingX futures fees guide</a>, or see <a href="binance-vs-blofin-futures-fees.html">Binance vs BloFin</a> and <a href="binance-vs-bingx-futures-fees.html">Binance vs BingX</a>. To compare every venue we list, use the <a href="../index.html#venues">exchange ranking</a> or try your own order mix in the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that the exchange serves your country</b><p>BloFin and BingX each decide where they operate; BloFin lists the United States among its restricted locations. Read their terms for your country of residence first.</p></div></li>
  <li><div><b>Open a new account through our link</b><p><a href="{sign52f}" target="_blank" rel="sponsored nofollow noopener">Sign up to BloFin ({rf52}% back)</a> or <a href="{sign52x}" target="_blank" rel="sponsored nofollow noopener">sign up to BingX ({rx52}% back)</a>. The referral travels with the link, so there is nothing to type. The two exchanges differ on fixing a missed referral: BingX says it cannot be changed once the account exists, while BloFin lets you add one later under Account &amp; Security &gt; My Referrer, but only if the account has no inviter yet. Use the link from the start and neither matters. Walkthroughs: <a href="blofin-sign-up.html">BloFin sign-up</a> · <a href="bingx-sign-up.html">BingX sign-up</a>.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, preferably with an authenticator app. On BingX, verification comes first: an unverified account cannot deposit or trade. On BloFin, verification sits under Identification in the avatar menu and mainly raises the 24-hour withdrawal limit.</p></div></li>
  <li><div><b>Copy your UID</b><p>BloFin website: open Account &amp; Security from the avatar menu; the UID sits under your username. BloFin app: tap the BloFin logo on the home screen. BingX website: hover over the profile icon at the top right; BingX app: tap the Profile icon at the upper left. Details: <a href="bingx-uid.html">how to find your BingX UID</a>.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "BloFin + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">BloFin steps from <a href="{BS_ACAD}" target="_blank" rel="noopener">BloFin Academy: How to create a BloFin account</a> and the <a href="{BS_KYC}" target="_blank" rel="noopener">BloFin identity verification FAQ</a> (both checked 13 Dec 2026). BingX steps from <a href="{X_REG}" target="_blank" rel="noopener">How to Download and Sign Up on BingX</a> and <a href="{X_KYC}" target="_blank" rel="noopener">BingX identity verification</a> (both read 8 Dec 2026) and <a href="{B_UID}" target="_blank" rel="noopener">BingX: How to Find My UID?</a> (checked 27 Nov 2026). More: <a href="../exchanges/blofin.html">BloFin referral page</a> · <a href="../exchanges/bingx.html">BingX referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">BloFin and BingX each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs52 = [
        ("Is BloFin or BingX cheaper for futures trading?",
         f"At list price BingX is cheaper for takers ({pct(B_TAKER)} against {pct(BF_TAKER)}) and both charge {pct(B_MAKER)} for makers, from each exchange's own fee page (BloFin checked 12 Dec 2026, BingX 25 Nov 2026). After {config['brand']}'s rebates ({rf52}% on BloFin, {rx52}% on BingX) BloFin is slightly cheaper on both sides: {p52(bf_t52)} against {p52(bx_t52)} per taker fill and {p52(bf_m52)} against {p52(bx_m52)} per maker fill."),
        ("How do you reach a lower VIP fee on BloFin?",
         f"BloFin's VIP 1 ({p52(BF_V1M)} maker, {pct(BF_V1T)} taker) needs any one of: 10 million USDT of 30-day futures volume, 1 million USDT of spot volume, or 50,000 USDT in account assets. Levels refresh daily at 01:00 UTC. BingX says VIP users get a discount but does not list the levels on its fee schedule page."),
        ("Does the rebate cover funding fees on BloFin or BingX?",
         "No. Funding passes between long and short holders, at 00:00, 08:00 and 16:00 UTC+8 on both exchanges, and it is not a fee paid to the exchange. Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="blofin-vs-bingx-futures-fees",
        venue=xf52,
        title=f"BloFin vs BingX Futures Fees 2026: Which Is Cheaper After Rebates? | {config['brand']}",
        h1="BloFin vs BingX: <em>dearer on paper, cheaper after the rebate.</em>",
        crumb="BloFin vs BingX fees",
        desc=(f"BloFin vs BingX futures fees: {pct(BF_MAKER)}/{pct(BF_TAKER)} against {pct(B_MAKER)}/{pct(B_TAKER)}. After "
              f"{rf52}% / {rx52}% rebates BloFin edges ahead. A month in dollars, VIP tiers, funding and how to claim."),
        lede=("BingX has the lower taker fee, BloFin the larger rebate, and after both BloFin is a touch cheaper on every fill. "
              "Here is what that is worth in dollars, and what should decide it instead, with every rate sourced."),
        published="2026-12-17", modified="2026-12-17", checked="25 Nov – 13 Dec 2026",
        keyword="blofin vs bingx",
        body=body52, faqs=faqs52, signup=sign52f,
        side_big=p52(bf_t52), side_label=f"BloFin taker you effectively pay after the {rf52}% rebate (BingX after {rx52}%: {p52(bx_t52)})",
    ))
    # ---- Binance vs BTCC futures fees (2026-12-17 오후, 서이오) -------------------------------------------
    # Target query: "binance vs btcc" / "btcc vs binance fees" (12/17 SERP: crypto.news / capwolf / investingcube sponsored
    #  three-way pieces, BTCC's own academy comparison, TradingView/G2 stubs — none works out the after-rebate split by order mix).
    # No new numbers. 12/17 re-reads of the official pages were blocked again (fetch permission), so each fact keeps its check date:
    #  Binance (BN_FEES upd 2026-05-01, BN_WHAT 2026-01-05, BN_FUND 2026-03-06, all checked 11 Dec 2026): Regular example 0.02/0.05,
    #   BNB -10% on standard USDS-M fees (BNB in the USDS-M futures wallet), commission = notional x rate per fill, funding 8h at
    #   00/08/16 UTC (some 4h; cap/floor -> 1h), close before settlement = no funding, insurance clearance fee on forced liquidation.
    #   Live VIP table unread -> no Binance VIP rates.
    #  BTCC (C_FEE checked 29 Nov 2026): VIP0 0.03/0.055, VIP1 0.025/0.05 at 200 USDT account value OR 500k 30d futures
    #   (OR 100k spot), VIP2 0.022/0.045, any one condition, refresh 17:00 UTC daily; fee on full position value (C_ACAD 2026-07-23);
    #   funding every 8h between traders, not kept by BTCC (C_ACAD2 2026-06-03). BTCC funding clock times, liquidation rule and
    #   UID location not verified -> not stated. Sign-up/KYC from C_REG_AC / C_KYC (read 7-8 Dec 2026).
    xb53, xc53 = V["binance"], V["btcc"]
    assert (xb53["maker"], xb53["taker"]) == (BN_MAKER, BN_TAKER) == (0.02, 0.05), "Binance fee in VENUES no longer matches the verified numbers"
    assert (xc53["maker"], xc53["taker"]) == (C0_M, C0_T) == (0.03, 0.055), "BTCC fee in VENUES no longer matches the verified VIP 0 numbers"
    rb53, rc53 = xb53["rebate"], xc53["rebate"]
    C1_M53, C1_T53 = 0.025, 0.05  # BTCC VIP 1 (C_FEE, checked 29 Nov 2026)
    bn_m53, bn_t53 = net(BN_MAKER, rb53), net(BN_TAKER, rb53)
    bc_m53, bc_t53 = net(C0_M, rc53), net(C0_T, rc53)
    b1_m53, b1_t53 = net(C1_M53, rc53), net(C1_T53, rc53)
    bnb53 = 1 - BN_BNB / 100
    bq_m53, bq_t53 = round(BN_MAKER * bnb53 * (1 - rb53 / 100), 6), round(BN_TAKER * bnb53 * (1 - rb53 / 100), 6)
    assert C0_T > BN_TAKER and C0_M > BN_MAKER, "list-price order changed: rewrite the prose (Binance cheaper on both at list)"
    assert bc_t53 < bn_t53 and bn_m53 < bc_m53, "after-rebate split changed: rewrite the prose (BTCC cheaper taker, Binance cheaper maker)"
    def even53(am, at, bm, bt):  # share of taker fills at which A and B cost the same
        return (bm - am) / ((at - am) - (bt - bm))
    x53 = even53(bn_m53, bn_t53, bc_m53, bc_t53)          # Binance vs BTCC VIP 0
    xq53 = even53(bq_m53, bq_t53, bc_m53, bc_t53)         # Binance with BNB vs BTCC VIP 0
    assert 0 < x53 < 1 and 0 < xq53 < 1 and xq53 > x53
    assert b1_m53 == bn_m53 and b1_t53 < bn_t53, "BTCC VIP 1 vs Binance changed: rewrite the VIP 1 paragraph"
    sign53b, sign53c = link(xb53, "guide-binance-vs-btcc"), link(xc53, "guide-binance-vs-btcc")
    def s53(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p53(x): return f"{x:.4f}".rstrip("0").rstrip(".") + "%"
    def pc53(x): return f"{round(x * 100):.0f}%"
    pos53, n53 = 5000, 20
    rows53, diff53 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        lb = pos53 * (BN_MAKER * k + BN_TAKER * (2 - k)) / 100 * n53
        lc = pos53 * (C0_M * k + C0_T * (2 - k)) / 100 * n53
        b_, c_ = lb * (1 - rb53 / 100), lc * (1 - rc53 / 100)
        diff53.append(b_ - c_)
        who = "BTCC by " + s53(b_ - c_) if b_ > c_ else ("Binance by " + s53(c_ - b_) if c_ > b_ else "Even")
        rows53 += f"<tr><td>{h}</td><td>{s53(lb)}</td><td>{s53(lc)}</td><td>{s53(b_)}</td><td>{s53(c_)}</td><td>{who}</td></tr>"
    assert diff53[0] > 0 and diff53[1] > 0 and diff53[2] < 0, "monthly winners changed: rewrite the prose"
    vol53 = pos53 * 2 * n53
    body53 = f"""
<h2>The short version</h2>
<p>On the price list, Binance is cheaper on both sides. A regular Binance account pays <b>{pct(BN_MAKER)} maker and {pct(BN_TAKER)} taker</b> on USDⓈ-M perpetual futures. A new BTCC account starts at VIP 0, which costs <b>{pct(C0_M)} maker and {pct(C0_T)} taker</b>.</p>
<p>The rebate changes the picture, but only halfway. Through {config['brand']}, {rb53}% of your Binance futures fees and {rc53}% of your BTCC futures fees come back in USDT every Monday. After that, BTCC is cheaper when you take liquidity ({p53(bc_t53)} per taker fill against {p53(bn_t53)} on Binance) and Binance is cheaper when you make it ({p53(bn_m53)} against {p53(bc_m53)}). Which one costs you less depends on how you place orders: if more than about {pc53(x53)} of your fills are taker fills, BTCC comes out ahead. Two small switches, BNB fee payment on Binance and BTCC's VIP 1, can tip it either way, and both are explained below.</p>
<p class="src">Sources: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance: Futures Fee Structure &amp; Fee Calculations</a> (updated 1 May 2026, checked 11 Dec 2026) and <a href="{C_FEE}" target="_blank" rel="noopener">BTCC VIP requirements and fee rates</a> (checked 29 Nov 2026). We could not re-open either page on 17 Dec 2026, so each figure carries the date we actually read it. Binance labels its rates as an example for a regular user, and both exchanges can change them, so the rate in your own logged-in order panel always applies.</p>

<h2>Fees side by side</h2>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>Binance (regular)</td><td>{pct(BN_MAKER)}</td><td>{pct(BN_TAKER)}</td><td>{rb53}%</td><td>{p53(bn_m53)}</td><td>{p53(bn_t53)}</td></tr>
    <tr><td>Binance, fees paid in BNB</td><td>{p53(BN_MAKER * bnb53)}</td><td>{p53(BN_TAKER * bnb53)}</td><td>{rb53}%</td><td>{p53(bq_m53)}</td><td>{p53(bq_t53)}</td></tr>
    <tr><td>BTCC (VIP 0)</td><td>{pct(C0_M)}</td><td>{pct(C0_T)}</td><td>{rc53}%</td><td>{p53(bc_m53)}</td><td>{p53(bc_t53)}</td></tr>
    <tr><td>BTCC (VIP 1)</td><td>{pct(C1_M53)}</td><td>{pct(C1_T53)}</td><td>{rc53}%</td><td>{p53(b1_m53)}</td><td>{p53(b1_t53)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for new accounts opened through our links. The rebate is a share of the fee you actually paid, so with BNB switched on it is {rb53}% of the discounted fee.</p>
<p>Both exchanges charge the fee on the full position value, not on the margin you put up, and both charge it on every fill: once to open and again to close. Binance's help centre describes the commission as notional value times the fee rate, and BTCC's academy makes the same point with a $10,000 position opened at 20x, where the fee is still worked out on the whole $10,000. So {s53(250)} of margin at 20x is a {s53(pos53)} position, and a taker fill on it costs {s53(pos53 * BN_TAKER / 100)} on Binance and {s53(pos53 * C0_T / 100)} on BTCC VIP 0 at list price, or {s53(pos53 * bn_t53 / 100)} against {s53(pos53 * bc_t53 / 100)} after the rebate. More in <a href="futures-fees-leverage.html">futures fees and leverage</a>.</p>
<p class="src">Fee basis: <a href="{BN_WHAT}" target="_blank" rel="noopener">Binance: What fees are generated in futures trading?</a> (updated 5 Jan 2026, checked 11 Dec 2026) and <a href="{C_ACAD}" target="_blank" rel="noopener">BTCC Academy: Binance vs BTCC fee comparison</a> (updated 23 Jul 2026, checked 29 Nov 2026).</p>

<h2>One month of trading on each</h2>
<p>Take a trader who opens and closes a {s53(pos53)} position {n53} times a month, about once per working day. That is {s53(vol53)} of volume, an ordinary retail month. The table uses Binance's regular rate without BNB and BTCC's VIP 0, the two rates a brand-new account sees.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Binance list</th><th>BTCC list</th><th>Binance after {rb53}%</th><th>BTCC after {rc53}%</th><th>Cheaper</th></tr></thead>
  <tbody>{rows53}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, BNB, VIP tiers and promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>The winner flips with the order habit. A trader who uses market orders both ways saves {s53(diff53[0])} a month on BTCC. One who enters with a limit order and exits with a market order or a triggered stop, which is how most people trade, is close to even: BTCC by {s53(diff53[1])}. A patient trader who rests limit orders on both legs saves {s53(-diff53[2])} a month on Binance. None of these gaps is large. The bigger saving sits inside each column: moving from market to limit orders on both legs cuts the bill by roughly half on either exchange. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders count as which.</p>

<h2>The two switches that tip it</h2>
<p><b>BNB on Binance.</b> Binance takes {BN_BNB}% off standard USDⓈ-M futures fees paid in BNB, as long as the BNB sits in your USDⓈ-M futures wallet and covers the fee; otherwise the fee is charged in USDT at the full rate. With BNB and the rebate together, Binance costs {p53(bq_m53)} per maker fill and {p53(bq_t53)} per taker fill. That is cheaper than BTCC VIP 0 unless almost every fill you make is a taker fill (the crossover moves to about {pc53(xq53)}). The catch is that holding BNB means holding a coin whose price moves, so it is a trade-off, not free money.</p>
<p><b>VIP 1 on BTCC.</b> BTCC's VIP table places an account at VIP 1 when it meets any one of three conditions, and the easiest is an account value of 200 USDT. The others are 500,000 USDT of futures volume or 100,000 USDT of spot volume in 30 days. VIP 1 costs {pct(C1_M53)} maker and {pct(C1_T53)} taker, which after the {rc53}% rebate is {p53(b1_m53)} and {p53(b1_t53)}. That matches Binance's {p53(bn_m53)} on maker fills and beats its {p53(bn_t53)} on taker fills, so a BTCC account holding 200 USDT or more costs the same or less than Binance for every order habit, unless you pay Binance fees in BNB. Levels are recalculated daily at 17:00 UTC.</p>
<p>Binance also has VIP levels, but its live tier table is not something we could read on Binance's own pages, so we have not quoted Binance VIP rates. If you already trade at VIP size on Binance, compare your actual tier with BTCC's table rather than using the entry rates here.</p>
<p class="src">BNB discount: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance fee structure FAQ</a> (checked 11 Dec 2026). BTCC tiers: <a href="{C_FEE}" target="_blank" rel="noopener">BTCC VIP page</a> (checked 29 Nov 2026). Our <a href="btcc-futures-fees.html">BTCC futures fees guide</a> lists the first three levels in full.</p>

<h2>Funding and liquidation</h2>
<p>Funding is the payment between long and short holders that keeps a perpetual close to the spot price. It passes from trader to trader, so no rebate applies to it on either exchange. Binance settles by default every 8 hours at 00:00, 08:00 and 16:00 UTC; some contracts run every 4 hours, and a contract whose last funding rate hit its cap or floor moves to hourly settlement. If you close before a settlement time, you neither pay nor receive. BTCC's academy describes funding as a payment every eight hours that the exchange does not keep; we have not confirmed BTCC's settlement clock times, so we do not list them. At an illustrative 0.01%, a {s53(pos53)} position pays or receives {s53(pos53 * 0.0001)} per settlement. Real rates move much more than that, and on a position held for days they can outweigh every fee gap in this guide. See <a href="how-funding-fees-work.html">how funding fees work</a>.</p>
<p>On liquidation, Binance says a forced liquidation carries an insurance clearance fee on top of the loss. We have not checked BTCC's liquidation fee rule on its own pages, so we do not describe it. On any exchange, liquidation is the most expensive way out of a trade, and lower leverage is the simplest way to stay clear of it.</p>
<p class="src">Funding: <a href="{BN_FUND}" target="_blank" rel="noopener">Binance: Introduction to futures funding rates</a> (updated 6 Mar 2026, checked 11 Dec 2026) and <a href="{C_ACAD2}" target="_blank" rel="noopener">BTCC Academy: About BTCC fees</a> (updated 3 Jun 2026, checked 29 Nov 2026).</p>

<h2>So which one?</h2>
<p>On fees alone, it comes down to two questions. Do you mostly take liquidity, and will you keep at least 200 USDT on the account? If yes, BTCC after its {rc53}% rebate is the cheaper of the two. Do you mostly rest limit orders, and are you happy to hold BNB in the futures wallet? Then Binance after its {rb53}% rebate edges it. For the in-between trader the difference is a dollar or two a month.</p>
<p>That is too small to decide on, so let the rest decide. Binance is the bigger venue with more contracts and runs local entities with their own rules in some countries. BTCC is a futures-focused exchange whose fee ladder is published in full. Check which one serves the country you live in, lists the contracts you trade, and how much you want to hold on any one platform. For each venue in depth, read the <a href="binance-futures-fees.html">Binance futures fees guide</a> and the <a href="btcc-futures-fees.html">BTCC futures fees guide</a>, or see <a href="binance-vs-okx-futures-fees.html">Binance vs OKX</a> and <a href="btcc-vs-okx-futures-fees.html">BTCC vs OKX</a>. To compare every venue we list, use the <a href="../index.html#venues">exchange ranking</a> or put your own order mix into the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that the exchange serves your country</b><p>Binance and BTCC each decide where they operate, and Binance has local entities with different rules in some countries. Read their terms for your country of residence first.</p></div></li>
  <li><div><b>Open a new account through our link</b><p><a href="{sign53b}" target="_blank" rel="sponsored nofollow noopener">Sign up to Binance ({rb53}% back)</a> or <a href="{sign53c}" target="_blank" rel="sponsored nofollow noopener">sign up to BTCC ({rc53}% back)</a>. The referral is carried by the link, so there is nothing to type. On BTCC, check that the Referral Code box is already filled before you press Next. A rebate only attaches to a new account, not one you already have. Walkthrough: <a href="btcc-sign-up.html">BTCC sign-up guide</a>.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, preferably with an authenticator app, and complete the identity check the exchange asks for. On BTCC it sits under Account Settings &gt; Identity Verification in the app: an ID document first, then a face check.</p></div></li>
  <li><div><b>Copy your UID</b><p>Binance: the user ID shown in your account profile. BTCC: your account details sit behind the icon at the top left of the app's home screen. If you cannot find either, message us and we will help.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "BTCC + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">BTCC steps from <a href="{C_REG_AC}" target="_blank" rel="noopener">BTCC Academy: How to Register an Account on BTCC</a> (last updated 10 Apr 2026) and <a href="{C_KYC}" target="_blank" rel="noopener">BTCC: What Is KYC Verification</a>, read 7–8 Dec 2026. More: <a href="../exchanges/binance.html">Binance referral page</a> · <a href="../exchanges/btcc.html">BTCC referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Binance and BTCC each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs53 = [
        ("Is Binance or BTCC cheaper for futures trading?",
         f"At list price Binance is cheaper on both sides: {pct(BN_MAKER)} maker and {pct(BN_TAKER)} taker against {pct(C0_M)} and {pct(C0_T)} at BTCC VIP 0 (Binance checked 11 Dec 2026, BTCC 29 Nov 2026, on each exchange's own pages). After {config['brand']}'s rebates ({rb53}% on Binance, {rc53}% on BTCC) BTCC is cheaper per taker fill ({p53(bc_t53)} vs {p53(bn_t53)}) and Binance per maker fill ({p53(bn_m53)} vs {p53(bc_m53)}). If more than about {pc53(x53)} of your fills are taker fills, BTCC costs less overall."),
        ("How do you reach VIP 1 on BTCC?",
         f"BTCC's VIP table lists three routes, and any one is enough: an account value of 200 USDT, 500,000 USDT of futures volume in 30 days, or 100,000 USDT of spot volume in 30 days. VIP 1 costs {pct(C1_M53)} maker and {pct(C1_T53)} taker, or {p53(b1_m53)} and {p53(b1_t53)} after the {rc53}% rebate. Levels refresh daily at 17:00 UTC."),
        ("Does the rebate cover funding fees on Binance or BTCC?",
         "No. Funding passes between long and short holders, every 8 hours by default on both exchanges, and it is not a fee paid to the exchange. Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="binance-vs-btcc-futures-fees",
        venue=xc53,
        title=f"Binance vs BTCC Futures Fees 2026: Which Is Cheaper After Rebates? | {config['brand']}",
        h1="Binance vs BTCC: <em>cheaper to make on one, cheaper to take on the other.</em>",
        crumb="Binance vs BTCC fees",
        desc=(f"Binance vs BTCC futures fees: {pct(BN_MAKER)}/{pct(BN_TAKER)} against {pct(C0_M)}/{pct(C0_T)}. After {rb53}% / {rc53}% "
              "rebates the winner depends on your order mix. A month in dollars, BNB, BTCC VIP 1, funding and how to claim."),
        lede=("Binance has the lower list price, BTCC the larger rebate. After both, BTCC wins on taker fills and Binance on maker fills. "
              "Here is where the line falls, what tips it, and the dollars per month, with every rate sourced."),
        published="2026-12-17", modified="2026-12-17", checked="29 Nov – 11 Dec 2026",
        keyword="binance vs btcc",
        body=body53, faqs=faqs53, signup=sign53c,
        side_big=p53(bc_t53), side_label=f"BTCC VIP 0 taker you effectively pay after the {rc53}% rebate (Binance after {rb53}%: {p53(bn_t53)})",
    ))
    # ---- Binance vs Bitunix futures fees (2026-12-18, 서이오) -----------------------------------------
    # Target query: "binance vs bitunix" / "bitunix vs binance fees" (12/18 SERP: airdropalert, cryptowinrate, iseoptions,
    #  ccwebsite, a Bitget academy piece — feature reviews, none doing the after-rebate maths by order mix).
    # No new numbers. 12/18 re-reads of both official pages were blocked again (fetch permission), so each fact keeps its check date:
    #  Binance (BN_FEES upd 2026-05-01, BN_WHAT 2026-01-05, BN_FUND 2026-03-06, all checked 11 Dec 2026): Regular example 0.02/0.05,
    #   BNB -10% on standard USDS-M fees (BNB in the USDS-M futures wallet), commission = notional x rate per fill, funding 8h at
    #   00/08/16 UTC (some 4h; cap/floor -> 1h), close before settlement = no funding, insurance clearance fee on forced liquidation.
    #  Bitunix (U_FEE upd 2026-09-07, checked 26 Nov 2026): VIP0 0.02/0.06, VIP1 0.02/0.05 on any one of 1,000 USDT balance /
    #   1M 30d futures / 100k 30d spot; fee = amount x rate, on entry and exit. U_TERMS (upd 2026-09-22): funding typically 8h at
    #   UTC+8 00/08/16, some low-liquidity pairs hourly. Sign-up / KYC from U_REG_WEB, U_KYC (read 7 Dec 2026).
    #   Bitunix liquidation fee rule and UID screen not verified -> not stated beyond "open your profile".
    xb54, xu54 = V["binance"], V["bitunix"]
    assert (xb54["maker"], xb54["taker"]) == (BN_MAKER, BN_TAKER) == (0.02, 0.05), "Binance fee in VENUES no longer matches the verified numbers"
    assert (xu54["maker"], xu54["taker"]) == (U_MAKER, U_TAKER) == (0.02, 0.06), "Bitunix fee in VENUES no longer matches the verified VIP 0 numbers"
    rb54, ru54 = xb54["rebate"], xu54["rebate"]
    bn_m54, bn_t54 = net(BN_MAKER, rb54), net(BN_TAKER, rb54)
    bu_m54, bu_t54 = net(U_MAKER, ru54), net(U_TAKER, ru54)
    b1_m54, b1_t54 = net(U1_MAKER, ru54), net(U1_TAKER, ru54)
    bnb54 = 1 - BN_BNB / 100
    bq_m54, bq_t54 = round(BN_MAKER * bnb54 * (1 - rb54 / 100), 6), round(BN_TAKER * bnb54 * (1 - rb54 / 100), 6)
    assert BN_MAKER == U_MAKER and BN_TAKER < U_TAKER, "list-price order changed: rewrite the prose (same maker, Binance cheaper taker)"
    assert bu_m54 < bn_m54 and bn_t54 < bu_t54, "after-rebate split changed: rewrite the prose (Bitunix cheaper maker, Binance cheaper taker)"
    x54 = (bn_m54 - bu_m54) / ((bu_t54 - bu_m54) - (bn_t54 - bn_m54))   # taker share where the two cost the same
    assert 0 < x54 < 1
    assert b1_m54 < bn_m54 and b1_t54 < bn_t54, "Bitunix VIP 1 vs Binance changed: rewrite the VIP 1 paragraph"
    assert abs(bq_m54 - b1_m54) < 1e-9 and abs(bq_t54 - b1_t54) < 1e-9, "BNB vs Bitunix VIP 1 tie changed: rewrite the prose"
    assert abs(bq_m54 - bu_m54) < 1e-9 and bq_t54 < bu_t54, "BNB vs Bitunix VIP 0 changed: rewrite the prose"
    sign54b, sign54u = link(xb54, "guide-binance-vs-bitunix"), link(xu54, "guide-binance-vs-bitunix")
    def s54(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p54(x): return f"{x:.4f}".rstrip("0").rstrip(".") + "%"
    def pc54(x): return f"{round(x * 100):.0f}%"
    pos54, n54 = 5000, 20
    rows54, diff54 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        lb = pos54 * (BN_MAKER * k + BN_TAKER * (2 - k)) / 100 * n54
        lu = pos54 * (U_MAKER * k + U_TAKER * (2 - k)) / 100 * n54
        b_, u_ = lb * (1 - rb54 / 100), lu * (1 - ru54 / 100)
        diff54.append(b_ - u_)
        who = "Bitunix by " + s54(b_ - u_) if b_ > u_ else ("Binance by " + s54(u_ - b_) if u_ > b_ else "Even")
        rows54 += f"<tr><td>{h}</td><td>{s54(lb)}</td><td>{s54(lu)}</td><td>{s54(b_)}</td><td>{s54(u_)}</td><td>{who}</td></tr>"
    assert diff54[0] < 0 and diff54[1] < 0 and diff54[2] > 0, "monthly winners changed: rewrite the prose"
    vol54 = pos54 * 2 * n54
    body54 = f"""
<h2>The short version</h2>
<p>On the price list the two start level on one side and apart on the other. A regular Binance account pays <b>{pct(BN_MAKER)} maker and {pct(BN_TAKER)} taker</b> on USDⓈ-M perpetual futures. A new Bitunix account sits at VIP 0, which costs <b>{pct(U_MAKER)} maker and {pct(U_TAKER)} taker</b>. Same maker rate, and Binance is a basis point cheaper when you take liquidity.</p>
<p>The rebate narrows that gap and flips one side of it. Through {config['brand']}, {rb54}% of your Binance futures fees and {ru54}% of your Bitunix futures fees come back in USDT every Monday. After that, Binance is cheaper per taker fill ({p54(bn_t54)} against {p54(bu_t54)}) and Bitunix is cheaper per maker fill ({p54(bu_m54)} against {p54(bn_m54)}). If more than about {pc54(x54)} of your fills are taker fills, Binance costs less. Two switches change the answer: paying Binance fees in BNB, and holding 1,000 USDT on Bitunix. With both switched on, the two cost exactly the same.</p>
<p class="src">Sources: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance: Futures Fee Structure &amp; Fee Calculations</a> (updated 1 May 2026, checked 11 Dec 2026) and <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix Fees 2026</a> (updated 7 Sep 2026, checked 26 Nov 2026). We could not re-open either page on 18 Dec 2026, so each figure carries the date we actually read it. Binance labels its rates as an example for a regular user, and both exchanges can change their rates, so the rate in your own logged-in order panel always applies.</p>

<h2>Fees side by side</h2>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>Binance (regular)</td><td>{pct(BN_MAKER)}</td><td>{pct(BN_TAKER)}</td><td>{rb54}%</td><td>{p54(bn_m54)}</td><td>{p54(bn_t54)}</td></tr>
    <tr><td>Binance, fees paid in BNB</td><td>{p54(BN_MAKER * bnb54)}</td><td>{p54(BN_TAKER * bnb54)}</td><td>{rb54}%</td><td>{p54(bq_m54)}</td><td>{p54(bq_t54)}</td></tr>
    <tr><td>Bitunix (VIP 0)</td><td>{pct(U_MAKER)}</td><td>{pct(U_TAKER)}</td><td>{ru54}%</td><td>{p54(bu_m54)}</td><td>{p54(bu_t54)}</td></tr>
    <tr><td>Bitunix (VIP 1)</td><td>{pct(U1_MAKER)}</td><td>{pct(U1_TAKER)}</td><td>{ru54}%</td><td>{p54(b1_m54)}</td><td>{p54(b1_t54)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for new accounts opened through our links. The rebate is a share of the fee you actually paid, so with BNB switched on it is {rb54}% of the discounted fee.</p>
<p>Both exchanges work the fee out on the full position value, not on your margin, and both charge it on every fill: once when you open and again when you close. Binance's help centre calls it notional value times the fee rate; Bitunix's fee page puts it as trading amount times fee rate, with the example of a $10,000 position paying $6 at {pct(U_TAKER)} taker. So {s54(250)} of margin at 20x is a {s54(pos54)} position, and a taker fill on it costs {s54(pos54 * BN_TAKER / 100)} on Binance and {s54(pos54 * U_TAKER / 100)} on Bitunix VIP 0 at list price, or {s54(pos54 * bn_t54 / 100)} against {s54(pos54 * bu_t54 / 100)} after the rebate. More in <a href="futures-fees-leverage.html">futures fees and leverage</a>.</p>
<p class="src">Fee basis: <a href="{BN_WHAT}" target="_blank" rel="noopener">Binance: What fees are generated in futures trading?</a> (updated 5 Jan 2026, checked 11 Dec 2026) and <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix Fees 2026</a> (checked 26 Nov 2026).</p>

<h2>One month of trading on each</h2>
<p>Take a trader who opens and closes a {s54(pos54)} position {n54} times a month, about once per working day. That is {s54(vol54)} of volume. The table uses Binance's regular rate without BNB and Bitunix VIP 0, which are the two rates a brand-new account sees.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Binance list</th><th>Bitunix list</th><th>Binance after {rb54}%</th><th>Bitunix after {ru54}%</th><th>Cheaper</th></tr></thead>
  <tbody>{rows54}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, BNB, VIP tiers and promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>Market orders both ways favour Binance by {s54(-diff54[0])} a month. Entering with a limit order and leaving with a market order or a stop, which is how many people trade, is almost a tie: Binance by {s54(-diff54[1])}. Resting limit orders on both legs favours Bitunix by {s54(diff54[2])}. These are small sums next to the saving inside each column, where moving from market orders to limit orders cuts the monthly bill by more than half on either exchange. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders count as which.</p>

<h2>The two switches that change the answer</h2>
<p><b>BNB on Binance.</b> Binance takes {BN_BNB}% off standard USDⓈ-M futures fees paid in BNB, provided the BNB sits in your USDⓈ-M futures wallet and covers the fee; if it does not, the fee is charged in USDT at the full rate. With BNB and the rebate together, Binance costs {p54(bq_m54)} per maker fill and {p54(bq_t54)} per taker fill. That matches Bitunix VIP 0 on maker fills and beats it on taker fills, so with BNB switched on Binance is never the more expensive of the two at entry level. The trade-off: BNB's price moves, which can cost more than the discount saves.</p>
<p><b>VIP 1 on Bitunix.</b> Bitunix sets VIP levels from 30-day spot volume, 30-day futures volume or account balance, and you only need to meet one. The entry to VIP 1 is a <b>1,000 USDT balance</b>, 1,000,000 USDT of futures volume, or 100,000 USDT of spot volume. VIP 1 keeps maker at {pct(U1_MAKER)} and lowers taker to {pct(U1_TAKER)}, which after the {ru54}% rebate is {p54(b1_m54)} and {p54(b1_t54)}. That is cheaper than Binance's regular rate on both sides, whatever your order mix.</p>
<p>Put the two switches together and something unusual happens: Binance with BNB and Bitunix at VIP 1 land on identical effective rates, {p54(bq_m54)} maker and {p54(bq_t54)} taker. At that point fees stop being a reason to choose. Binance also has VIP levels, but we could not read its live tier table on Binance's own pages, so we have not quoted Binance VIP rates here.</p>
<p class="src">BNB discount: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance fee structure FAQ</a> (checked 11 Dec 2026). Bitunix tiers: <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix Fees 2026</a> (checked 26 Nov 2026). Our <a href="bitunix-futures-fees.html">Bitunix futures fees guide</a> lists more of the ladder.</p>

<h2>Funding and liquidation</h2>
<p>Funding is the payment between long and short holders that keeps a perpetual near the spot price. It passes from trader to trader, so no rebate applies to it on either exchange. Binance settles by default every 8 hours at 00:00, 08:00 and 16:00 UTC; some contracts run every 4 hours, and a contract whose last funding rate hit its cap or floor moves to hourly settlement. Bitunix's academy says funding is typically settled every 8 hours at 00:00, 08:00 and 16:00 UTC+8, which is 16:00, 00:00 and 08:00 UTC, with some low-liquidity pairs settling hourly. On both, a positive rate means longs pay shorts. At an illustrative 0.01%, a {s54(pos54)} position pays or receives {s54(pos54 * 0.0001)} per settlement. Real rates move far more than that, and on a position held for days they can outweigh every fee gap in this guide. See <a href="how-funding-fees-work.html">how funding fees work</a>.</p>
<p>On liquidation, Binance says a forced liquidation carries an insurance clearance fee on top of the loss. We have not checked Bitunix's liquidation fee rule on its own pages, so we do not describe it. On any exchange, liquidation is the most expensive way out of a trade, and lower leverage is the simplest way to stay clear of it.</p>
<p class="src">Funding: <a href="{BN_FUND}" target="_blank" rel="noopener">Binance: Introduction to futures funding rates</a> (updated 6 Mar 2026, checked 11 Dec 2026) and <a href="{U_TERMS}" target="_blank" rel="noopener">Bitunix Academy: futures page terms</a> (updated 22 Sep 2026, checked 26 Nov 2026).</p>

<h2>So which one?</h2>
<p>On fees alone there are three cases. If you mostly use market orders and keep a small balance, Binance after its {rb54}% rebate is slightly cheaper. If you mostly rest limit orders, Bitunix after its {ru54}% rebate is. If you will keep 1,000 USDT or more on Bitunix, Bitunix is cheaper on every fill unless you also pay Binance fees in BNB, in which case it is a dead heat. In every case the gap for an ordinary month is a few dollars.</p>
<p>So let the rest decide: which exchange serves the country you live in, lists the contracts you trade, and how much you are willing to keep on any single platform. For each venue in depth, read the <a href="binance-futures-fees.html">Binance futures fees guide</a> and the <a href="bitunix-futures-fees.html">Bitunix futures fees guide</a>, or see <a href="binance-vs-blofin-futures-fees.html">Binance vs BloFin</a> and <a href="blofin-vs-bitunix-futures-fees.html">BloFin vs Bitunix</a>. To compare every venue we list, use the <a href="../index.html#venues">exchange ranking</a> or put your own order mix into the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that the exchange serves your country</b><p>Binance and Bitunix each decide where they operate, and Binance has local entities with different rules in some countries. Read their terms for your country of residence first.</p></div></li>
  <li><div><b>Open a new account through our link</b><p><a href="{sign54b}" target="_blank" rel="sponsored nofollow noopener">Sign up to Binance ({rb54}% back)</a> or <a href="{sign54u}" target="_blank" rel="sponsored nofollow noopener">sign up to Bitunix ({ru54}% back)</a>. The referral is carried by the link, so there is nothing to type. On Bitunix, press Sign Up (top right on the website), enter an email or phone number and a password, then the verification code, and finish with Access Bitunix. A rebate only attaches to a new account, not one you already have. Walkthrough: <a href="bitunix-sign-up.html">Bitunix sign-up guide</a>.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, preferably with an authenticator app, and complete the identity check. Bitunix asks all users to verify: open your profile, choose Identity Verification, then Basic Verification, with a government-issued ID and a face check. Bitunix says reviews usually take from minutes to 24 hours.</p></div></li>
  <li><div><b>Copy your UID</b><p>Binance: the user ID shown in your account profile. Bitunix: open your profile; the UID is the account number shown there. If you cannot find either, message us and we will help.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "Bitunix + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">Bitunix steps from <a href="{U_REG_WEB}" target="_blank" rel="noopener">Bitunix: How to register an account (web)</a> and <a href="{U_KYC}" target="_blank" rel="noopener">Bitunix: How to complete KYC verification</a> (last updated 13 Aug 2026), read 7 Dec 2026. More: <a href="../exchanges/binance.html">Binance referral page</a> · <a href="../exchanges/bitunix.html">Bitunix referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Binance and Bitunix each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs54 = [
        ("Is Binance or Bitunix cheaper for futures trading?",
         f"At list price they share a {pct(BN_MAKER)} maker rate and Binance is cheaper on taker ({pct(BN_TAKER)} against {pct(U_TAKER)} at Bitunix VIP 0; Binance checked 11 Dec 2026, Bitunix 26 Nov 2026, on each exchange's own pages). After {config['brand']}'s rebates ({rb54}% on Binance, {ru54}% on Bitunix) Binance is cheaper per taker fill ({p54(bn_t54)} vs {p54(bu_t54)}) and Bitunix per maker fill ({p54(bu_m54)} vs {p54(bn_m54)}). If more than about {pc54(x54)} of your fills are taker fills, Binance costs less overall."),
        ("How do you reach VIP 1 on Bitunix?",
         f"Meet any one of three conditions: a 1,000 USDT account balance, 1,000,000 USDT of futures volume in 30 days, or 100,000 USDT of spot volume in 30 days. VIP 1 costs {pct(U1_MAKER)} maker and {pct(U1_TAKER)} taker, or {p54(b1_m54)} and {p54(b1_t54)} after the {ru54}% rebate, which is cheaper than Binance's regular rate after its {rb54}% rebate on both sides."),
        ("Does the rebate cover funding fees on Binance or Bitunix?",
         "No. Funding passes between long and short holders, every 8 hours by default on both exchanges, and it is not a fee paid to the exchange. Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="binance-vs-bitunix-futures-fees",
        venue=xu54,
        title=f"Binance vs Bitunix Futures Fees 2026: Which Is Cheaper After Rebates? | {config['brand']}",
        h1="Binance vs Bitunix: <em>a few dollars either way, until you hold 1,000 USDT.</em>",
        crumb="Binance vs Bitunix fees",
        desc=(f"Binance vs Bitunix futures fees: {pct(BN_MAKER)}/{pct(BN_TAKER)} against {pct(U_MAKER)}/{pct(U_TAKER)}. After {rb54}% / {ru54}% "
              "rebates it turns on your order mix. A month in dollars, BNB, Bitunix VIP 1, funding and how to claim."),
        lede=("Binance has the lower taker fee, Bitunix the larger rebate. After both, Binance wins on taker fills and Bitunix on maker fills, "
              "and a 1,000 USDT balance tips it. Here is where the line falls, in dollars, with every rate sourced."),
        published="2026-12-18", modified="2026-12-18", checked="26 Nov – 11 Dec 2026",
        keyword="binance vs bitunix",
        body=body54, faqs=faqs54, signup=sign54u,
        side_big=p54(bu_t54), side_label=f"Bitunix VIP 0 taker you effectively pay after the {ru54}% rebate (VIP 1: {p54(b1_t54)}; Binance after {rb54}%: {p54(bn_t54)})",
    ))
    # ---- Binance vs Gate futures fees (2026-12-18 오후, 서이오) -----------------------------------------
    # Target query: "binance vs gate" / "gate.io vs binance fees" (12/18; OpenSEO credits 28 -> keyword tool skipped).
    # No new numbers. 12/18 re-reads of both official pages were blocked again (fetch permission), so each fact keeps its check date:
    #  Binance (BN_FEES upd 2026-05-01, BN_WHAT 2026-01-05, BN_FUND 2026-03-06, all checked 11 Dec 2026): Regular example 0.02/0.05,
    #   BNB -10% on standard USDS-M fees (BNB in the USDS-M futures wallet), commission = notional x rate per fill, funding 8h at
    #   00/08/16 UTC (some 4h; cap/floor -> 1h), close before settlement = no funding, insurance clearance fee on forced liquidation.
    #  Gate (G_FEES last updated 4 Nov 2026, re-read 1 Dec 2026): VIP0 0.02/0.05, charged on open/close/reduce, unfilled free,
    #   fees payable in GT (no futures GT rate stated -> none used). G_CALC: position value x rate "regardless of leverage",
    #   deducted from position margin. G_VIP: VIP 1 yardsticks 2,000 USD assets / 50 GT / 60,000 USD 30d volume (one-or-all not
    #   stated). G_TRADFI: TradFi perps own schedule from 1 Sep 2026, VIP 0 also 0.02/0.05. G_FUND: 8h contracts 00/08/16 UTC,
    #   4h contracts, 1h when the rate hits its limit. G_UID: web avatar top right -> first row of Personal Information Overview.
    #   Sign-up / KYC from GT_REGW, GT_KYCW (read 10 Dec 2026). Gate liquidation fee rule and Binance/Gate VIP rates not verified.
    xb55, xg55 = V["binance"], V["gate"]
    assert (xb55["maker"], xb55["taker"]) == (BN_MAKER, BN_TAKER) == (0.02, 0.05), "Binance fee in VENUES no longer matches the verified numbers"
    assert (xg55["maker"], xg55["taker"]) == (G_MAKER, G_TAKER) == (0.02, 0.05), "Gate fee in VENUES no longer matches the verified VIP 0 numbers"
    rb55, rg55 = xb55["rebate"], xg55["rebate"]
    assert rb55 == rg55, "rebates now differ: rewrite the prose (written for an equal rebate)"
    bn_m55, bn_t55 = net(BN_MAKER, rb55), net(BN_TAKER, rb55)
    gt_m55, gt_t55 = net(G_MAKER, rg55), net(G_TAKER, rg55)
    bnb55 = 1 - BN_BNB / 100
    bq_m55, bq_t55 = round(BN_MAKER * bnb55 * (1 - rb55 / 100), 6), round(BN_TAKER * bnb55 * (1 - rb55 / 100), 6)
    assert (bn_m55, bn_t55) == (gt_m55, gt_t55), "after-rebate tie broken: rewrite the prose"
    sign55b, sign55g = link(xb55, "guide-binance-vs-gate"), link(xg55, "guide-binance-vs-gate")
    def s55(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p55(x): return f"{x:.4f}".rstrip("0").rstrip(".") + "%"
    pos55, n55 = 5000, 20
    rows55, bnbsave55 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        lst = pos55 * (BN_MAKER * k + BN_TAKER * (2 - k)) / 100 * n55
        after = lst * (1 - rb55 / 100)
        with_bnb = lst * bnb55 * (1 - rb55 / 100)
        bnbsave55.append(after - with_bnb)
        rows55 += f"<tr><td>{h}</td><td>{s55(lst)}</td><td>{s55(after)}</td><td>{s55(after)}</td><td>{s55(with_bnb)}</td></tr>"
    vol55 = pos55 * 2 * n55
    ex55 = 60000
    body55 = f"""
<h2>The short version</h2>
<p>This is the rare comparison where the price lists agree. A regular Binance account pays <b>{pct(BN_MAKER)} maker and {pct(BN_TAKER)} taker</b> on USDⓈ-M perpetual futures. A new Gate account starts at VIP 0, which is also <b>{pct(G_MAKER)} maker and {pct(G_TAKER)} taker</b> on USDT-margined perpetuals. Through {config['brand']}, both come with a {rb55}% rebate paid in USDT every Monday, so after the rebate they still match: <b>{p55(bn_m55)} maker and {p55(bn_t55)} taker</b> on either one.</p>
<p>So the default answer is a tie, and the useful question is what breaks it. On fees, there is one clear lever: Binance takes {BN_BNB}% off standard futures fees paid in BNB, which puts it ahead by a small margin. Gate also lets you pay fees in its own token, GT, but it does not publish a futures GT rate we could quote. Beyond that, the choice comes down to things fees cannot tell you: which exchange serves your country, which contracts you trade, and where you are comfortable keeping money.</p>
<p class="src">Sources: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance: Futures Fee Structure &amp; Fee Calculations</a> (updated 1 May 2026, checked 11 Dec 2026) and <a href="{G_FEES}" target="_blank" rel="noopener">Gate Learn: Gate.com Fees Explained</a> (last updated 4 Nov 2026, checked 1 Dec 2026). We could not re-open either page on 18 Dec 2026, so each figure carries the date we actually read it. Binance labels its rates as an example for a regular user, and both exchanges can change their rates, so the rate in your own logged-in order panel always applies.</p>

<h2>Fees side by side</h2>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>Binance (regular)</td><td>{pct(BN_MAKER)}</td><td>{pct(BN_TAKER)}</td><td>{rb55}%</td><td>{p55(bn_m55)}</td><td>{p55(bn_t55)}</td></tr>
    <tr><td>Binance, fees paid in BNB</td><td>{p55(BN_MAKER * bnb55)}</td><td>{p55(BN_TAKER * bnb55)}</td><td>{rb55}%</td><td>{p55(bq_m55)}</td><td>{p55(bq_t55)}</td></tr>
    <tr><td>Gate (VIP 0)</td><td>{pct(G_MAKER)}</td><td>{pct(G_TAKER)}</td><td>{rg55}%</td><td>{p55(gt_m55)}</td><td>{p55(gt_t55)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for new accounts opened through our links. The rebate is a share of the fee you actually paid, so with BNB switched on it is {rb55}% of the discounted fee.</p>
<p>The fee is worked out the same way on both. Binance's help centre describes it as notional value times the fee rate, charged on every executed order. Gate's help centre puts it as position value times the fee rate, "regardless of leverage", taken from the position margin, and charged when you open, reduce or close a position; an order you cancel or that never fills costs nothing. Gate's own worked example is a {s55(ex55)} position, where a taker fill costs {s55(ex55 * G_TAKER / 100)} and a maker fill {s55(ex55 * G_MAKER / 100)}. At the same rates, that example comes out identical on Binance.</p>
<p>Leverage does not change the rate on either exchange, but it changes the position you open with the same margin. {s55(250)} at 20x is a {s55(pos55)} position, and one taker fill on it costs {s55(pos55 * BN_TAKER / 100)} at list price on either exchange, or {s55(pos55 * bn_t55 / 100)} after the rebate. More in <a href="futures-fees-leverage.html">futures fees and leverage</a>.</p>
<p class="src">Fee basis: <a href="{BN_WHAT}" target="_blank" rel="noopener">Binance: What fees are generated in futures trading?</a> (updated 5 Jan 2026, checked 11 Dec 2026) and <a href="{G_CALC}" target="_blank" rel="noopener">Gate: Futures Trading Fee Calculation</a> (checked 26 Nov 2026).</p>

<h2>One month of trading on each</h2>
<p>Take a trader who opens and closes a {s55(pos55)} position {n55} times a month, roughly once per working day. That is {s55(vol55)} of volume. The first column is what either exchange charges at the entry rate; the next two are after the {rb55}% rebate; the last adds Binance's BNB discount on top.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>List (either)</th><th>Binance after {rb55}%</th><th>Gate after {rg55}%</th><th>Binance + BNB after {rb55}%</th></tr></thead>
  <tbody>{rows55}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, VIP tiers, GT payment and promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>Without BNB the two columns are identical to the cent. With BNB, Binance saves between {s55(bnbsave55[2])} and {s55(bnbsave55[0])} a month in this example, depending on order habit. That is real but small, and it comes with a condition: the BNB has to sit in your USDⓈ-M futures wallet and cover the fee, otherwise Binance charges the fee in USDT at the full rate. BNB's price also moves, which can cost more than the discount saves. The bigger saving sits inside each row: switching from market orders to resting limit orders cuts the bill by more than half on either exchange. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders count as which.</p>

<h2>VIP tiers, GT and the TradFi contracts</h2>
<p>Both exchanges lower fees as an account grows, and neither tier table was something we could quote. Binance keeps its live schedule on a fee-rate page that loads by script and showed us no numbers. Gate's VIP explainer measures tiers against total assets, the 14-day average of GT held and 30-day trading volume, and for VIP 1 lists 2,000 USD of assets, 50 GT, or 60,000 USD of 30-day volume. Gate does not say on that page whether one condition is enough, and it publishes the futures rates per tier as an image, so we have not reproduced them. If you expect to qualify for a tier on either side, compare the live tables after you log in.</p>
<p>Gate's fees article also says fees can be paid in GT, often at a lower rate than the standard one at the same tier. Unlike Binance's {BN_BNB}% BNB discount, it gives no single futures figure, so we leave GT out of the maths. The same caution applies to both tokens: holding them for a fee discount means carrying their price risk.</p>
<p>One difference worth knowing if you trade more than crypto: since 1 September 2026 Gate runs a separate fee schedule for its USDT-margined TradFi perpetuals, which cover stocks, metals, indices, forex and commodities. At VIP 0 that schedule is also {pct(G_MAKER)} / {pct(G_TAKER)}. We have not compared it with any Binance equivalent.</p>
<p class="src">BNB discount: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance fee structure FAQ</a> (checked 11 Dec 2026). Gate: <a href="{G_VIP}" target="_blank" rel="noopener">Gate VIP Trading Fees Discounts Explained</a> (last updated 4 Nov 2026) and <a href="{G_TRADFI}" target="_blank" rel="noopener">Gate TradFi perpetuals fee announcement</a> (26 Aug 2026), both checked 26 Nov 2026. More in our <a href="gate-futures-fees.html">Gate futures fees guide</a>.</p>

<h2>Funding and liquidation</h2>
<p>Funding is the payment between long and short holders that keeps a perpetual close to the spot price. It passes from trader to trader, the exchange takes no cut, and so no rebate applies to it on either side. The schedules line up closely. Binance settles by default every 8 hours at 00:00, 08:00 and 16:00 UTC, some contracts every 4 hours, and a contract whose last funding rate hit its cap or floor moves to hourly settlement. Gate's 8-hour contracts settle at 00:00, 08:00 and 16:00 UTC, its 4-hour contracts every 4 hours, and the interval can switch to one hour when the rate reaches its limit. On both, a positive rate means longs pay shorts, and a position closed before the settlement time pays nothing.</p>
<p>At an illustrative 0.01%, a {s55(pos55)} position pays or receives {s55(pos55 * 0.0001)} per settlement. Real rates move much more than that, and on a position held for days they can easily outweigh the BNB saving above. See <a href="how-funding-fees-work.html">how funding fees work</a>.</p>
<p>On liquidation, Binance says a forced liquidation carries an insurance clearance fee on top of the loss. We have not checked Gate's liquidation fee rule on its own pages, so we do not describe it. On any exchange, liquidation is the most expensive way out of a trade, and lower leverage is the simplest way to stay clear of it.</p>
<p class="src">Funding: <a href="{BN_FUND}" target="_blank" rel="noopener">Binance: Introduction to futures funding rates</a> (updated 6 Mar 2026, checked 11 Dec 2026) and <a href="{G_FUND}" target="_blank" rel="noopener">Gate: Futures Funding Rate and Funding Fee Overview</a> (checked 26 Nov 2026).</p>

<h2>So which one?</h2>
<p>On fees alone: at entry level, with the {rb55}% rebate on both, it is a dead heat. If you are willing to hold BNB in your futures wallet, Binance is a little cheaper. If you plan to qualify for a VIP tier, check both live tables, because that is the one place the answer could move by more than a few dollars a month.</p>
<p>Everything else matters more. Check which exchange is allowed to serve the country you live in, whether it lists the contracts you actually trade, and how much you want to keep on any single platform. For each venue in depth, read the <a href="binance-futures-fees.html">Binance futures fees guide</a> and the <a href="gate-futures-fees.html">Gate futures fees guide</a>, or see <a href="binance-vs-okx-futures-fees.html">Binance vs OKX</a> and <a href="okx-vs-gate-futures-fees.html">OKX vs Gate</a>. To compare every venue we list, use the <a href="../index.html#venues">exchange ranking</a> or try your own order mix in the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that the exchange serves your country</b><p>Binance and Gate each decide where they operate, and both run separate local entities in some countries. Read their terms for your country of residence first.</p></div></li>
  <li><div><b>Open a new account through our link</b><p><a href="{sign55b}" target="_blank" rel="sponsored nofollow noopener">Sign up to Binance ({rb55}% back)</a> or <a href="{sign55g}" target="_blank" rel="sponsored nofollow noopener">sign up to Gate ({rg55}% back)</a>. The referral is carried by the link, so there is nothing to type. On Gate, press Register (top right on the website), choose your country or region of residence and accept the terms, enter an email or phone number, then the verification code, and set a login password. A rebate only attaches to a new account, not one you already have. Walkthrough: <a href="gate-sign-up.html">Gate sign-up guide</a>.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, preferably with an authenticator app, and complete the identity check. On Gate's website, open the avatar at the top right, choose Identification, then Verify Now; the residence, nationality and ID type you enter must match your document. Gate says reviews usually take a few minutes and can take up to one business day.</p></div></li>
  <li><div><b>Copy your UID</b><p>Binance: the user ID shown in your account profile. Gate: on the website, click the avatar at the top right; the UID is the first row of the Personal Information Overview. Step by step: <a href="gate-uid.html">how to find your Gate UID</a>.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "Gate + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">Gate steps from <a href="{GT_REGW}" target="_blank" rel="noopener">Gate: How to register on the web</a> and <a href="{GT_KYCW}" target="_blank" rel="noopener">Gate: identity verification on the web</a> (read 10 Dec 2026), and <a href="{G_UID}" target="_blank" rel="noopener">Gate: How to find my Gate UID</a> (checked 30 Nov 2026). More: <a href="../exchanges/binance.html">Binance referral page</a> · <a href="../exchanges/gate.html">Gate referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Binance and Gate each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs55 = [
        ("Is Binance or Gate cheaper for futures trading?",
         f"At entry level they charge the same: {pct(BN_MAKER)} maker and {pct(BN_TAKER)} taker (Binance regular user, checked 11 Dec 2026; Gate VIP 0, checked 1 Dec 2026, on each exchange's own pages). With {config['brand']}'s {rb55}% rebate on both, they still match at {p55(bn_m55)} maker and {p55(bn_t55)} taker. Paying Binance fees in BNB takes a further {BN_BNB}% off, which brings Binance to {p55(bq_m55)} and {p55(bq_t55)}."),
        ("Does paying fees in GT on Gate work like BNB on Binance?",
         f"Both exchanges let you pay fees in their own token. Binance states a {BN_BNB}% discount on standard USDⓈ-M futures fees paid in BNB. Gate says GT fee payment is often cheaper than the standard rate but gives no single futures figure, so we have not used one. Either way, holding the token means taking on its price risk."),
        ("Does the rebate cover funding fees on Binance or Gate?",
         "No. Funding passes between long and short holders, every 8 hours by default on both exchanges, and it is not a fee paid to the exchange. Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="binance-vs-gate-futures-fees",
        venue=xg55,
        title=f"Binance vs Gate Futures Fees 2026: Same Rates, Same Rebate, One Tiebreaker | {config['brand']}",
        h1="Binance vs Gate: <em>a dead heat on fees, until you hold BNB.</em>",
        crumb="Binance vs Gate fees",
        desc=(f"Binance vs Gate.io futures fees: both {pct(BN_MAKER)} maker / {pct(BN_TAKER)} taker at entry level, both {rb55}% back with us. "
              "A month in dollars, BNB vs GT, VIP tiers, TradFi perps, funding and how to claim."),
        lede=("Binance and Gate publish the same entry-level futures fees, and both carry the same rebate here. "
              "So what actually separates them? The BNB discount, VIP tiers and a few things fees cannot tell you, with every rate sourced."),
        published="2026-12-18", modified="2026-12-18", checked="26 Nov – 11 Dec 2026",
        keyword="binance vs gate",
        body=body55, faqs=faqs55, signup=sign55g,
        side_big=p55(gt_t55), side_label=f"Gate VIP 0 taker you effectively pay after the {rg55}% rebate (Binance the same; with BNB: {p55(bq_t55)})",
    ))
    # ---- Binance sign-up guide (2026-12-19, 서이오) ---------------------------------------------------
    # Target query: "binance sign up" / "binance referral sign up" (no Binance sign-up guide yet; pairs with exchanges/binance.html).
    # Read 19 Dec 2026 on Binance's own pages:
    #  BNS_WEB  FAQ "How to Register on the Binance Website?" (published 2022-07-06, updated 2025-11-24): email/phone, Apple/Google,
    #           Telegram; 6-digit code within 30 minutes; password >= 8 chars, >= 1 uppercase, >= 1 number; final screen shows the
    #           referral auto-filled with a green tick and [Linked] when referred by link, cannot be changed once linked; "Once
    #           registered, you cannot change the account type."
    #  BNS_APP  FAQ "How to Register on the Binance App?" (published 2020-05-06, updated 2025-11-24): Sign up -> Create a Binance
    #           Account -> method; same code/password rules; "If you have no referral code, you can skip this step"; then sent to ID
    #           verification.
    #  BNS_KYC  FAQ "How to Complete Identity Verification for a Personal Account?" (2019-04-23): all new users must complete
    #           [Verified] for deposits, trades and withdrawals; country must match ID; personal info cannot be changed once
    #           confirmed; passport / ID card / driver's licence depending on country; selfie + face check; 10 attempts per day.
    #  BNS_FUT  Binance blog "A 2025 Step-by-Step Guide to Trading on Binance Futures as a Beginner" (2025-05-14): [Open Account],
    #           "You need to pass a quiz to activate your Binance Futures account"; choose USDⓈ-M or COIN-M.
    #  BNS_TRF  FAQ "How to Transfer Funds to the Futures Wallet?" (updated 2026-01-02): [Assets] widget -> [Transfer] -> asset,
    #           amount -> [Confirm]; USDⓈ-M and COIN-M wallets are separate; 30 days inactive and under 1,000 USDT -> funds move
    #           back to Spot automatically.
    #  UID location + 30-day late-bind rule: added 21 Dec 2026 from BN_UID / BN_REFQ (see the Binance UID guide below).
    #  Fees: reuse BN_MAKER/BN_TAKER/BN_BNB (checked 11 Dec 2026, BN_FEES/BN_WHAT).
    BNS_WEB = "https://www.binance.com/en/support/faq/08f314ad219e45fc9b7a27b67801a5c4"
    BNS_APP = "https://www.binance.com/en/support/faq/360042718372"
    BNS_KYC = "https://www.binance.com/en/support/faq/360027287111"
    BNS_FUT = "https://www.binance.com/en/blog/futures/4199062775325595641"
    BNS_TRF = "https://www.binance.com/en/support/articles/360033773532"
    sign56 = link(bn, "guide-binance-signup")
    pos56, n56 = 5000, 20
    keep56 = 1 - rbn / 100
    bnb56 = 1 - BN_BNB / 100
    rt56 = pos56 * BN_TAKER / 100 * 2
    mix56 = pos56 * (BN_MAKER + BN_TAKER) / 100
    mo56, momix56 = rt56 * n56, mix56 * n56
    def usd56(x): return f"${x:,.2f}"
    body56 = f"""
<h2>The short version</h2>
<p>Opening a Binance account is a five-screen job: an email or phone number, a six-digit code, a password, and a final screen where the referral sits. Futures is a separate switch you flip later, after a short quiz and an identity check. Most of the mistakes people make here are not about the form. They are about order: signing up before checking that Binance serves their country, skipping past the referral screen, or sending money to the wrong futures wallet.</p>
<p>This guide follows Binance's own help pages step by step, then shows what {rbn}% of your futures fees back is worth in dollars on a regular account.</p>
<p class="src">Sources: Binance FAQ, <a href="{BNS_WEB}" target="_blank" rel="noopener">How to Register on the Binance Website?</a> and <a href="{BNS_APP}" target="_blank" rel="noopener">How to Register on the Binance App?</a> (both updated 24 Nov 2025), read 19 Dec 2026. Button labels can change after an app update.</p>

<h2>Before you start</h2>
<ul>
  <li><b>Check that Binance serves you.</b> Binance does not operate in every country, and some regions are served by a separate local entity with its own rules and products. Read the terms for your country of residence first. {config['brand']} is not for residents of the Republic of Korea or the United States.</li>
  <li><b>Decide personal or entity.</b> Binance's web guide warns that the account type cannot be changed once you register. Most traders want a personal account.</li>
  <li><b>Have your ID nearby.</b> Binance requires identity verification before you can deposit or trade, so the sign-up only really ends once that is done.</li>
</ul>

<h2>Step 1: create the account</h2>
<p>Open our <a href="{sign56}" target="_blank" rel="sponsored nofollow noopener">Binance sign-up link</a> on the device you will use. The referral travels inside the link, so there is no code to copy.</p>
<ol class="gd-steps">
  <li><div><b>Choose how to register</b><p>Enter an email address or phone number and press Sign Up, or use Continue with Google, Apple or Telegram. In the app, tap Sign up, then Create a Binance Account, then pick a method.</p></div></li>
  <li><div><b>Accept the terms</b><p>Agree to Binance's Terms of Service and Privacy Policy and press Next.</p></div></li>
  <li><div><b>Enter the six-digit code</b><p>Binance sends it by email or text. Its guide says to enter it within 30 minutes.</p></div></li>
  <li><div><b>Set a password</b><p>At least 8 characters with at least one uppercase letter and one number. Use one you have never used anywhere else.</p></div></li>
  <li><div><b>Check the referral screen before you press Next</b><p>Binance's final screen shows the referral. When you arrive through a link, it is filled in for you with a green tick and the word Linked. Do not skip or edit it.</p></div></li>
</ol>

<h2>The referral screen is the one that matters</h2>
<p>Binance's app guide says that if you have no referral code, you can skip that last step. That is true, and it is also where a rebate is most often lost. Binance's guides say a referral cannot be changed once it is linked. If you skipped it, Binance's referral FAQ describes a narrow second chance: within 30 days of registering, with no deposit or trade made yet, among other conditions (<a href="binance-uid.html#late">the full list</a>). So the order matters: arrive through the link, confirm the Linked tick, then continue.</p>
<p>If you already have a Binance account, opening a second one to get a rebate is not the answer; check Binance's terms on multiple accounts first. If you are not sure whether an account you opened recently carries our referral, message us on Telegram before you trade on it and we will check our partner report.</p>

<h2>Step 2: verify your identity</h2>
<p>Binance's verification FAQ is blunt: all new users must complete the Verified level to use deposits, trading and withdrawals. On the website, it starts from the Get verified button on the homepage or from your user centre under Identification.</p>
<ul>
  <li><b>Country of residence first.</b> It has to match your ID document.</li>
  <li><b>Personal details.</b> Binance says these cannot be changed once confirmed, so type your name exactly as it appears on the document.</li>
  <li><b>Document and face check.</b> Most users can choose a passport, national ID card or driver's licence, depending on the country. Photograph the full document (front and back for a card), then take a selfie and complete face verification without a hat, glasses or filters.</li>
</ul>
<p>Binance allows up to 10 attempts a day; after 10 refusals in 24 hours you wait a day. Higher limits sit behind a further level, Verified Plus.</p>
<p class="src">Source: <a href="{BNS_KYC}" target="_blank" rel="noopener">How to Complete Identity Verification for a Personal Account?</a>, read 19 Dec 2026.</p>

<h2>Step 3: secure the account</h2>
<p>Before you deposit, switch on two-factor authentication. An authenticator app is the stronger choice because it does not rely on your mobile carrier; keep its backup key offline. Bookmark the real Binance address and log in only from that bookmark, since fake login pages are a common way accounts are emptied.</p>

<h2>Step 4: open the futures account</h2>
<p>A Binance account does not come with futures switched on. Binance's beginner guide says you go to Futures, click Open Account, and "need to pass a quiz" to activate it. The quiz checks that you understand margin, leverage and liquidation; read the questions rather than guessing through them. You then choose between USDⓈ-M contracts, settled in stablecoins, and COIN-M contracts, settled in the coin itself.</p>
<p>Funding is a separate step. Binance's transfer FAQ says the two futures types do not share a wallet, so to trade USDⓈ-M perpetuals, open the USDⓈ-M trading screen, find the Assets panel and click Transfer, choose the asset and amount, and confirm. One detail worth knowing: if a futures wallet sits inactive for 30 days with under 1,000 USDT in it, Binance moves the funds back to your spot wallet automatically.</p>
<p class="src">Sources: Binance blog, <a href="{BNS_FUT}" target="_blank" rel="noopener">A Step-by-Step Guide to Trading on Binance Futures as a Beginner</a> (14 May 2025), and FAQ, <a href="{BNS_TRF}" target="_blank" rel="noopener">How to Transfer Funds to the Futures Wallet?</a> (updated 2 Jan 2026), both read 19 Dec 2026.</p>

<h2>Step 5: find your UID and register it</h2>
<p>On the website, go to Profile, then Dashboard; the User ID is at the top of the page. In the app, tap the Account Center icon in the top-left corner and it appears above your nickname. The UID identifies the account in our partner report; it cannot be used to log in or move funds. More detail is in <a href="binance-uid.html">how to find your Binance UID</a>.</p>
<p>Send "Binance + your UID" to <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a> on Telegram. We confirm the link within 24 hours. From then on, {rbn}% of the futures trading fees you pay on Binance comes back in USDT every Monday. The minimum payout is 10 USDT; smaller amounts roll into the next week. Never send a password, 2FA code, backup key or API key to anyone, including us.</p>

<h2>What {rbn}% back is worth</h2>
<p>Binance's fee-calculation page uses {pct(BN_MAKER)} maker and {pct(BN_TAKER)} taker for a regular user on USDⓈ-M futures, charged on the full position value every time an order fills. Here is a ${pos56:,} position opened and closed {n56} times in a month:</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Per month</th><th>Market in, market out</th><th>Limit in, market out</th></tr></thead>
  <tbody>
    <tr><td>Fee per round trip</td><td>{usd56(rt56)}</td><td>{usd56(mix56)}</td></tr>
    <tr><td>Fees paid to Binance ({n56} round trips)</td><td>{usd56(mo56)}</td><td>{usd56(momix56)}</td></tr>
    <tr><td>{config['brand']} rebate ({rbn}%)</td><td>+{usd56(mo56 * rbn / 100)}</td><td>+{usd56(momix56 * rbn / 100)}</td></tr>
    <tr class="tot"><td>Net trading cost</td><td>{usd56(mo56 * keep56)}</td><td>{usd56(momix56 * keep56)}</td></tr>
  </tbody>
</table></div>
<p class="src">Regular-user rates from Binance's <a href="{BN_FEES}" target="_blank" rel="noopener">Futures Fee Structure &amp; Fee Calculations</a>, checked 11 Dec 2026. Binance labels these as example rates; the order panel in your account shows the rate that applies. Funding, slippage and VIP discounts are not included. This is arithmetic on costs, not a forecast of anyone's trading.</p>
<p>Paying fees in BNB takes a further {BN_BNB}% off, as long as the BNB sits in your USDⓈ-M futures wallet. With both, the market-in, market-out month above comes to {usd56(mo56 * bnb56 * keep56)}. In rate terms, the rebate alone takes the taker fee you effectively pay from {pct(BN_TAKER)} to <b>{pct(net(BN_TAKER, rbn))}</b>. Our <a href="binance-futures-fees.html">Binance futures fees guide</a> covers the fee formula, BNB discount and funding schedule, and <a href="lowest-futures-fees.html">lowest crypto futures fees, ranked</a> puts Binance next to the other exchanges we list. If you are still choosing, <a href="binance-vs-okx-futures-fees.html">Binance vs OKX</a> and <a href="binance-vs-bitget-futures-fees.html">Binance vs Bitget</a> compare the bills directly.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Perpetual futures are leveraged, and you can lose your whole margin quickly, sometimes in a single move. Binance's quiz exists for a reason. Start small, keep leverage low and only trade money you can afford to lose. A fee rebate lowers your costs; it does not make a losing strategy profitable, and it is not income.</p>
  <p style="margin-top:12px">Binance decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price. {config['brand']} earns a referral commission from Binance and shares part of it with you as the rebate.</p>
</div>
"""
    faqs56 = [
        ("Do I need a referral code to sign up on Binance?",
         f"No. Binance's app guide says you can skip the referral step if you have none. But the {config['brand']} rebate only works on an account that carries our referral, so register through our link: the referral is filled in automatically and shows as Linked on the last sign-up screen. Then send your UID on Telegram."),
        ("Can I change or add a referral on an existing Binance account?",
         "It cannot be changed once it is linked. If no referral is attached, Binance's referral FAQ allows one to be added within 30 days of registration, only on a parent account with no deposit or trading activity yet, plus some identity conditions. If you are unsure whether a recently opened account carries our referral, message us before you deposit or trade on it."),
        ("Do I need to verify my identity to trade futures on Binance?",
         "Yes. Binance's verification FAQ says all new users must complete the Verified level to deposit, trade and withdraw. Futures also needs its own activation: you click Open Account on the futures page and pass a short quiz."),
    ]
    out.append(dict(
        slug="binance-sign-up",
        venue=bn,
        title=f"Binance Sign Up 2026: Register, Verify, Open Futures and Get {rbn}% of Fees Back | {config['brand']}",
        h1="Signing up on Binance, <em>with the referral where it counts.</em>",
        crumb="Binance sign-up guide",
        desc=(f"How to sign up on Binance by email, phone, Google, Apple or Telegram, verify your ID, pass the futures quiz, fund USDⓈ-M "
              f"and get {rbn}% of your futures fees back weekly. Steps from Binance's own help pages."),
        lede=("Five screens to an account, then an ID check, a futures quiz and a wallet transfer. Here is every step as Binance describes it, "
              "and the one screen where a referral is won or lost."),
        published="2026-12-19", modified="2026-12-21", checked="19 Dec 2026 (sign-up steps) · 21 Dec 2026 (UID, late referral) · 11 Dec 2026 (fees)",
        keyword="binance sign up",
        body=body56, faqs=faqs56, signup=sign56,
        side_big=pct(net(BN_TAKER, rbn)), side_label=f"Binance taker you effectively pay after the {rbn}% rebate (standard {pct(BN_TAKER)})",
    ))
    # ---- BTCC vs BloFin futures fees (2026-12-19 오후, 서이오) -------------------------------------------
    # Target query: "btcc vs blofin" / "blofin vs btcc fees" — the two referral brands with the largest search demand on our list
    #  (SEO-INDEX 11/18: blofin referral code 1,000/mo, btcc referral code 110/mo); the last uncovered pair between them.
    # No new numbers. 12/19 re-reads of both official fee pages were blocked (fetch permission), so each fact keeps its check date:
    #  BTCC (C_FEE checked 29 Nov 2026): VIP0 0.03/0.055, VIP1 0.025/0.05 at 200 USDT account value OR 500k 30d futures OR 100k spot,
    #   any one condition, refresh 17:00 UTC daily; fee on full position value (C_ACAD 2026-07-23); funding every 8h between traders,
    #   not kept by BTCC (C_ACAD2 2026-06-03). BTCC funding clock times, liquidation rule and exact UID screen not verified.
    #   Sign-up (Referral Code box) / KYC from C_REG_AC / C_KYC (read 7-8 Dec 2026).
    #  BloFin (BF_FEES, BF_CALC, BF_ACAD checked 12 Dec 2026): Regular 0.02/0.06, VIP1 0.006/0.05 at 10M 30d futures OR 1M spot OR
    #   50K assets, refresh 01:00 UTC; fee = notional x rate, leverage does not change it; funding 00/08/16 UTC+8, none if closed before.
    #   Sign-up/UID/KYC (BS_ACAD, BS_KYC checked 13 Dec 2026): My Referrer only if no inviter; UID under username in Account & Security.
    xc57, xf57 = V["btcc"], V["blofin"]
    assert (xc57["maker"], xc57["taker"]) == (C0_M, C0_T) == (0.03, 0.055), "BTCC fee in VENUES no longer matches the verified VIP 0 numbers"
    assert (xf57["maker"], xf57["taker"]) == (BF_MAKER, BF_TAKER) == (0.02, 0.06), "BloFin fee in VENUES no longer matches the verified numbers"
    rc57, rf57 = xc57["rebate"], xf57["rebate"]
    C1_M57, C1_T57 = 0.025, 0.05      # BTCC VIP 1 (C_FEE, checked 29 Nov 2026)
    BF_V1M57, BF_V1T57 = 0.006, 0.05  # BloFin VIP 1 (BF_FEES, checked 12 Dec 2026)
    c_m57, c_t57 = net(C0_M, rc57), net(C0_T, rc57)
    c1_m57, c1_t57 = net(C1_M57, rc57), net(C1_T57, rc57)
    f_m57, f_t57 = net(BF_MAKER, rf57), net(BF_TAKER, rf57)
    assert C0_T < BF_TAKER and C0_M > BF_MAKER, "list-price split changed: rewrite the prose (BTCC cheaper taker, BloFin cheaper maker at list)"
    assert c_t57 < f_t57 and f_m57 < c_m57, "after-rebate split changed: rewrite the prose"
    assert c1_t57 < f_t57 and f_m57 < c1_m57, "BTCC VIP 1 vs BloFin changed: rewrite the VIP 1 paragraph"
    def even57(am, at, bm, bt):  # share of taker fills at which A and B cost the same
        return (bm - am) / ((at - am) - (bt - bm))
    x57 = even57(f_m57, f_t57, c_m57, c_t57)     # BloFin vs BTCC VIP 0
    x1_57 = even57(f_m57, f_t57, c1_m57, c1_t57)  # BloFin vs BTCC VIP 1
    assert 0 < x1_57 < x57 < 1
    sign57c, sign57f = link(xc57, "guide-btcc-vs-blofin"), link(xf57, "guide-btcc-vs-blofin")
    def s57(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p57(x): return f"{round(x, 6):.4f}".rstrip("0").rstrip(".") + "%"
    def pc57(x): return f"{x * 100:.1f}".rstrip("0").rstrip(".") + "%"
    pos57, n57 = 5000, 20
    rows57, diff57 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        lc = pos57 * (C0_M * k + C0_T * (2 - k)) / 100 * n57
        lf = pos57 * (BF_MAKER * k + BF_TAKER * (2 - k)) / 100 * n57
        c_, f_ = lc * (1 - rc57 / 100), lf * (1 - rf57 / 100)
        diff57.append(f_ - c_)
        who = "BTCC by " + s57(f_ - c_) if f_ > c_ else ("BloFin by " + s57(c_ - f_) if c_ > f_ else "Even")
        rows57 += f"<tr><td>{h}</td><td>{s57(lc)}</td><td>{s57(lf)}</td><td>{s57(c_)}</td><td>{s57(f_)}</td><td>{who}</td></tr>"
    assert diff57[0] > 0 and diff57[1] > 0 and diff57[2] < 0, "monthly winners changed: rewrite the prose"
    vol57 = pos57 * 2 * n57
    body57 = f"""
<h2>The short version</h2>
<p>BTCC and BloFin split the price list between them. A new BTCC account starts at VIP 0, which costs <b>{pct(C0_M)} maker and {pct(C0_T)} taker</b> on perpetual futures. A regular BloFin account pays <b>{pct(BF_MAKER)} maker and {pct(BF_TAKER)} taker</b>. So BTCC is cheaper when you take liquidity with a market order, and BloFin is cheaper when you rest a limit order on the book.</p>
<p>The rebates keep that split in place rather than erasing it. Through {config['brand']}, {rc57}% of your BTCC futures fees and {rf57}% of your BloFin futures fees come back in USDT every Monday. After that, a taker fill costs <b>{p57(c_t57)} on BTCC against {p57(f_t57)} on BloFin</b>, and a maker fill costs {p57(f_m57)} on BloFin against {p57(c_m57)} on BTCC. Put simply: if more than about {pc57(x57)} of your fills are taker fills, BTCC is the cheaper of the two. BTCC's low VIP 1 threshold moves that line a long way.</p>
<p class="src">Sources: <a href="{C_FEE}" target="_blank" rel="noopener">BTCC VIP requirements and fee rates</a> (checked 29 Nov 2026) and the <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin Fee Schedule</a> (checked 12 Dec 2026). We could not re-open either page on 19 Dec 2026, so each figure carries the date we actually read it. Fee tables change, and the rate in your own logged-in order panel always applies.</p>

<h2>Fees side by side</h2>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>BTCC (VIP 0)</td><td>{pct(C0_M)}</td><td>{pct(C0_T)}</td><td>{rc57}%</td><td>{p57(c_m57)}</td><td>{p57(c_t57)}</td></tr>
    <tr><td>BTCC (VIP 1)</td><td>{pct(C1_M57)}</td><td>{pct(C1_T57)}</td><td>{rc57}%</td><td>{p57(c1_m57)}</td><td>{p57(c1_t57)}</td></tr>
    <tr><td>BloFin (regular)</td><td>{pct(BF_MAKER)}</td><td>{pct(BF_TAKER)}</td><td>{rf57}%</td><td>{p57(f_m57)}</td><td>{p57(f_t57)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for new accounts opened through our links.</p>
<p>Both exchanges charge the fee on the full position value, once when you open and again when you close; BloFin's help centre says plainly that leverage does not change it, and BTCC's academy works its example on the whole position too. So {s57(250)} of margin at 20x is a {s57(pos57)} position, and a taker fill on it costs {s57(pos57 * C0_T / 100)} on BTCC VIP 0 and {s57(pos57 * BF_TAKER / 100)} on BloFin at list price, or {s57(pos57 * c_t57 / 100)} against {s57(pos57 * f_t57 / 100)} after the rebate. More in <a href="futures-fees-leverage.html">futures fees and leverage</a>.</p>
<p class="src">Fee basis: <a href="{BF_CALC}" target="_blank" rel="noopener">BloFin: How are Futures Transaction Fees Calculated?</a> (dated 15 Jul 2026, checked 12 Dec 2026) and <a href="{C_ACAD}" target="_blank" rel="noopener">BTCC Academy fee comparison</a> (updated 23 Jul 2026, checked 29 Nov 2026).</p>

<h2>One month of trading on each</h2>
<p>Take a trader who opens and closes a {s57(pos57)} position {n57} times a month, about once per working day. The table uses the two rates a brand-new account sees: BTCC VIP 0 and BloFin regular.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>BTCC list</th><th>BloFin list</th><th>BTCC after {rc57}%</th><th>BloFin after {rf57}%</th><th>Cheaper</th></tr></thead>
  <tbody>{rows57}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, VIP tiers and promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>The answer flips with the order habit. Market orders both ways save {s57(diff57[0])} a month on BTCC. A limit entry with a market exit or a triggered stop, the way most people actually trade, still leans BTCC, by {s57(diff57[1])}. Resting limit orders on both legs reverses it, and BloFin saves {s57(-diff57[2])} a month. None of these gaps is large. The bigger lever sits inside each column: moving from market to limit orders on both legs cuts the bill by roughly half on BTCC and by two thirds on BloFin. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders land on which side.</p>

<h2>BTCC's 200 USDT step, and BloFin's high bar</h2>
<p>The two VIP ladders start in very different places. BTCC moves an account to <b>VIP 1</b> once it meets any one of three conditions: an account value of 200 USDT, 500,000 USDT of futures volume in 30 days, or 100,000 USDT of spot volume in 30 days. Levels are recalculated daily at 17:00 UTC. VIP 1 costs {pct(C1_M57)} maker and {pct(C1_T57)} taker, which after the {rc57}% rebate is {p57(c1_m57)} and {p57(c1_t57)}.</p>
<p>That is a big move against BloFin. At VIP 1, BTCC's maker rate after rebate ({p57(c1_m57)}) is within a thousandth of a percent of BloFin's ({p57(f_m57)}), while the taker gap widens to {p57(c1_t57)} against {p57(f_t57)}. The break-even line drops from about {pc57(x57)} taker fills to about {pc57(x1_57)}: unless nearly every fill you make is a resting limit order, a BTCC account holding 200 USDT costs less than a regular BloFin account.</p>
<p>BloFin's <b>VIP 1</b> is {p57(BF_V1M57)} maker and {pct(BF_V1T57)} taker, but it starts at 10 million USDT of 30-day futures volume, 1 million USDT of spot volume, or 50,000 USDT in assets on the account. Levels refresh daily at 01:00 UTC. For most retail traders that means BloFin's regular rate is the one that applies. Whichever ladder you look at, keep only money you would hold there anyway: a balance on any exchange carries that exchange's risk.</p>
<p class="src">BTCC tiers: <a href="{C_FEE}" target="_blank" rel="noopener">BTCC VIP page</a> (checked 29 Nov 2026). BloFin tiers: <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin Fee Schedule</a> (checked 12 Dec 2026). Our <a href="btcc-futures-fees.html">BTCC futures fees guide</a> and <a href="blofin-futures-fees.html">BloFin futures fees guide</a> list more levels.</p>

<h2>Funding and liquidation</h2>
<p>Funding is the payment between long and short holders that keeps a perpetual close to the spot price. It passes from trader to trader, so no rebate applies to it on either exchange. BloFin settles at 00:00, 08:00 and 16:00 UTC+8 (16:00, 00:00 and 08:00 UTC), and its academy notes that you pay or receive nothing if the position is closed before a settlement. BTCC's academy describes funding as a payment every eight hours that the exchange does not keep; we have not confirmed BTCC's settlement clock times, so we do not list them. At an illustrative 0.01%, a {s57(pos57)} position pays or receives {s57(pos57 * 0.0001)} per settlement. Real rates move far more than that, and on a position held for days they can outweigh every fee gap on this page. See <a href="how-funding-fees-work.html">how funding fees work</a>.</p>
<p>We have not checked either exchange's liquidation fee rule on its own pages, so we do not describe them here. On any exchange, liquidation is the most expensive way out of a trade, and lower leverage is the simplest way to stay clear of it.</p>
<p class="src">Funding: <a href="{BF_ACAD}" target="_blank" rel="noopener">BloFin Academy: BloFin fee structure</a> (checked 12 Dec 2026) and <a href="{C_ACAD2}" target="_blank" rel="noopener">BTCC Academy: About BTCC fees</a> (updated 3 Jun 2026, checked 29 Nov 2026).</p>

<h2>So which one?</h2>
<p>On fees alone, two questions settle it. Do you mostly use market orders and stops, and will you keep at least 200 USDT on the account? Then BTCC, after its {rc57}% rebate, is the cheaper of the two by a clear margin. Do you trade almost entirely with resting limit orders and keep a small balance? Then BloFin, after its {rf57}% rebate, edges it. For the trader in between, the difference is a couple of dollars a month.</p>
<p>That is not much to choose on. Check which exchange serves your country and lists the contracts you trade. For other pairings, see <a href="binance-vs-btcc-futures-fees.html">Binance vs BTCC</a>, <a href="binance-vs-blofin-futures-fees.html">Binance vs BloFin</a>, <a href="btcc-vs-bitunix-futures-fees.html">BTCC vs Bitunix</a> and <a href="blofin-vs-bitunix-futures-fees.html">BloFin vs Bitunix</a>. To compare every venue we list, use the <a href="../index.html#venues">exchange ranking</a> or try your own order mix in the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that the exchange serves your country</b><p>BTCC and BloFin each decide where they operate; BloFin lists the United States among its restricted locations. Read their terms for your country of residence first.</p></div></li>
  <li><div><b>Open a new account through our link</b><p><a href="{sign57c}" target="_blank" rel="sponsored nofollow noopener">Sign up to BTCC ({rc57}% back)</a> or <a href="{sign57f}" target="_blank" rel="sponsored nofollow noopener">sign up to BloFin ({rf57}% back)</a>. The referral travels with the link, so there is nothing to type. On BTCC, check that the Referral Code box is already filled before you press Next. BloFin lets you add a referrer later under Account &amp; Security &gt; My Referrer, but only if the account has no inviter yet. Walkthroughs: <a href="btcc-sign-up.html">BTCC sign-up</a> · <a href="blofin-sign-up.html">BloFin sign-up</a>.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication, preferably with an authenticator app. On BTCC, identity verification sits under Account Settings &gt; Identity Verification in the app: an ID document first, then a face check. On BloFin it sits under Identification in the avatar menu and mainly raises the 24-hour withdrawal limit.</p></div></li>
  <li><div><b>Copy your UID</b><p>BloFin website: open Account &amp; Security from the avatar menu; the UID sits under your username. BloFin app: tap the BloFin logo on the home screen. BTCC: your account details sit behind the icon at the top left of the app's home screen. If you cannot find it, message us and we will help.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "BTCC + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">BTCC steps from <a href="{C_REG_AC}" target="_blank" rel="noopener">BTCC Academy: How to Register an Account on BTCC</a> (last updated 10 Apr 2026) and <a href="{C_KYC}" target="_blank" rel="noopener">BTCC: What Is KYC Verification</a>, read 7–8 Dec 2026. BloFin steps from <a href="{BS_ACAD}" target="_blank" rel="noopener">BloFin Academy: How to create a BloFin account</a> and the <a href="{BS_KYC}" target="_blank" rel="noopener">BloFin identity verification FAQ</a> (both checked 13 Dec 2026). More: <a href="../exchanges/btcc.html">BTCC referral page</a> · <a href="../exchanges/blofin.html">BloFin referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">BTCC and BloFin each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs57 = [
        ("Is BTCC or BloFin cheaper for futures trading?",
         f"It depends on your orders. At list price BTCC VIP 0 is cheaper for takers ({pct(C0_T)} vs {pct(BF_TAKER)}) and BloFin for makers ({pct(BF_MAKER)} vs {pct(C0_M)}), from each exchange's own fee page (BTCC checked 29 Nov 2026, BloFin 12 Dec 2026). After {config['brand']}'s rebates ({rc57}% on BTCC, {rf57}% on BloFin) it is {p57(c_t57)} vs {p57(f_t57)} per taker fill and {p57(c_m57)} vs {p57(f_m57)} per maker fill, so BTCC costs less overall once more than about {pc57(x57)} of your fills are taker fills."),
        ("How do you reach VIP 1 on BTCC or BloFin?",
         f"BTCC: any one of an account value of 200 USDT, 500,000 USDT of 30-day futures volume or 100,000 USDT of 30-day spot volume; VIP 1 is {pct(C1_M57)} maker and {pct(C1_T57)} taker, refreshed daily at 17:00 UTC. BloFin: any one of 10 million USDT of 30-day futures volume, 1 million USDT of spot volume or 50,000 USDT in assets; VIP 1 is {p57(BF_V1M57)} maker and {pct(BF_V1T57)} taker, refreshed daily at 01:00 UTC."),
        ("Does the rebate cover funding fees on BTCC or BloFin?",
         "No. Funding passes between long and short holders, every 8 hours on both exchanges, and it is not a fee paid to the exchange. Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="btcc-vs-blofin-futures-fees",
        venue=xc57,
        title=f"BTCC vs BloFin Futures Fees 2026: Which Is Cheaper After Rebates? | {config['brand']}",
        h1="BTCC vs BloFin: <em>cheaper to take on one, cheaper to make on the other.</em>",
        crumb="BTCC vs BloFin fees",
        desc=(f"BTCC vs BloFin futures fees: {pct(C0_M)}/{pct(C0_T)} against {pct(BF_MAKER)}/{pct(BF_TAKER)}. After {rc57}% / {rf57}% "
              "rebates the winner depends on your order mix. A month in dollars, BTCC's 200 USDT VIP 1, funding and how to claim."),
        lede=("BTCC charges less to take liquidity, BloFin less to make it, and the rebates keep that split. "
              "Here is where the line falls, how BTCC's 200 USDT tier moves it, and the dollars per month, with every rate sourced."),
        published="2026-12-19", modified="2026-12-19", checked="29 Nov – 13 Dec 2026",
        keyword="btcc vs blofin",
        body=body57, faqs=faqs57, signup=sign57c,
        side_big=p57(c_t57), side_label=f"BTCC VIP 0 taker you effectively pay after the {rc57}% rebate (BloFin after {rf57}%: {p57(f_t57)})",
    ))
    # ---- BloFin UID (2026-12-20 오전, 서이오) --------------------------------------------------------------
    # Target query: "blofin uid" / "how to find blofin uid" (BloFin = top referral-demand brand, 'blofin referral code' 1,000/mo;
    #  UID guides existed for OKX/Bitget/BingX/Gate only). OpenSEO credits 28 -> keyword tools skipped.
    # Facts re-read 2026-12-20 on BloFin's own pages:
    #  BF_REG FAQ "How to Register an Account on BloFin?" (dated 28 Jul 2026), section "How to find my user ID (UID)?":
    #   UID = "a unique identifier assigned to each account"; used for "customer support inquiries, security verification,
    #   affiliate programs, and certain transactions". Web: hover [profile avatar] top right -> [Account & Security] -> UID under
    #   username. App: tap the BloFin logo on the homepage -> account overview, UID under username.
    #   My Referrer (Profile -> Account & Security) shows Referrer Nickname / Referrer UID / Referrer's Referral Code.
    #   "Adding an inviter/invitation code is only supported if your account does not already have an inviter."
    #   "Once an invitation code has been successfully applied during registration, it cannot be changed or replaced."
    #  BF_FEES blofin.com/en/fees (no date shown), re-read 2026-12-20: Regular 0.0200/0.0600 (<10M futures AND <1M spot AND <50K
    #   assets); VIP1 0.0060/0.0500 (>=10M futures OR >=1M spot OR >=50K assets); VIP levels updated daily 01:00 UTC.
    #  Funding 00:00/08:00/16:00 UTC+8 from BF_ACAD (checked 12 Dec 2026; 12/20 re-read failed) -> keeps its own date.
    #  Our own referral code is never printed (FEEDBACK 10/29).
    BF_REG = "https://blofin.com/en/support/FAQ/Account-Functions/12788450828687-How-to-Register-an-Account-on-BloFin"
    xf58 = V["blofin"]
    assert (xf58["maker"], xf58["taker"]) == (BF_MAKER, BF_TAKER), "BloFin fee in VENUES no longer matches the verified numbers"
    r58 = xf58["rebate"]
    sign58 = link(xf58, "guide-blofin-uid")
    def s58(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p58(x): return f"{x:.4f}".rstrip("0").rstrip(".") + "%"
    BF_V1M58, BF_V1T58 = 0.006, 0.05
    size58, trips58 = 8000, 25
    habits58 = [("Market in, market out", BF_TAKER * 2), ("Limit in, market out", BF_MAKER + BF_TAKER), ("Limit in, limit out", BF_MAKER * 2)]
    rows58 = "".join(
        f"<tr><td>{h}</td><td>{s58(size58 * rt / 100)}</td><td>{s58(size58 * rt / 100 * trips58)}</td>"
        f"<td>+{s58(size58 * rt / 100 * trips58 * r58 / 100)}</td><td>{s58(size58 * rt / 100 * trips58 * (1 - r58 / 100))}</td></tr>"
        for h, rt in habits58)
    mid58 = size58 * (BF_MAKER + BF_TAKER) / 100 * trips58
    body58 = f"""
<h2>The short version</h2>
<p>Your BloFin UID is the account number BloFin gives every user. On the website, log in, hover over the <b>profile avatar in the top-right corner</b> and click <b>Account &amp; Security</b>; the UID sits <b>directly under your username</b>. In the BloFin app, tap the <b>BloFin logo on the home screen</b> to open the account overview, and the UID is shown under your username there too.</p>
<p>BloFin describes the UID as a unique identifier for each account and lists four uses for it: customer support inquiries, security verification, affiliate programs and certain transactions. The third one is why a rebate service asks for it. The rest of this page covers how to copy it without mistakes, what is and is not safe to send, a BloFin-specific check that tells you whether your referral actually attached, and what {r58}% of your fees back is worth at BloFin's current rates.</p>
<p class="src">Source: BloFin FAQ, <a href="{BF_REG}" target="_blank" rel="noopener">How to Register an Account on BloFin?</a>, section "How to find my user ID (UID)?" (page dated 28 Jul 2026), checked 20 Dec 2026. BloFin updates its interface from time to time; if a button has moved in your version, the help article is the reference.</p>

<h2>How to find your BloFin UID on the website</h2>
<ol class="gd-steps">
  <li><div><b>Log in at blofin.com</b><p>Use the account you trade futures on. If you keep sub-accounts, the main account is the one that matters for a referral, so make sure that is the one you are looking at.</p></div></li>
  <li><div><b>Hover over the profile avatar at the top right</b><p>A menu drops down from the right-hand end of the navigation bar.</p></div></li>
  <li><div><b>Click Account &amp; Security</b><p>This is the same page where you set up two-factor authentication and your anti-phishing code.</p></div></li>
  <li><div><b>Copy the number under your username</b><p>That number is your UID. Select and copy it rather than typing it from the screen.</p></div></li>
</ol>

<h2>How to find your BloFin UID in the app</h2>
<ol class="gd-steps">
  <li><div><b>Open the BloFin app and log in</b><p>Same rule as on the web: check it is the account you want the rebate on.</p></div></li>
  <li><div><b>Tap the BloFin logo on the home screen</b><p>It opens the account overview page.</p></div></li>
  <li><div><b>Read the UID under your username</b><p>Copy it, paste it into a note, and read it back once against the screen before you send it anywhere.</p></div></li>
</ol>
<p style="margin-top:20px">The read-back is not fussiness. One wrong digit points at somebody else's account, and a rebate can only be matched to your trades once the number is exactly right. Pasting is safer than retyping, and a quick look at the last three digits catches most slips.</p>

<h2>Check that your referral attached: My Referrer</h2>
<p>BloFin has a feature most exchanges do not show you. On the website, go to the profile avatar, then <b>Account &amp; Security</b>, then <b>My Referrer</b>. If your account was opened through a referral link, this panel shows the referrer's nickname, the referrer's UID and the referral code that was used. If it is empty, no referrer is attached.</p>
<p>That gives you a two-second test after you register through a referral link: open My Referrer and confirm something is listed there. If you opened your account through our link and the panel is blank, message us before you start trading, so we can look into it while it is still easy to fix.</p>
<p>BloFin's FAQ is also unusually specific about the rules around this panel:</p>
<ul>
  <li><b>An inviter can only be added if there is none.</b> BloFin says adding an inviter or invitation code "is only supported if your account does not already have an inviter".</li>
  <li><b>Once applied, it is permanent.</b> A code applied at registration "cannot be changed or replaced".</li>
</ul>
<p>So if My Referrer already shows someone else, that account stays with them, and a rebate through {config['brand']} would need a new account opened through our link. If it is empty on an older account, ask us on Telegram before doing anything: we will tell you honestly whether that account can show up in our BloFin partner report. We would rather say no up front than have you trade for a month expecting a rebate that never arrives.</p>

<h2>Is it safe to share your BloFin UID?</h2>
<p>A UID is an account number, not a key. It tells someone which account you mean, and BloFin itself uses it for support and affiliate programs. It does not let anyone log in, place an order or withdraw; those need your password, your two-factor codes or an API key. So sending your UID to a service you chose to contact is routine.</p>
<p>The risk is in what tends to come with it. Scammers like to open with a UID to sound official, or ask for the UID first and a "verification code" second. A few simple rules cover nearly every case:</p>
<ul>
  <li><b>Fine to send to a service you chose:</b> the exchange name and the number, for example "BloFin 12345678" with your own UID in place of the example.</li>
  <li><b>Never send to anyone:</b> passwords, 2FA or email codes, API keys or their secrets, seed phrases, or screenshots that show any of them.</li>
  <li><b>Be wary of:</b> anyone who messages you first. {config['brand']} only answers conversations you start with <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a> and will never ask for login details or for you to move funds.</li>
</ul>

<h2>What the rebate is worth on BloFin</h2>
<p>BloFin's fee schedule lists a regular account at <b>{pct(BF_MAKER)} maker</b> and <b>{pct(BF_TAKER)} taker</b> on futures. The fee is charged on the full position value, not on your margin, every time an order fills. A {s58(800)} margin at 10× is a {s58(size58)} position, and the fee is worked out on the {s58(size58)}.</p>
<p>Here is a trader who opens and closes that {s58(size58)} position {trips58} times in a month, under three order habits, and what comes back through {config['brand']}'s {r58}% rebate on BloFin:</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Per round trip</th><th>Fees for {trips58}</th><th>Rebate {r58}%</th><th>Net cost</th></tr></thead>
  <tbody>{rows58}</tbody>
</table></div>
<p class="src">Regular-tier rates {pct(BF_MAKER)} / {pct(BF_TAKER)} from <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin's fee schedule</a>, checked 20 Dec 2026. Funding, slippage and promotions are not included. The table is arithmetic on those two rates, not a forecast of anyone's trading. The rate in your own order panel always applies.</p>
<p>Most traders land near the middle row: a limit order to get in, a market order or a stop to get out. On that habit, {s58(mid58)} of monthly fees returns {s58(mid58 * r58 / 100)}. In rate terms, the rebate takes the taker fee you effectively pay from {pct(BF_TAKER)} to <b>{p58(net(BF_TAKER, r58))}</b>, and the maker fee from {pct(BF_MAKER)} to {p58(net(BF_MAKER, r58))}. You still pay BloFin's normal fee when you trade; the rebate arrives afterwards, in USDT, every Monday.</p>
<p>For scale, BloFin's VIP 1 tier charges {p58(BF_V1M58)} maker and {pct(BF_V1T58)} taker, but it starts at 10 million USDT of futures volume in 30 days, 1 million USDT of spot volume or 50,000 USDT in assets. At the regular tier, the rebate brings the taker fee you effectively pay well under VIP 1's {pct(BF_V1T58)} without any volume target.</p>
<p>Funding is the one cost no rebate touches. BloFin settles it three times a day, at 00:00, 08:00 and 16:00 UTC+8 according to its Academy (checked 12 Dec 2026), and the payment goes between long and short holders rather than to BloFin. For the full fee picture read <a href="blofin-futures-fees.html">BloFin futures fees explained</a>, or try your own size in the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the {r58}% rebate on BloFin</h2>
<ol class="gd-steps">
  <li><div><b>Open a new BloFin account through our link</b><p><a href="{sign58}" target="_blank" rel="sponsored nofollow noopener">Sign up to BloFin ({r58}% back)</a>. The referral travels with the link, so there is nothing to type. Our <a href="blofin-sign-up.html">BloFin sign-up guide</a> walks through the form.</p></div></li>
  <li><div><b>Check My Referrer</b><p>Avatar, Account &amp; Security, My Referrer. Something should be listed. If it is empty, tell us before you trade.</p></div></li>
  <li><div><b>Secure the account</b><p>Turn on two-factor authentication and set an anti-phishing code. Complete identity verification if you want higher withdrawal limits.</p></div></li>
  <li><div><b>Send "BloFin + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your BloFin futures fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p style="margin-top:20px">Still choosing an exchange? The <a href="../index.html#venues">exchange ranking</a> sorts every venue we list by the taker fee left after the rebate. On another exchange, the same lookup is covered in <a href="okx-uid.html">how to find your OKX UID</a>, <a href="bitget-uid.html">your Bitget UID</a>, <a href="bingx-uid.html">your BingX UID</a>, <a href="gate-uid.html">your Gate UID</a> and <a href="binance-uid.html">your Binance UID</a>. For the account itself, see our <a href="../exchanges/blofin.html">BloFin referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Perpetual futures are leveraged and can lose you your whole margin in a single move. Start small, keep leverage low and only trade money you can afford to lose. A fee rebate lowers your costs; it does not make a losing strategy profitable, and it is not income.</p>
  <p style="margin-top:12px">BloFin decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from BloFin and shares part of it with you as the rebate.</p>
</div>
"""
    faqs58 = [
        ("Where do I find my BloFin UID?",
         "On the website, hover over the profile avatar in the top-right corner and click Account & Security; the UID is under your username. In the app, tap the BloFin logo on the home screen to open the account overview, where the UID is shown under your username. These steps are from BloFin's own FAQ, checked 20 December 2026."),
        ("How do I check whether my BloFin account has a referrer?",
         "Go to the profile avatar, then Account & Security, then My Referrer. It shows the referrer's nickname, UID and referral code if one is attached, and nothing if not. BloFin says an inviter can only be added when the account has none, and that a code applied at registration cannot be changed or replaced."),
        ("Is it safe to share my BloFin UID?",
         f"Yes, with a service you chose to contact. BloFin uses the UID for support, security checks and affiliate programs, and on its own it cannot be used to log in, trade or withdraw. Never share your password, 2FA or email codes, API keys or seed phrase. {config['brand']} only needs the exchange name and your UID."),
    ]
    out.append(dict(
        slug="blofin-uid",
        venue=xf58,
        title=f"How to Find Your BloFin UID (App & Web) and Claim a {r58}% Fee Rebate | {config['brand']}",
        h1="Your BloFin UID: <em>where it is, and how to check your referral.</em>",
        crumb="Find your BloFin UID",
        desc=(f"Find your BloFin UID on the website or app in under a minute, check your referrer under My Referrer, "
              f"what is safe to share, and how the UID gets {r58}% of your BloFin futures fees back every week."),
        lede=("Website: profile avatar, then Account & Security, and the UID is under your username. App: tap the BloFin logo. "
              f"Plus the My Referrer check most traders never use, and what {r58}% back is worth."),
        published="2026-12-20", modified="2026-12-20", checked="20 Dec 2026 (UID steps, fees) · 12 Dec 2026 (funding)",
        keyword="blofin uid",
        body=body58, faqs=faqs58, signup=sign58,
        side_big=p58(net(BF_TAKER, r58)), side_label=f"BloFin taker you effectively pay after the {r58}% rebate (standard {pct(BF_TAKER)})",
    ))

    # ---- BloFin vs Gate futures fees (2026-12-20 오후, 서이오) ---------------------------------------------------
    # Target query: "blofin vs gate" / "gate vs blofin fees" — BloFin is the referral brand with the largest search demand
    #  (SEO-INDEX: blofin referral code 1,000/mo) and Gate was the last listed major venue without a BloFin pairing.
    # No new numbers. 12/20 PM re-reads of the Gate and BloFin fee pages were blocked by fetch permission, so each fact keeps
    #  the date it was actually read:
    #  Gate (G_FEES checked 26 Nov 2026): VIP 0 perpetuals 0.02/0.05; fee on open, reduce and close, unfilled/cancelled = no fee;
    #   G_CALC: fee = position value x rate "regardless of leverage", taken from position margin. G_FUND: 8h contracts settle
    #   00/08/16 UTC, positive = longs pay shorts, Gate charges no fee, interval can switch to 1h at the rate limit.
    #   G_TRADFI: TradFi perps own schedule from 1 Sep 2026, VIP 0 also 0.02/0.05. Gate futures VIP rates are an image -> not used.
    #   UID: G_UID (checked 30 Nov 2026). Sign-up/KYC: GT_REGW / GT_KYCW (read 10 Dec 2026); no referral-field wording on Gate's
    #   pages -> the text only says the link carries it and to message us if unsure.
    #  BloFin (BF_FEES re-read 20 Dec 2026 AM for blofin-uid): Regular 0.02/0.06, VIP1 0.006/0.05 at 10M 30d futures OR 1M spot
    #   OR 50K assets; BF_CALC leverage does not change the fee; BF_ACAD funding 00/08/16 UTC+8 (checked 12 Dec 2026).
    xf59, xg59 = V["blofin"], V["gate"]
    assert (xf59["maker"], xf59["taker"]) == (BF_MAKER, BF_TAKER) == (0.02, 0.06), "BloFin fee in VENUES no longer matches the verified numbers"
    assert (xg59["maker"], xg59["taker"]) == (G_MAKER, G_TAKER) == (0.02, 0.05), "Gate fee in VENUES no longer matches the verified numbers"
    rf59, rg59 = xf59["rebate"], xg59["rebate"]
    BF_V1M59, BF_V1T59 = 0.006, 0.05
    f_m59, f_t59 = net(BF_MAKER, rf59), net(BF_TAKER, rf59)
    g_m59, g_t59 = net(G_MAKER, rg59), net(G_TAKER, rg59)
    assert G_TAKER < BF_TAKER and G_MAKER == BF_MAKER, "list prices changed: rewrite the prose (Gate cheaper taker, same maker)"
    assert g_t59 < f_t59 and f_m59 < g_m59, "after-rebate split changed: rewrite the prose"
    x59 = (g_m59 - f_m59) / ((f_t59 - f_m59) - (g_t59 - g_m59))  # taker share at which both cost the same
    assert 0 < x59 < 0.5
    sign59f, sign59g = link(xf59, "guide-blofin-vs-gate"), link(xg59, "guide-blofin-vs-gate")
    def s59(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    def p59(x): return f"{round(x, 6):.4f}".rstrip("0").rstrip(".") + "%"
    def pc59(x): return f"{x * 100:.0f}%"
    pos59, n59 = 5000, 20
    rows59, diff59 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        lf = pos59 * (BF_MAKER * k + BF_TAKER * (2 - k)) / 100 * n59
        lg = pos59 * (G_MAKER * k + G_TAKER * (2 - k)) / 100 * n59
        f_, g_ = lf * (1 - rf59 / 100), lg * (1 - rg59 / 100)
        diff59.append(f_ - g_)
        who = "Gate by " + s59(f_ - g_) if f_ > g_ else ("BloFin by " + s59(g_ - f_) if g_ > f_ else "Even")
        rows59 += f"<tr><td>{h}</td><td>{s59(lf)}</td><td>{s59(lg)}</td><td>{s59(f_)}</td><td>{s59(g_)}</td><td>{who}</td></tr>"
    assert diff59[0] > 0 and diff59[1] > 0 and diff59[2] < 0, "monthly winners changed: rewrite the prose"
    body59 = f"""
<h2>The short version</h2>
<p>On paper, Gate is the cheaper of the two. Both exchanges charge <b>{pct(G_MAKER)}</b> to a maker on a new account, but Gate's entry-level taker fee is <b>{pct(G_TAKER)}</b> against BloFin's <b>{pct(BF_TAKER)}</b>. Every market order, every stop that fires, costs a little less on Gate.</p>
<p>The rebates narrow that gap and flip one side of it. Through {config['brand']}, {rf59}% of your BloFin futures fees and {rg59}% of your Gate futures fees come back in USDT every Monday. After that, a taker fill costs <b>{p59(g_t59)} on Gate against {p59(f_t59)} on BloFin</b>, while a maker fill costs {p59(f_m59)} on BloFin against {p59(g_m59)} on Gate. The line falls at roughly <b>one taker fill in three</b>: if more than about {pc59(x59)} of your fills take liquidity, Gate costs less; below that, BloFin does.</p>
<p class="src">Sources: <a href="{G_FEES}" target="_blank" rel="noopener">Gate Learn: Gate.com Fees Explained</a> (checked 26 Nov 2026) and the <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin Fee Schedule</a> (checked 20 Dec 2026). We could not re-open the Gate page today, so its figure carries the date we read it. The rate in your own logged-in order panel always applies.</p>

<h2>Fees side by side</h2>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>BloFin (regular)</td><td>{pct(BF_MAKER)}</td><td>{pct(BF_TAKER)}</td><td>{rf59}%</td><td>{p59(f_m59)}</td><td>{p59(f_t59)}</td></tr>
    <tr><td>Gate (VIP 0)</td><td>{pct(G_MAKER)}</td><td>{pct(G_TAKER)}</td><td>{rg59}%</td><td>{p59(g_m59)}</td><td>{p59(g_t59)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Rebate shares are {config['brand']}'s current terms for new accounts opened through our links.</p>
<p>The fee works the same way on both. It is charged on the full position value each time an order fills, when you open and again when you close or reduce, and leverage does not change it. Gate's help centre says the fee is calculated on position value "regardless of leverage", and BloFin's FAQ makes the same point. So {s59(250)} of margin at 20x is a {s59(pos59)} position, and a taker fill on it costs {s59(pos59 * BF_TAKER / 100)} on BloFin and {s59(pos59 * G_TAKER / 100)} on Gate at list price, or {s59(pos59 * f_t59 / 100)} against {s59(pos59 * g_t59 / 100)} after the rebate. On Gate, an order you cancel or that never fills costs nothing. More in <a href="futures-fees-leverage.html">futures fees and leverage</a>.</p>
<p class="src">Fee basis: <a href="{G_CALC}" target="_blank" rel="noopener">Gate Help Center: Futures Trading Fee Calculation</a> (checked 26 Nov 2026) and <a href="{BF_CALC}" target="_blank" rel="noopener">BloFin: How are Futures Transaction Fees Calculated?</a> (dated 15 Jul 2026, checked 12 Dec 2026).</p>

<h2>One month of trading on each</h2>
<p>Take a trader who opens and closes a {s59(pos59)} position {n59} times a month, roughly once per working day. The table uses the rates a brand-new account sees on each exchange.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>BloFin list</th><th>Gate list</th><th>BloFin after {rf59}%</th><th>Gate after {rg59}%</th><th>Cheaper</th></tr></thead>
  <tbody>{rows59}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, VIP tiers and promotions are not included. The table shows costs only and says nothing about whether those trades would make or lose money.</p>
<p>Gate wins the first two rows and BloFin the third, and none of the gaps is large: {s59(diff59[0])} a month for a trader who uses market orders both ways, {s59(diff59[1])} for the common limit-in, market-out habit, and {s59(-diff59[2])} the other way for someone who only rests limit orders. The bigger number is inside each column. Moving both legs from market to limit orders cuts the bill by more than half on Gate and by two thirds on BloFin, before any rebate. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains which orders land on which side.</p>

<h2>Where the VIP ladders start</h2>
<p>BloFin publishes its full futures ladder as text. <b>VIP 1</b> costs {p59(BF_V1M59)} maker and {pct(BF_V1T59)} taker, and an account reaches it by meeting any one of three conditions: 10 million USDT of futures volume in 30 days, 1 million USDT of spot volume, or 50,000 USDT in assets. Levels are recalculated every day at 01:00 UTC. For most retail traders, that puts VIP 1 out of reach, so the regular rate in the table above is the one that applies.</p>
<p>Gate's VIP levels depend on assets, average GT holdings and 30-day volume, but its futures VIP rates are published as an image that we could not read reliably, so we do not quote them here. Gate also runs a separate fee schedule for its TradFi perpetuals (contracts on stocks, metals, indices, forex and commodities) since 1 September 2026; at VIP 0 it is the same {pct(G_MAKER)} / {pct(G_TAKER)}. One thing holds on both exchanges: the rebate is a share of the fee you actually pay, so a lower VIP rate means a smaller rebate in dollars but a lower total cost.</p>
<p class="src">BloFin tiers: <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin Fee Schedule</a> (checked 20 Dec 2026). Gate tiers: <a href="{G_VIP}" target="_blank" rel="noopener">Gate VIP Trading Fees Discounts Explained</a> and <a href="{G_TRADFI}" target="_blank" rel="noopener">Gate TradFi fee announcement</a> (checked 26 Nov 2026). Full detail in our <a href="blofin-futures-fees.html">BloFin futures fees guide</a> and <a href="gate-futures-fees.html">Gate futures fees guide</a>.</p>

<h2>Funding: same clock, no rebate</h2>
<p>Funding is the payment between long and short holders that keeps a perpetual close to the spot price. Neither exchange keeps it, so no rebate applies to it. The two schedules line up: Gate settles 8-hour contracts at 00:00, 08:00 and 16:00 UTC, and BloFin settles at 00:00, 08:00 and 16:00 UTC+8, which is 16:00, 00:00 and 08:00 UTC. On Gate, a positive rate means longs pay shorts, and BloFin notes that a position closed before settlement pays or receives nothing. Gate adds that some contracts settle every 4 hours, and that the interval can move to 1 hour when the rate hits its limit.</p>
<p>At an illustrative 0.01%, a {s59(pos59)} position pays or receives {s59(pos59 * 0.0001)} per settlement. Real rates move far more than that, and on a position held for days, funding can outweigh every fee gap on this page. See <a href="how-funding-fees-work.html">how funding fees work</a>.</p>
<p class="src">Funding: <a href="{G_FUND}" target="_blank" rel="noopener">Gate Help Center: Futures Funding Rate and Funding Fee Overview</a> (checked 26 Nov 2026) and <a href="{BF_ACAD}" target="_blank" rel="noopener">BloFin Academy: BloFin fee structure</a> (checked 12 Dec 2026).</p>

<h2>So which one?</h2>
<p>On fees alone, one question settles it: how often do you hit the market? If you trade with market orders, or let stops close most of your positions, Gate after its {rg59}% rebate is the cheaper of the two. If you work almost entirely with resting limit orders on both legs, BloFin after its {rf59}% rebate edges it. For a trader somewhere in between, the gap is a dollar or two a month.</p>
<p>That is a small number to choose on. Gate lists one of the widest ranges of altcoin perpetuals, which matters more than a few cents per trade if the contract you want only exists on one of them. Check which exchange serves your country first. For other pairings, see <a href="blofin-vs-bitunix-futures-fees.html">BloFin vs Bitunix</a>, <a href="blofin-vs-okx-futures-fees.html">BloFin vs OKX</a>, <a href="bitunix-vs-gate-futures-fees.html">Bitunix vs Gate</a> and <a href="binance-vs-gate-futures-fees.html">Binance vs Gate</a>, or every venue at once in the <a href="lowest-futures-fees.html">lowest futures fees ranking</a> and the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that the exchange serves your country</b><p>BloFin and Gate each decide where they operate, and Gate asks for your country or region of residence on its first registration screen. Read each exchange's terms for where you live before you start.</p></div></li>
  <li><div><b>Open a new account through our link</b><p><a href="{sign59f}" target="_blank" rel="sponsored nofollow noopener">Sign up to BloFin ({rf59}% back)</a> or <a href="{sign59g}" target="_blank" rel="sponsored nofollow noopener">sign up to Gate ({rg59}% back)</a>. The referral travels with the link, so there is nothing to type. On BloFin you can confirm it afterwards under Account &amp; Security &gt; My Referrer. Walkthroughs: <a href="blofin-sign-up.html">BloFin sign-up</a> · <a href="gate-sign-up.html">Gate sign-up</a>.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication. On Gate's website, identity verification starts from the avatar at the top right, then Identification, then Verify Now; on BloFin it sits under Identification in the avatar menu.</p></div></li>
  <li><div><b>Copy your UID</b><p>BloFin website: Account &amp; Security in the avatar menu; the UID is under your username. BloFin app: tap the BloFin logo on the home screen. Gate website: click your avatar at the top right; the UID is the first row of Personal Information Overview. Gate app: tap your avatar at the top left, then the top of the page to open User Center. Step by step: <a href="blofin-uid.html">BloFin UID</a> · <a href="gate-uid.html">Gate UID</a>.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "Gate + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key. We will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">Gate steps from <a href="{GT_REGW}" target="_blank" rel="noopener">Gate: How to register on the web</a> and <a href="{GT_KYCW}" target="_blank" rel="noopener">Gate: identity verification on the web</a> (read 10 Dec 2026) and <a href="{G_UID}" target="_blank" rel="noopener">Gate: How to find my Gate UID</a> (checked 30 Nov 2026). BloFin steps from <a href="{BF_REG}" target="_blank" rel="noopener">BloFin: How to Register an Account</a> (checked 20 Dec 2026). More: <a href="../exchanges/blofin.html">BloFin referral page</a> · <a href="../exchanges/gate.html">Gate referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can lose you money quickly and can wipe out your whole margin. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Start with low leverage and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">BloFin and Gate each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs59 = [
        ("Is BloFin or Gate cheaper for futures trading?",
         f"At list price Gate is: both charge {pct(G_MAKER)} maker, and Gate's VIP 0 taker is {pct(G_TAKER)} against BloFin's {pct(BF_TAKER)} (Gate checked 26 Nov 2026, BloFin 20 Dec 2026). After {config['brand']}'s rebates ({rf59}% on BloFin, {rg59}% on Gate) a taker fill costs {p59(f_t59)} on BloFin and {p59(g_t59)} on Gate, and a maker fill {p59(f_m59)} and {p59(g_m59)}. Gate costs less once more than about {pc59(x59)} of your fills are taker fills."),
        ("Does leverage change the trading fee on BloFin or Gate?",
         f"No. Both charge the fee on the full position value, not on your margin. A {s59(pos59)} position pays the same fee whether it is opened with {s59(500)} at 10x or {s59(250)} at 20x."),
        ("Does the rebate cover funding fees on BloFin or Gate?",
         "No. Funding passes between long and short holders and neither exchange keeps it, so it is not a trading fee and is not rebated. Both settle 8-hour contracts three times a day."),
    ]
    out.append(dict(
        slug="blofin-vs-gate-futures-fees",
        venue=xg59,
        title=f"BloFin vs Gate Futures Fees 2026: Which Is Cheaper After Rebates? | {config['brand']}",
        h1="BloFin vs Gate: <em>Gate for market orders, BloFin for patient limits.</em>",
        crumb="BloFin vs Gate fees",
        desc=(f"BloFin vs Gate futures fees: {pct(BF_MAKER)}/{pct(BF_TAKER)} against {pct(G_MAKER)}/{pct(G_TAKER)}. After {rf59}% / {rg59}% "
              "rebates, where the line falls, a month in dollars, VIP tiers, funding and how to claim."),
        lede=("Same maker fee, cheaper taker on Gate. The rebates leave BloFin ahead only for traders who almost never hit the market. "
              "Here is where the line falls, with every rate sourced and dated."),
        published="2026-12-20", modified="2026-12-20", checked="26 Nov – 20 Dec 2026",
        keyword="blofin vs gate",
        body=body59, faqs=faqs59, signup=sign59g,
        side_big=p59(g_t59), side_label=f"Gate VIP 0 taker you effectively pay after the {rg59}% rebate (BloFin after {rf59}%: {p59(f_t59)})",
    ))
    # ---- Binance UID (2026-12-21, 서이오) ------------------------------------------------------------------
    # Target query: "binance uid" / "how to find binance uid". OpenSEO credits 28 -> keyword tools skipped.
    # Read 21 Dec 2026 on Binance's own pages:
    #  BN_UID  "How to Find My Binance User ID (BUID)?" (published 2021-08-16, updated 2025-11-24). Web: [Profile] - [Dashboard],
    #          "You'll see your User ID at the top of the page." App: [Account Center] icon top left, "User ID above your nickname".
    #          "The Binance ID or UID is a unique identifier assigned to each account." Needed for customer support. No digit count.
    #  BN_REFQ "FAQ on Binance Standard Referral Mode" (updated 2026-09-29; served copy dated 16 Dec 2026). Late bind only if ALL: KYC not
    #          used on another account in past 180 days; no existing referral; parent account; within 30 days of registration; no
    #          deposit or trading activity; not flagged as wash trader. "once the referral relationship has been established, it
    #          cannot be changed or removed." Sub-account commissions go to the master account's referrer. Close-and-reopen for
    #          referral benefits -> Binance may terminate commissions. No referee-side "who referred me" view described.
    #  BN_VER  "What Is Binance Verify?" (published 2025-04-30; served copy dated 3 Dec 2026).
    #  Fees: reuse BN_MAKER/BN_TAKER/BN_BNB (checked 11 Dec 2026). 12/21 re-read not permitted -> keeps its own date.
    BN_UID = "https://www.binance.com/en/support/faq/how-to-find-my-binance-user-id-buid-e23f61cafb5a4307bfb32506bd39f89d"
    BN_REFQ = "https://www.binance.com/en-NZ/support/faq/detail/6233094e540b4ea4ac50387d1518911b"
    BN_VER = "https://www.binance.com/en/support/faq/detail/c3108d940718424091a9f6cc7d3ce896"
    sign60 = link(bn, "guide-binance-uid")
    size60, trips60 = 10000, 15
    keep60, bnb60 = 1 - rbn / 100, 1 - BN_BNB / 100
    def s60(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    habits60 = [("Market in, market out", BN_TAKER * 2), ("Limit in, market out", BN_MAKER + BN_TAKER), ("Limit in, limit out", BN_MAKER * 2)]
    rows60 = "".join(
        f"<tr><td>{h}</td><td>{s60(size60 * rt / 100)}</td><td>{s60(size60 * rt / 100 * trips60)}</td>"
        f"<td>+{s60(size60 * rt / 100 * trips60 * rbn / 100)}</td><td>{s60(size60 * rt / 100 * trips60 * keep60)}</td></tr>"
        for h, rt in habits60)
    mid60 = size60 * (BN_MAKER + BN_TAKER) / 100 * trips60
    body60 = f"""
<h2>The short version</h2>
<p>On the Binance website, log in and go to <b>Profile</b>, then <b>Dashboard</b>. Your User ID is at the top of the page. In the app, tap the <b>Account Center icon in the top-left corner</b>; the User ID is shown <b>above your nickname</b>.</p>
<p>Binance uses three names for the same number: User ID, UID and BUID (Binance User ID). It describes it as "a unique identifier assigned to each account" and asks for it when you contact customer support. A rebate service needs it for a similar reason, to know which account is yours.</p>
<p>Finding the number takes a minute. The part that catches people out is whether a referral is attached to the account behind it, because Binance gives you only a short window to fix that. We cover both below.</p>
<p class="src">Source: Binance FAQ, <a href="{BN_UID}" target="_blank" rel="noopener">How to Find My Binance User ID (BUID)?</a> (updated 24 Nov 2025), read 21 Dec 2026. Menus can move after an app update; if yours looks different, that page is the reference.</p>

<h2>How to find your Binance UID on the website</h2>
<ol class="gd-steps">
  <li><div><b>Log in to your account</b><p>Type the address yourself or use a bookmark. Search ads and links in messages are where fake login pages tend to turn up.</p></div></li>
  <li><div><b>Go to Profile, then Dashboard</b><p>This is your account overview, not the futures trading screen.</p></div></li>
  <li><div><b>Copy the User ID at the top of the page</b><p>Select and copy it. Retyping a long number is how digits get swapped.</p></div></li>
</ol>

<h2>How to find your Binance UID in the app</h2>
<ol class="gd-steps">
  <li><div><b>Tap the Account Center icon</b><p>It is in the top-left corner.</p></div></li>
  <li><div><b>Look above your nickname</b><p>The User ID is printed there.</p></div></li>
  <li><div><b>Copy it and check the last few digits</b><p>Paste it into a note and compare it with the screen. One wrong digit points to somebody else's account.</p></div></li>
</ol>

<h2>Send the main account's UID, not a sub-account's</h2>
<p>If you split your trading across sub-accounts, use the UID of the main account. Binance's referral FAQ says commissions from a sub-account's trading are credited to the master account's referrer, so the referral lives with the main account. Tell us if you trade on sub-accounts and we will check how they appear in our report before you rely on it.</p>

<h2 id="late">Signed up without a referral? You may have 30 days</h2>
<p>This rule is easy to miss, and it comes with a deadline. If you forgot the referral at registration, Binance says you can still attach one afterwards, but only when <b>every one</b> of these is true:</p>
<ul>
  <li>You registered within the last <b>30 days</b>.</li>
  <li>The account has made <b>no deposit and no trade</b>.</li>
  <li>No referral is attached to it already.</li>
  <li>It is a parent account, not a sub-account.</li>
  <li>Your identity verification has not been used on another Binance account in the past 180 days.</li>
  <li>Binance has not flagged the account for wash trading.</li>
</ul>
<p style="margin-top:20px">So one small deposit is enough to close the door. If you opened a Binance account this month and have not funded it, message us first and deposit second.</p>
<p>The rule in the other direction is absolute. In Binance's words, "once the referral relationship has been established, it cannot be changed or removed." If your account already belongs to another referrer, we cannot move it. Closing it and opening a new one is not a workaround either: Binance reserves the right to cut off the commission on accounts reopened for referral benefits, and that commission is what pays a rebate.</p>
<p class="src">Source: Binance, <a href="{BN_REFQ}" target="_blank" rel="noopener">Frequently Asked Questions on Binance Standard Referral Mode</a> (updated 29 Sep 2026), read 21 Dec 2026 from a copy saved on 16 Dec 2026. Binance can change these conditions, so check the page before you act on them.</p>

<h2>Can you see who referred you?</h2>
<p>There is one moment when it is easy. When you register through a referral link, the last sign-up screen shows the referral filled in with a green tick and the word Linked. Take a screenshot. After that, the Binance help pages we read explain how a referrer sees the accounts they invited, but not how you look up your own referrer.</p>
<p>The practical answer is to let us check from our side. Send your UID and we look for it in our Binance partner report. If it is there, you are set. If it is not, we will say so, and you will know before you have paid a month of fees.</p>

<h2>Is it safe to share your Binance UID?</h2>
<p>Yes, with someone you chose to contact. A UID says which account you mean. It is not a password, and nobody can log in, trade or withdraw with it alone. Treat it like an email address: fine to give out for a reason, not something to post in public chats, where it helps a scammer sound as if they already know your account.</p>
<ul>
  <li><b>Fine to send us:</b> "Binance" and the number. Nothing else is needed.</li>
  <li><b>Never send anyone:</b> your password, email or 2FA codes, API keys, a seed phrase, or a screenshot that shows any of them.</li>
  <li><b>Be suspicious of:</b> "Binance support" that messages you first and quotes your UID as proof. Binance has a free lookup tool, Binance Verify, where you paste a link, email address, phone number or social handle and see whether it is official. You do not need to log in to use it.</li>
</ul>
<p>{config['brand']} is an independent rebate site, not part of Binance. We only answer conversations you start with <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, and we never ask for login details or for you to move funds.</p>
<p class="src">Source: Binance FAQ, <a href="{BN_VER}" target="_blank" rel="noopener">What Is Binance Verify?</a> (30 Apr 2025), read 21 Dec 2026 from a copy saved on 3 Dec 2026.</p>

<h2>What the UID is worth: {rbn}% of your futures fees</h2>
<p>Binance's fee-calculation page uses <b>{pct(BN_MAKER)} maker</b> and <b>{pct(BN_TAKER)} taker</b> for a regular user on USDⓈ-M futures. The fee applies to the full position, not your margin: {s60(size60 / 10)} at 10× is a {s60(size60)} position, and you pay on the {s60(size60)} when you open and again when you close.</p>
<p>Here is that position opened and closed {trips60} times in a month:</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Per round trip</th><th>Fees for {trips60}</th><th>Rebate {rbn}%</th><th>Net cost</th></tr></thead>
  <tbody>{rows60}</tbody>
</table></div>
<p class="src">Regular-user rates from Binance's <a href="{BN_FEES}" target="_blank" rel="noopener">Futures Fee Structure &amp; Fee Calculations</a>, checked 11 Dec 2026. Binance labels them as example rates; the order panel in your account shows the rate that applies to you. Funding, slippage and VIP discounts are not included. This is arithmetic on costs, not a forecast of anyone's trading.</p>
<p>In the middle row, a limit order in and a market order out, {s60(mid60)} of fees becomes {s60(mid60 * keep60)}. Put as a rate, the taker fee you effectively pay drops from {pct(BN_TAKER)} to <b>{pct(net(BN_TAKER, rbn))}</b>. Paying fees in BNB takes a further {BN_BNB}% off USDⓈ-M futures fees, which brings the same month to {s60(mid60 * bnb60 * keep60)}. You still pay Binance's normal fee on each trade; the rebate comes back afterwards.</p>
<p>Funding is separate. It passes between long and short holders, so no rebate applies to it. Our <a href="binance-futures-fees.html">Binance futures fees guide</a> covers the schedule, and the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a> runs the numbers on your own size.</p>

<h2>How to sign up and register your UID</h2>
<ol class="gd-steps">
  <li><div><b>Open a Binance account through our link</b><p><a href="{sign60}" target="_blank" rel="sponsored nofollow noopener">Sign up to Binance ({rbn}% back)</a>. Look for the Linked tick on the last screen. The <a href="binance-sign-up.html">Binance sign-up guide</a> covers each step, the ID check and the futures quiz.</p></div></li>
  <li><div><b>Copy your UID</b><p>Website: Profile, Dashboard. App: Account Center icon, top left.</p></div></li>
  <li><div><b>Send "Binance + your UID" on Telegram before you deposit</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Asking before the first deposit keeps the 30-day option open if something did not link.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your Binance futures fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll into the next week.</p></div></li>
</ol>
<p style="margin-top:20px">Not set on Binance? The <a href="../index.html#venues">exchange ranking</a> sorts every venue we list by the taker fee left after the rebate, and our <a href="../exchanges/binance.html">Binance referral page</a> has the account details in one place. Other exchanges have their own lookup: <a href="okx-uid.html">OKX UID</a>, <a href="bitget-uid.html">Bitget UID</a>, <a href="bingx-uid.html">BingX UID</a>, <a href="blofin-uid.html">BloFin UID</a> and <a href="gate-uid.html">Gate UID</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Perpetual futures are leveraged, and you can lose your whole margin in a single move. Start small, keep leverage low and only trade money you can afford to lose. A fee rebate lowers your costs; it does not make a losing strategy profitable, and it is not income.</p>
  <p style="margin-top:12px">Binance decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from Binance and shares part of it with you as the rebate.</p>
</div>
"""
    faqs60 = [
        ("Where do I find my Binance UID?",
         "On the website, log in and go to Profile, then Dashboard; the User ID is at the top of the page. In the app, tap the Account Center icon in the top-left corner and the User ID is shown above your nickname. These steps are from Binance's own FAQ, read 21 December 2026."),
        ("Is a Binance UID the same as a BUID or a referral ID?",
         "UID, User ID and BUID are the same thing: the number that identifies your account. A referral ID or code is different. It identifies the person who invited you and is entered at registration. To claim a rebate, you send your own UID."),
        ("Can I add a referral to a Binance account I already opened?",
         "Only in a narrow case. Binance's referral FAQ says the account must be less than 30 days old, a parent account, with no deposit or trade and no existing referral, plus conditions on identity verification and wash trading. Once a referral is attached, it cannot be changed or removed."),
    ]
    out.append(dict(
        slug="binance-uid",
        venue=bn,
        title=f"Binance UID: How to Find It in the App & on the Web | {config['brand']}",
        h1="Your Binance UID: <em>where it is, and the 30-day rule behind it.</em>",
        crumb="Find your Binance UID",
        desc=(f"Find your Binance UID (BUID) in the app or on the web, see the 30-day window to add a missed referral, "
              f"and get {rbn}% of your futures fees back."),
        lede=("Website: Profile, then Dashboard. App: the Account Center icon, top left. Then check one thing that is easy to miss: "
              "whether a referral is attached to the account."),
        published="2026-12-21", modified="2026-12-21", checked="21 Dec 2026 (UID steps, referral rules) · 11 Dec 2026 (fees)",
        keyword="binance uid",
        body=body60, faqs=faqs60, signup=sign60,
        side_big=pct(net(BN_TAKER, rbn)), side_label=f"Binance taker you effectively pay after the {rbn}% rebate (standard {pct(BN_TAKER)})",
    ))
    # ---- Crypto liquidation fees, 8 exchanges (2026-12-21, 서이오) --------------------------------------------
    # Target query: "crypto liquidation fee" / "liquidation fee crypto futures". OpenSEO credits 28 -> keyword tools skipped.
    # All read 21 Dec 2026 on the exchanges' own help pages:
    #  L_BTCC  "[Updated on November 13, 2026]": 1.2% on listed BTC/ETH/XRP/SOL/DOGE contracts, 1.5% all others; USDT-margined fee =
    #          liquidation quantity x liquidation price x rate; goes to insurance fund; rate can change without notice. No worked example.
    #  L_OKX   (updated 5 Oct 2026; copy saved 16 Dec): liquidation fee = taker rate of tier + clearance fee = maintenance margin at trigger;
    #          net proceeds to security fund; manual close avoids both; warning at 300%, trigger <=100%; mark price only.
    #  L_BN1   (updated 5 Jan 2026): Insurance Clearance Fee = notional x rate, not charged if bankrupt. Rate is on the trading-rules page,
    #          which could NOT be read -> no current rate stated. L_BN2: keep margin ratio below 80%; mark price trigger.
    #  L_BX    (dated 27 Mar 2023): closing fee at taker rate of VIP level; isolated example 10 ETH @1,000, 10x, MMR 0.4%.
    #  L_GT    (dated 25 Mar 2022; copy saved 26 Oct 2026): "Liquidation Fee Rate" 0.075% inside formulas; surplus -> insurance fund.
    #  L_BG    (updated 16 Dec 2025): liquidation fee rate 0.0006 cross + isolated; base/recipient not stated.
    #  L_BF1/2 (FAQ updated 14 Jul 2026): fee mentioned, no rate; mark price. L_UX (updated 28 May 2026): no liquidation fee mentioned.
    L_BTCC = "https://www.btcc.com/en-US/support-center/detail/25537056593817"
    L_OKX = "https://www.okx.com/help/forced-liquidation-faq"
    L_BN1 = "https://www.binance.com/en/support/faq/detail/98488a516eb84e3eb34605683dffd554"
    L_BN2 = "https://www.binance.com/en-BH/support/faq/binance-futures-liquidation-protocols-360033525271"
    L_BX = "https://bingx.com/en/support/articles/16934295548441-perpetualfuturesforcedliquidationrules"
    L_GT = "https://www.gate.com/help/futures/perpetual/22159/liquidation-process"
    L_BG = "https://www.bitget.com/support/articles/12560603813276"
    L_BF1 = "https://support.blofin.com/hc/en-us/articles/9049306063247-Forced-Liquidation-Rules"
    L_BF2 = "https://blofin.com/en/support/FAQ/Futures-Trading/13818424447503-Liquidation-FAQ"
    L_UX = "https://www.bitunix.com/hub/helpcenter/article/forced-liquidation-in-futures-trading-and-its-calculation-rules?id=151"
    x61 = V["bingx"]
    assert (x61["maker"], x61["taker"]) == (B_MAKER, B_TAKER) == (0.02, 0.05), "BingX fee in VENUES no longer matches the verified numbers"
    r61 = x61["rebate"]
    sign61 = link(x61, "guide-liquidation-fees")
    def s61(x):
        x = round(x + 1e-9, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    n61 = 10000
    # BingX's own isolated example: 10 ETH long at 1,000, 10x -> 1,000 USDT margin, liquidation price 904
    m61, q61, e61 = 1000, 10, 1000
    def exit61(px):
        loss, fee = (e61 - px) * q61, px * q61 * B_TAKER / 100
        return loss, fee, m61 - loss - round(fee + 1e-9, 2)
    ex_rows61 = "".join(
        f"<tr><td>{lab}</td><td>{s61(exit61(px)[0])}</td><td>{s61(exit61(px)[1])}</td><td>{s61(exit61(px)[2])}</td></tr>"
        for lab, px in [("You close at 950", 950), ("You close at 905", 905)])
    mth61 = n61 * (B_MAKER + B_TAKER) / 100 * 20
    body61 = f"""
<h2>The short version</h2>
<p>A liquidation fee is what an exchange charges when it force-closes your futures position. There is no standard rate. On the help pages we read, it runs from the ordinary taker rate, about 0.05% of the position, up to <b>1.2% or 1.5%</b> on BTCC. OKX charges the taker rate <b>plus</b> whatever maintenance margin was left on the position.</p>
<p>On a {s61(n61)} position, that is the difference between about {s61(n61 * 0.05 / 100)} and {s61(n61 * 1.2 / 100)}. Neither figure includes the trading loss, which is nearly always the bigger number.</p>
<p>The useful part is that you can usually avoid this fee. It applies when the exchange closes the trade. If you close it yourself first, you pay a normal trading fee.</p>

<h2>Liquidation fees on eight exchanges</h2>
<p>We read each exchange's own page on 21 December 2026. Where a page gives no number, the table says so.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Exchange</th><th>What its page says</th><th>On {s61(n61)}</th></tr></thead>
  <tbody>
    <tr><td><a href="{L_BX}" target="_blank" rel="noopener">BingX</a></td><td>Taker rate for your VIP level ({pct(B_TAKER)} standard)</td><td>{s61(n61 * B_TAKER / 100)}</td></tr>
    <tr><td><a href="{L_BG}" target="_blank" rel="noopener">Bitget</a></td><td>0.06% liquidation fee rate, cross and isolated</td><td>{s61(n61 * 0.06 / 100)}</td></tr>
    <tr><td><a href="{L_GT}" target="_blank" rel="noopener">Gate</a></td><td>0.075%, shown inside its formulas (page dated 2022)</td><td>{s61(n61 * 0.075 / 100)}</td></tr>
    <tr><td><a href="{L_OKX}" target="_blank" rel="noopener">OKX</a></td><td>Taker rate for your tier, plus the maintenance margin at the moment of liquidation</td><td>{s61(n61 * 0.05 / 100)} + maintenance margin</td></tr>
    <tr><td><a href="{L_BTCC}" target="_blank" rel="noopener">BTCC</a></td><td>1.2% on its main BTC, ETH, SOL, XRP and DOGE contracts, 1.5% on the rest</td><td>{s61(n61 * 1.2 / 100)} or {s61(n61 * 1.5 / 100)}</td></tr>
    <tr><td><a href="{L_BN1}" target="_blank" rel="noopener">Binance</a></td><td>Position value × a rate set per contract</td><td>Rate not on the page</td></tr>
    <tr><td><a href="{L_BF1}" target="_blank" rel="noopener">BloFin</a></td><td>Mentions a liquidation fee without a rate</td><td>Not stated</td></tr>
    <tr><td><a href="{L_UX}" target="_blank" rel="noopener">Bitunix</a></td><td>No liquidation fee mentioned</td><td>Not stated</td></tr>
  </tbody>
</table></div>
<p class="src">Read 21 Dec 2026; the OKX text is a copy saved on 16 Dec and the Gate text one saved on 26 Oct. The dollar column is our arithmetic on the value at liquidation. Bitget and Gate do not spell out the base, so we assume position value. The {pct(0.05)} used for OKX is its entry-level taker rate, checked 1 Dec 2026. "Not stated" does not mean free.</p>
<p>Three rows need a closer look:</p>
<ul>
  <li><b>BTCC.</b> The formula for USDT contracts is liquidation quantity × liquidation price × rate, and the money goes to the insurance fund. BTCC adds that it can change the rate without telling users. BTCC's ordinary fees are a separate matter, covered in our <a href="btcc-futures-fees.html">BTCC futures fees guide</a>, but the liquidation rate is a strong reason to use a stop there.</li>
  <li><b>OKX.</b> The second charge, the "liquidation clearance fee", is easy to miss. It grows with your position tier, so larger positions lose more. As an illustration only, a 0.5% maintenance rate on {s61(n61)} would be {s61(n61 * 0.005)} on top of the taker fee.</li>
  <li><b>Binance.</b> It calls the charge an Insurance Clearance Fee and says it is not taken if the position is already bankrupt after liquidation. The current rate sits on its trading rules page, which we could not open, so check it there for your contract.</li>
</ul>

<h2>Why a small rate can still cost your whole margin</h2>
<p>A low percentage does not mean a cheap liquidation. BingX, Gate and BloFin take the position over at the <b>bankruptcy price</b>, the price at which your margin is fully used up, even if the market is still slightly better than that. The difference goes to the insurance fund, not to you.</p>
<p>BingX publishes a worked example. A trader is long 10 ETH from 1,000 USDT at 10× in isolated mode, so the margin is 1,000 USDT. Liquidation triggers at 904. The system takes the position over at a bankruptcy price of about 900.45. The realized loss is 995.50 USDT, the closing fee is 4.50 USDT, and the margin is at zero. If the engine then fills at 902, the extra 15.50 USDT goes to the insurance fund.</p>
<p>Now compare that with closing the same trade by hand. The first two rows are our own arithmetic at BingX's {pct(B_TAKER)} taker rate:</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Exit</th><th>Trading loss</th><th>Closing fee</th><th>Margin left</th></tr></thead>
  <tbody>{ex_rows61}
    <tr class="tot"><td>Liquidated at 904</td><td>$995.50</td><td>$4.50</td><td>$0</td></tr>
  </tbody>
</table></div>
<p class="src">Liquidation row from BingX's <a href="{L_BX}" target="_blank" rel="noopener">Forced Liquidation Rules</a> (dated 27 Mar 2023; maintenance margin 0.4%), read 21 Dec 2026. The opening fee, funding and slippage are left out, and 1 USDT is treated as $1. An example of costs, not a trading plan.</p>
<p>The fee line barely changes, at {s61(exit61(905)[1])} against $4.50. What changes is the margin you keep: {s61(exit61(905)[2])} by closing one dollar before the liquidation price, and {s61(exit61(950)[2])} by accepting the loss about halfway down.</p>

<h2>What sets off a liquidation</h2>
<p>Your position is closed when the margin behind it no longer covers the <b>maintenance margin</b>, the minimum the exchange requires. Two details surprise people.</p>
<p>First, the trigger is usually the <b>mark price</b>, not the last traded price on your chart. OKX, Binance and BloFin all say so. BloFin's reason is to reduce unnecessary liquidations caused by short-lived volatility.</p>
<p>Second, fees can be part of the test. BingX adds the closing fee to the maintenance margin when it works out your risk, and BloFin's formula does the same with a transaction fee. A higher taker rate therefore brings liquidation slightly closer. We show the effect in <a href="futures-fees-leverage.html">how leverage changes your futures fees</a>.</p>
<p>You may not lose the whole position at once. OKX steps larger futures positions down by two tiers at a time and checks again after each step. Gate reduces in batches and stops once your margin level recovers.</p>
<p class="src">Sources: <a href="{L_OKX}" target="_blank" rel="noopener">OKX: Forced liquidation FAQ</a> (updated 5 Oct 2026), <a href="{L_BN2}" target="_blank" rel="noopener">Binance Futures Liquidation Protocols</a>, <a href="{L_BF2}" target="_blank" rel="noopener">BloFin: Liquidation FAQ</a> (updated 14 Jul 2026), all read 21 Dec 2026.</p>

<h2>How to avoid paying it</h2>
<ul>
  <li><b>Close it yourself.</b> OKX says a manual close "doesn't incur the two liquidation-related fees", only the normal trading fee.</li>
  <li><b>Place a stop-loss when you open.</b> Set it well before the liquidation price. A triggered stop is normally a taker order and can slip in a fast market, so leave room.</li>
  <li><b>Use less leverage.</b> This moves the liquidation price further away and does not change the fee on a position of the same size.</li>
  <li><b>Watch the margin ratio, not just the price.</b> Binance recommends staying below 80%, where 100% means liquidation. OKX's ratio runs the other way: it warns you at 300% and liquidates at 100%.</li>
  <li><b>Think about isolated margin.</b> It limits the damage to the margin you gave that one trade. In cross mode, the rest of your futures balance is behind it.</li>
</ul>

<h2>Does a fee rebate cover liquidation fees?</h2>
<p>Do not plan on it. A rebate is a share of the <b>trading fees</b> you pay. Charges that go to an insurance or security fund, such as BTCC's liquidation fee, are not ordinary trading fees. Where a rebate does help is on every normal entry and exit, including the stop that keeps you from being liquidated.</p>
<p>On BingX, {config['brand']} returns {r61}% of your futures trading fees. Take twenty {s61(n61)} round trips in a month with a limit order in and a market order out. At {pct(B_MAKER)} maker and {pct(B_TAKER)} taker, that is {s61(mth61)} in fees, {s61(mth61 * r61 / 100)} back and {s61(mth61 * (1 - r61 / 100))} net. The taker rate you effectively pay falls from {pct(B_TAKER)} to <b>{pct(net(B_TAKER, r61))}</b>.</p>
<p class="src">Rates from BingX's <a href="{B_FEE}" target="_blank" rel="noopener">Perpetual Futures Fee Schedule</a>, read again 21 Dec 2026 from a copy saved the same day. VIP discounts and funding are not included. Try your own size in the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and register your UID</h2>
<ol class="gd-steps">
  <li><div><b>Pick the exchange</b><p>The <a href="../index.html#venues">exchange ranking</a> sorts every venue we list by the taker fee left after the rebate. Check the liquidation rule above as well.</p></div></li>
  <li><div><b>Open a new account through our link</b><p>For BingX: <a href="{sign61}" target="_blank" rel="sponsored nofollow noopener">sign up to BingX ({r61}% back)</a>. The referral is attached by the link. The <a href="bingx-sign-up.html">BingX sign-up guide</a> covers each screen.</p></div></li>
  <li><div><b>Copy your UID</b><p>In the BingX app, tap the Profile icon at the upper left; the number is beside your avatar. On the website, hover over the profile icon at the top right. More in <a href="bingx-uid.html">how to find your BingX UID</a>.</p></div></li>
  <li><div><b>Send "BingX + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p style="margin-top:20px">See also our <a href="../exchanges/bingx.html">BingX referral page</a> and the <a href="futures-break-even-price.html">break-even price guide</a>, which shows how far a trade has to move to cover its fees.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Leveraged futures can wipe out your whole margin in one move, and a stop-loss is not guaranteed to fill at the price you set. A rebate lowers your costs; it does not make a losing strategy profitable, and it is not income. Only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Each exchange decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from the exchanges it lists and shares part of it with you as the rebate.</p>
</div>
"""
    faqs61 = [
        ("How much is a liquidation fee in crypto futures?",
         "It depends on the exchange. On pages read 21 December 2026, BingX charges your taker rate (0.05% standard), Bitget lists 0.06%, Gate shows 0.075%, and BTCC charges 1.2% on its main contracts and 1.5% on others. OKX charges the taker rate plus the maintenance margin at the moment of liquidation. Binance sets a rate per contract."),
        ("Do I pay a liquidation fee if my stop-loss triggers?",
         "Not normally. A stop-loss closes the position with your own order, so you pay the usual trading fee, most often the taker rate. The liquidation fee applies when the exchange force-closes the position. A stop can slip in a fast market, so set it well before the liquidation price."),
        ("Do I get any margin back after a liquidation?",
         "Often not. On BingX the position is closed at the bankruptcy price, so the margin on it goes to zero and any better fill goes to the insurance fund. OKX's FAQ says that under isolated margin any remaining balance goes back to your account, after its two liquidation charges. Check your exchange's own rule."),
    ]
    out.append(dict(
        slug="crypto-liquidation-fees",
        venue=x61,
        title=f"Crypto Liquidation Fees: What 8 Exchanges Charge (2026) | {config['brand']}",
        h1="Crypto liquidation fees: <em>what 8 exchanges charge.</em>",
        crumb="Crypto liquidation fees",
        desc=("Liquidation fees run from 0.05% to 1.5% of your position. See what BingX, Bitget, Gate, OKX, BTCC and Binance say, "
              "with a worked example and ways to avoid it."),
        lede=("Get force-closed and the exchange adds its own charge on top of the loss. Some take the normal taker fee, one takes 1.2% or more. "
              "Here is what each exchange's own page says, in dollars."),
        published="2026-12-21", modified="2026-12-21", checked="21 Dec 2026",
        keyword="crypto liquidation fee",
        body=body61, faqs=faqs61, signup=sign61,
        side_big=pct(net(B_TAKER, r61)), side_label=f"BingX taker you effectively pay after the {r61}% rebate (standard {pct(B_TAKER)})",
    ))
    # ---- How to lower crypto futures fees (2026-12-22, 서이오) ------------------------------------------------
    # Target query: "how to reduce crypto futures trading fees" / "crypto futures fee discount". OpenSEO keyword tools skipped.
    # No new numbers: every rate below was read earlier on the exchanges' own pages and is reused with its check date:
    #  Bitunix U_FEE (page 7 Sep 2026, checked 26 Nov): VIP0 0.02/0.06, VIP1 0.02/0.05 by ANY ONE of 1,000 USDT balance /
    #     1,000,000 USDT 30d futures / 100,000 USDT 30d spot.
    #  BTCC C_FEE (checked 29 Nov): VIP0 0.03/0.055, VIP1 0.025/0.05 (200 USDT value OR 500k futures 30d).
    #  Binance BN_FEES (updated 1 May 2026, checked 11 Dec): BNB pays fees -> 10% off standard USDS-M fees, BNB in futures wallet.
    #  BloFin BF_FEES (checked 12 Dec): VIP1 0.006/0.05 at 10M 30d futures OR 1M spot OR 50k assets. BF_CALC (15 Jul 2026):
    #     fee = notional x rate, leverage does not change the fee. BF_ACAD / BN_FUND: no funding if closed before settlement.
    #  BTCC liquidation 1.2%/1.5% (L_BTCC, read 21 Dec). 
    xu62 = V["bitunix"]
    assert (xu62["maker"], xu62["taker"]) == (U_MAKER, U_TAKER) == (0.02, 0.06), "Bitunix fee in VENUES no longer matches the verified numbers"
    assert (V["btcc"]["maker"], V["btcc"]["taker"]) == (0.03, 0.055), "BTCC fee in VENUES changed: rewrite the prose"
    U1_M62, U1_T62 = 0.02, 0.05      # Bitunix VIP 1 (U_FEE, checked 26 Nov 2026)
    r62 = xu62["rebate"]
    sign62 = link(xu62, "guide-reduce-fees")
    def s62(x):
        x = round(x + 1e-9, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos62, n62 = 10000, 20
    def mo62(entry, exit_): return pos62 * (entry + exit_) / 100 * n62
    stA = mo62(U_TAKER, U_TAKER)          # market in, market out, VIP 0
    stB = mo62(U_MAKER, U_TAKER)          # limit in, market out, VIP 0
    stC = mo62(U1_M62, U1_T62)            # limit in, market out, VIP 1
    stD = stC * (1 - r62 / 100)           # + rebate on the fees actually paid
    assert stA > stB > stC > stD
    rows62 = "".join(
        f"<tr><td>{lab}</td><td>{rate}</td><td>{s62(v)}</td><td>{s62(stA - v) if v != stA else '—'}</td></tr>"
        for lab, rate, v in [
            ("Market order in, market order out (VIP 0)", f"{pct(U_TAKER)} + {pct(U_TAKER)}", stA),
            ("Limit order in, market order out (VIP 0)", f"{pct(U_MAKER)} + {pct(U_TAKER)}", stB),
            ("Same, at VIP 1 (1,000 USDT balance)", f"{pct(U1_M62)} + {pct(U1_T62)}", stC),
            (f"Same, with a {r62}% rebate", (f"{(U1_M62 + U1_T62) * (1 - r62 / 100):.4f}".rstrip("0").rstrip(".") + "% net"), stD)])
    marg62 = 500
    body62 = f"""
<h2>The short version</h2>
<p>Futures fees are charged on the full size of your position every time an order fills, so small rates add up fast. There are six ways to pay less, and most traders use only one or two:</p>
<ol>
  <li>Enter with limit orders, so you pay the lower maker rate.</li>
  <li>Reach the first VIP tier, which on some exchanges takes a small balance rather than huge volume.</li>
  <li>Pay fees in the exchange's own token where that gives a discount.</li>
  <li>Get part of your fees back through a rebate.</li>
  <li>Size positions by notional, not by margin.</li>
  <li>Avoid the costs that sit outside the fee schedule: funding and liquidation.</li>
</ol>
<p>Stacked together on one exchange, the first, second and fourth cut a typical monthly fee bill from {s62(stA)} to about {s62(stD)}. The worked example is below.</p>

<h2>One trader, four fee bills</h2>
<p>Take a trader on Bitunix who makes {n62} round trips a month, each on a {s62(pos62)} position. Bitunix's own fee page lists {pct(U_MAKER)} maker and {pct(U_TAKER)} taker at VIP 0, and {pct(U1_M62)} / {pct(U1_T62)} at VIP 1. Here is the same month of trading, changing one habit at a time:</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>How the trades are placed</th><th>Rate per round trip</th><th>Fees per month</th><th>Saved</th></tr></thead>
  <tbody>{rows62}</tbody>
</table></div>
<p class="src">Rates from <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix: Bitunix Fees 2026, Spot, Futures and VIP Rates</a> (page dated 7 Sep 2026), checked 26 Nov 2026. Fee = position value × rate, charged on entry and exit. Funding and slippage are left out. Our arithmetic, an example of costs and not a trading plan.</p>
<p>Nothing about the trades changed: same coin, same size, same number of trades. The bill fell by {s62(stA - stD)}, or {round((1 - stD / stA) * 100)}%. The rest of this guide takes each step in turn, with the rules on other exchanges.</p>

<h2>1. Enter with a limit order</h2>
<p>A limit order that waits in the order book adds liquidity and pays the <b>maker</b> rate. A market order, or a limit order priced to fill at once, takes liquidity and pays the <b>taker</b> rate. On most exchanges we list, taker costs two and a half to three times as much as maker.</p>
<p>The practical habit is to enter with a limit order when you are not in a hurry. Exits are harder. A stop-loss that fires is a market order, so it pays taker, and that is the right trade-off: the stop is there to protect you, not to save a few cents. If you want to post a limit order and be sure it never fills as a taker, look for the "post-only" option in the order panel. The <a href="maker-vs-taker-fees.html">maker vs taker guide</a> goes through the mechanics.</p>
<p>In the table, this one change saves {s62(stA - stB)} a month, the biggest single step.</p>

<h2>2. Check how cheap the first VIP tier is</h2>
<p>Most people assume VIP tiers are for whales. Some exchanges set the first step low, and it can be reached by <b>holding</b> a balance rather than trading millions:</p>
<ul>
  <li><b>Bitunix</b> moves you to VIP 1 when you meet any one of three tests: a 1,000 USDT account balance, 1,000,000 USDT of futures volume in 30 days, or 100,000 USDT of spot volume. Taker drops from {pct(U_TAKER)} to {pct(U1_T62)}.</li>
  <li><b>BTCC</b> moves you to VIP 1 at 200 USDT of assets or 500,000 USDT of 30-day futures volume. Taker drops from 0.055% to 0.05%, and maker from 0.03% to 0.025%.</li>
  <li><b>BloFin</b> sets the bar higher: VIP 1 needs 10 million USDT of 30-day futures volume, 1 million of spot volume or 50,000 USDT in assets. It then cuts maker to 0.006% and taker to 0.05%.</li>
</ul>
<p class="src">Sources: <a href="{U_FEE}" target="_blank" rel="noopener">Bitunix fee page</a> (checked 26 Nov 2026), <a href="{C_FEE}" target="_blank" rel="noopener">BTCC fees</a> (checked 29 Nov 2026), <a href="{BF_FEES}" target="_blank" rel="noopener">BloFin fees</a> (checked 12 Dec 2026). Tiers are recalculated on a schedule, so a balance has to stay above the line.</p>
<p>Only move money onto an exchange if you were going to keep it there anyway. Parking extra funds with a single exchange to save 0.01% is a trade-off between fees and the risk of holding money on one platform, and the fee saving is usually the smaller of the two.</p>

<h2>3. Pay fees in the exchange's token</h2>
<p>A few exchanges discount fees paid in their own coin. Binance is the clearest case: its futures fee FAQ says paying with BNB gives a <b>10% discount</b> on standard USDⓈ-M futures fees, as long as the BNB sits in the USDⓈ-M futures wallet. A 0.05% taker fee becomes 0.045%.</p>
<p class="src">Source: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance Futures Fee Structure &amp; Fee Calculations</a> (updated 1 May 2026), checked 11 Dec 2026. Details in our <a href="binance-futures-fees.html">Binance futures fees guide</a>.</p>
<p>Two cautions. You are now holding a token whose price moves, and a 10% fee discount is easily wiped out by a small drop in that token. And not every exchange's token discount applies to futures, so check the fee page before buying anything.</p>

<h2>4. Get part of your fees back</h2>
<p>Exchanges pay referrers a share of the trading fees their referred users generate. A rebate service such as {config['brand']} passes part of that share back to you. Your rate on the exchange stays the same; the money comes back afterwards. On Bitunix, {config['brand']} returns {r62}% of your futures trading fees, which turns the {pct(U_TAKER)} taker rate into an effective <b>{pct(net(U_TAKER, r62))}</b>. Rebates are paid every Monday in USDT, from 10 USDT up.</p>
<p>The catch is timing. The referral has to be attached when the account is opened, so this works for a new account, not one you already have. How the money flows is explained in <a href="how-fee-rebates-work.html">how futures fee rebates work</a>, and the <a href="lowest-futures-fees.html">fee ranking</a> lists every exchange by the rate left after the rebate.</p>

<h2>5. Size by notional, not by margin</h2>
<p>Fees are charged on the position, not on the margin behind it. BloFin's fee FAQ says it plainly: leverage does not change the fee. A {s62(marg62)} margin at 20× is a {s62(marg62 * 20)} position, and a taker fill on Bitunix costs {s62(marg62 * 20 * U_TAKER / 100)} each way. That is {s62(marg62 * 20 * U_TAKER / 100 * 2)}, or {round(marg62 * 20 * U_TAKER / 100 * 2 / marg62 * 100, 1)}% of your margin, gone on a single round trip before the price moves at all.</p>
<p class="src">Source: <a href="{BF_CALC}" target="_blank" rel="noopener">BloFin: How are Futures Transaction Fees Calculated?</a> (15 Jul 2026), read 12 Dec 2026.</p>
<p>The cheapest fee is the trade you did not need to make. Lower leverage and fewer, larger-conviction trades do more for your costs than any discount. Our <a href="futures-fees-leverage.html">fees and leverage guide</a> works through the numbers, and the <a href="futures-break-even-price.html">break-even guide</a> shows how far price must move before a trade covers them.</p>

<h2>6. Watch funding and liquidation</h2>
<p>Two costs are not on the fee schedule, and a rebate does not touch either.</p>
<p><b>Funding</b> is paid between long and short holders every few hours, usually every eight. Binance and BloFin both say that if you close a position before the settlement time, you neither pay nor receive it. For a trade held over several days, funding can cost more than the trading fees. See <a href="how-funding-fees-work.html">how funding fees work</a>.</p>
<p><b>Liquidation</b> carries its own charge. On BTCC's help page it is 1.2% of the position on its main contracts and 1.5% on the rest, against an ordinary 0.055% taker fee. A stop-loss that closes the trade first means you pay the normal rate instead. Our <a href="crypto-liquidation-fees.html">liquidation fee comparison</a> covers eight exchanges.</p>
<p class="src">Sources: <a href="{BN_FUND}" target="_blank" rel="noopener">Binance: Introduction to Funding Rates</a> (checked 11 Dec 2026), <a href="{BF_ACAD}" target="_blank" rel="noopener">BloFin fee structure</a> (checked 12 Dec 2026), <a href="{L_BTCC}" target="_blank" rel="noopener">BTCC liquidation fees</a> (read 21 Dec 2026).</p>

<h2>How to sign up and register your UID</h2>
<ol class="gd-steps">
  <li><div><b>Pick the exchange</b><p>Compare the rate left after the rebate in the <a href="../index.html#venues">exchange ranking</a>, or put your own size into the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p></div></li>
  <li><div><b>Open a new account through our link</b><p>For Bitunix: <a href="{sign62}" target="_blank" rel="sponsored nofollow noopener">sign up to Bitunix ({r62}% back)</a>. The referral is attached by the link, so there is no code to type. The <a href="bitunix-sign-up.html">Bitunix sign-up guide</a> walks through each screen.</p></div></li>
  <li><div><b>Copy your UID</b><p>In Bitunix, open your profile in the app or on the website. Your UID is the account number shown there.</p></div></li>
  <li><div><b>Send "Bitunix + your UID" on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>. We confirm within 24 hours. Never send a password, 2FA code or API key; we will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll into the next week.</p></div></li>
</ol>
<p style="margin-top:20px">See also our <a href="../exchanges/bitunix.html">Bitunix referral page</a> and the <a href="bitunix-futures-fees.html">Bitunix futures fees guide</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Perpetual futures are leveraged, and you can lose your whole margin in a single move. Lower fees do not make a losing strategy profitable, and a rebate is a discount on costs, not income. Only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Each exchange decides which countries it serves, so check its terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice. {config['brand']} earns a referral commission from the exchanges it lists and shares part of it with you as the rebate.</p>
</div>
"""
    faqs62 = [
        ("What is the easiest way to lower crypto futures fees?",
         "Enter with limit orders so you pay the maker rate instead of the taker rate. On Bitunix's standard tier that is 0.02% instead of 0.06% on the entry. Exits by stop-loss will still pay taker, which is fine: the stop protects your margin."),
        ("Does higher leverage mean higher fees?",
         "Not per dollar of position: the fee rate is the same and is charged on the position's full value. But leverage lets a small margin carry a large position, so the fee as a share of your margin grows with it. A 500 USDT margin at 20x pays fees on 10,000 USDT."),
        ("Can I get a fee rebate on an account I already have?",
         "Usually not. The referral that pays for the rebate is attached when the account is created, through the sign-up link. To get a rebate, open a new account through the link and send us your UID before trading."),
    ]
    out.append(dict(
        slug="reduce-crypto-futures-fees",
        venue=xu62,
        title=f"How to Lower Crypto Futures Fees: 6 Ways, in Dollars (2026) | {config['brand']}",
        h1="How to lower crypto futures fees: <em>six habits, in dollars.</em>",
        crumb="Lower your futures fees",
        desc=(f"Six ways to cut crypto futures trading fees: maker orders, cheap VIP tiers, token discounts, rebates and more. "
              f"A worked example takes one month's fees from {s62(stA)} to {s62(stD)}."),
        lede=(f"Same trades, same size, a {round((1 - stD / stA) * 100)}% smaller fee bill. Here is how order type, VIP tiers, token discounts and a rebate "
              "stack up, with each exchange's own numbers."),
        published="2026-12-22", modified="2026-12-22", checked="26 Nov 2026 (Bitunix) · 29 Nov (BTCC) · 11 Dec (Binance) · 12 Dec (BloFin)",
        keyword="reduce crypto futures fees",
        body=body62, faqs=faqs62, signup=sign62,
        side_big=pct(net(U_TAKER, r62)), side_label=f"Bitunix taker you effectively pay after the {r62}% rebate (standard {pct(U_TAKER)})",
    ))
    # ---- Deepcoin vs Bitget futures fees (2026-12-22 오후, 서이오) -----------------------------------------
    # Target query: "deepcoin vs bitget" (GSC 11/22~12/19: "deepcoin referral code" pos 19, "bitget fees"/"bitget trading fees"
    #  pos 47~55 — the two brands we already get impressions for). OpenSEO credits 28 -> keyword tools skipped.
    # No new numbers. 12/22 re-read of deepcoin.com was blocked (fetch permission not answered), so each fact keeps its check date:
    #  Deepcoin DC_CALC (updated 3 Sep 2026, checked 12 Dec): 0.02/0.06, fee = size x qty x rate x price, BTCUSDT 0.001 BTC,
    #   opening fee reserved at taker rate, unused part released after full fill. DC_PRO (12 Dec): KYC + application, 30d contract
    #   volume, review usually <= 3 business days, no tier numbers read. DC_SPOT (6 Apr 2026): 0.1/0.1. DC_FUND (12 Dec): interval
    #   per pair, examples 8h and 4h. DC_PHISH (12 Dec). Deepcoin liquidation fee: not read -> not stated.
    #  Bitget BG45_FAQ (updated 20 Aug 2026, checked 23 Nov): futures 0.02/0.06, spot 0.1/0.1, VIP by volume/assets/BGB,
    #   funding every 8 hours. L_BG liquidation 0.06% (read 21 Dec). BG45_UID UID steps (checked 23 Nov).
    xd63, xg63 = V["deepcoin"], V["bitget"]
    assert (xd63["maker"], xd63["taker"]) == (DC_MAKER, DC_TAKER) == (MAKER, TAKER), "Deepcoin/Bitget list rates no longer equal: rewrite"
    rd63, rg63 = xd63["rebate"], xg63["rebate"]
    assert rd63 > rg63, "rebate order changed: rewrite the prose (Deepcoin assumed higher)"
    sign63d, sign63g = link(xd63, "guide-deepcoin-vs-bitget"), link(xg63, "guide-deepcoin-vs-bitget")
    def s63(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos63, n63 = 5000, 20
    dn_m, dn_t = net(DC_MAKER, rd63), net(DC_TAKER, rd63)
    gn63_m, gn63_t = net(MAKER, rg63), net(TAKER, rg63)
    rows63, diff63 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        lst = pos63 * (DC_MAKER * k + DC_TAKER * (2 - k)) / 100 * n63
        d_, g_ = lst * (1 - rd63 / 100), lst * (1 - rg63 / 100)
        diff63.append(g_ - d_)
        rows63 += f"<tr><td>{h}</td><td>{s63(lst)}</td><td>{s63(g_)}</td><td><b>{s63(d_)}</b></td><td>{s63(g_ - d_)}</td></tr>"
    gap_fill63 = pos63 * (gn63_t - dn_t) / 100
    fund63 = pos63 * 0.0001
    ex63 = 0.001 * 100 * 18000
    body63 = f"""
<h2>The short version</h2>
<p>Deepcoin and Bitget publish the same headline price for USDT-margined perpetual futures: <b>{pct(MAKER)} for a maker order and {pct(TAKER)} for a taker order</b>. Both charge the fee on the full position value, both charge it when you open and again when you close, and neither pays makers a negative fee. Read the two fee pages side by side and you will not find a cheaper one.</p>
<p>What separates them for a new account is the share of fees that comes back. Through {config['brand']}, {rd63}% of your Deepcoin futures fees and {rg63}% of your Bitget futures fees are returned in USDT every Monday. The taker rate you effectively pay ends up at <b>{p4d(dn_t)} on Deepcoin</b> against <b>{p4d(gn63_t)} on Bitget</b>, and the maker rate at {p4d(dn_m)} against {p4d(gn63_m)}.</p>
<p>That gap is real but small, and this guide also looks at the costs that can outweigh it: how each exchange reserves the fee, how often funding settles, and what is known about liquidation.</p>
<p class="src">Sources: <a href="{DC_CALC}" target="_blank" rel="noopener">Deepcoin Help Center: USDT contract trading fee calculation</a> (updated 3 Sep 2026, checked 12 Dec 2026) and <a href="{BG45_FAQ}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a> (updated 20 Aug 2026, checked 23 Nov 2026). We could not re-open Deepcoin's pages on 22 Dec 2026, so every figure keeps the date we actually read it. The rate on your own order panel always takes precedence.</p>

<h2>The two fee schedules side by side</h2>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>Deepcoin (standard)</td><td>{pct(DC_MAKER)}</td><td>{pct(DC_TAKER)}</td><td>{rd63}%</td><td>{p4d(dn_m)}</td><td>{p4d(dn_t)}</td></tr>
    <tr><td>Bitget (standard)</td><td>{pct(MAKER)}</td><td>{pct(TAKER)}</td><td>{rg63}%</td><td>{p4d(gn63_m)}</td><td>{p4d(gn63_t)}</td></tr>
    <tr><td>Spot, both exchanges</td><td>0.1%</td><td>0.1%</td><td>–</td><td>–</td><td>–</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = published rate × (1 − rebate share). Spot rates from <a href="{DC_SPOT}" target="_blank" rel="noopener">Deepcoin's spot fee article</a> (updated 6 Apr 2026) and Bitget's FAQ; the rebate covers futures fees only. Rebate shares are {config['brand']}'s current terms for new accounts opened through our links.</p>
<p>The two exchanges describe the same maths in different words. Bitget's fee guide says fee equals order value times fee rate. Deepcoin counts in contracts, so its formula reads <i>contract size × number of contracts × fee rate × fill price</i>, with one BTCUSDT contract worth 0.001 BTC. Its own example, 100 contracts filled at 18,000 USDT, is a {ex63:,.0f} USDT position and a {ex63 * DC_TAKER / 100:.2f} USDT taker fee. Convert the contracts to dollars and you land on exactly the same number Bitget would charge.</p>

<h2>A month of trades on each exchange</h2>
<p>Per fill the gap is {p4d(gn63_t - dn_t)} of the position, which is {s63(gap_fill63)} on a {s63(pos63)} taker fill. To see what it adds up to, take a trader who opens and closes a {s63(pos63)} position {n63} times in a month. That is {s63(pos63 * 2 * n63)} of volume, well short of any VIP or PRO threshold, so both accounts pay the standard rate.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>List price (both)</th><th>Bitget after {rg63}%</th><th>Deepcoin after {rd63}%</th><th>Deepcoin saves</th></tr></thead>
  <tbody>{rows63}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, VIP, PRO or token discounts and promotions are not included. The table shows costs only, not whether any of these trades would make or lose money.</p>
<p>On the most common habit, a limit order in and a market order or stop out, Deepcoin comes out {s63(diff63[1])} a month cheaper, about {s63(diff63[1] * 12)} a year. Look down either column, though, and you will see a bigger swing: going from market orders to limit orders on both legs cuts the bill by two thirds on either exchange. Order type is still the largest lever you hold. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains when a limit order still fills as a taker.</p>

<h2>One Deepcoin detail: the fee is reserved up front</h2>
<p>When you place a futures order on Deepcoin, it sets aside the opening fee on top of your margin, and it reserves that fee at the taker rate even if your order goes on to fill as a maker. Once the order has fully filled, the unused part is released back to your available balance. Nothing is lost, but if you size an order to use every last dollar of your balance, it can be rejected even though the fee you finally pay would have fitted. Leave a small buffer.</p>
<p>Leverage does not change the rate on either exchange. A {s63(250)} margin at 20x is a {s63(pos63)} position, and each fill is charged on {s63(pos63)}. That is why fees feel heavier at high leverage; our guide to <a href="futures-fees-leverage.html">futures fees and leverage</a> works through a small account.</p>
<p class="src">Fee reservation: <a href="{DC_CALC}" target="_blank" rel="noopener">Deepcoin fee calculation article</a>, checked 12 Dec 2026.</p>

<h2>Funding can matter more than the fee gap</h2>
<p>Funding is the periodic payment between long and short holders that keeps a perpetual's price near spot. It is position value × the funding rate at each settlement, it passes from trader to trader rather than to the exchange, and no rebate covers it on either venue.</p>
<p>Bitget's FAQ says funding is exchanged every eight hours. Deepcoin sets the interval contract by contract, and its API documentation shows both eight-hour and four-hour settlements in its examples. A four-hour contract settles six times a day instead of three. At an illustrative 0.01% rate, a {s63(pos63)} position pays or receives {s63(fund63)} per settlement: {s63(fund63 * 3)} a day on an eight-hour contract, {s63(fund63 * 6)} on a four-hour one. Real rates move with the market and can be many times larger when traders crowd one side.</p>
<p>Compare that with the {s63(gap_fill63)} rebate difference on a taker fill and the point is clear. If you hold positions for days, check the funding countdown and recent rates on the contract page before you choose a venue for that trade. Our <a href="how-funding-fees-work.html">funding fees guide</a> covers the mechanics.</p>
<p class="src">Funding: <a href="{DC_FUND}" target="_blank" rel="noopener">Deepcoin API: Get Funding Rate</a> (checked 12 Dec 2026) and the <a href="{BG45_FAQ}" target="_blank" rel="noopener">Bitget Trading Fees FAQ</a> (checked 23 Nov 2026).</p>

<h2>Lower tiers, liquidation and the rest</h2>
<ul>
  <li><b>Bitget VIP.</b> Bitget says its VIP levels depend on trading volume, assets or holdings of its BGB token. We have not printed Bitget VIP rates because we did not read a current futures tier table on its own pages.</li>
  <li><b>Deepcoin PRO.</b> Deepcoin's lower rates sit behind a programme called PRO. It is open only to verified (KYC) accounts that apply, the level follows 30-day contract volume, and review usually takes up to three business days. The tier table did not show any figures when we checked, so we have not quoted them.</li>
  <li><b>Liquidation.</b> If Bitget force-closes a position, its help page lists a 0.06% liquidation fee rate for cross and isolated margin. We have not read a liquidation fee on Deepcoin's own pages, so we do not state one; that does not mean it is free. Closing a position yourself before the exchange does means you pay a normal trading fee instead. See <a href="crypto-liquidation-fees.html">crypto liquidation fees on eight exchanges</a>.</li>
  <li><b>Products.</b> Bitget is the larger venue, with copy trading and <a href="bitget-stock-perps-fees.html">stock perpetuals</a>. If you need those, that may outweigh a few dollars a month.</li>
</ul>
<p class="src">PRO: <a href="{DC_PRO}" target="_blank" rel="noopener">Deepcoin PRO</a> (checked 12 Dec 2026). Liquidation: <a href="{L_BG}" target="_blank" rel="noopener">Bitget help centre</a> (read 21 Dec 2026).</p>

<h2>So which one costs less?</h2>
<p>On standard-rate trading fees, Deepcoin. The list prices are identical and the rebate is {rd63}% against {rg63}%, so it is cheaper on every maker fill and every taker fill. The difference is modest, {s63(diff63[1])} a month on the example above, and a choice of contract with a four-hour funding interval or a single liquidation can erase it. Pick the exchange that serves your country and lists the contracts you trade, then use the cheaper order habits on whichever you choose.</p>
<p>For each exchange in depth, read the <a href="deepcoin-futures-fees.html">Deepcoin futures fees guide</a> and the <a href="bitget-futures-fees.html">Bitget futures fees guide</a>. <a href="blofin-vs-bitget-futures-fees.html">BloFin vs Bitget</a> runs the same test against another {pct(TAKER)} exchange. To see every venue we list, use the <a href="../index.html#venues">exchange ranking</a> or the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a>.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that the exchange serves your country</b><p>Deepcoin and Bitget each decide where they operate. Read their terms for your country of residence first.</p></div></li>
  <li><div><b>Open a new account through our link</b><p><a href="{sign63d}" target="_blank" rel="sponsored nofollow noopener">Sign up to Deepcoin ({rd63}% back)</a> or <a href="{sign63g}" target="_blank" rel="sponsored nofollow noopener">sign up to Bitget ({rg63}% back)</a>. The referral travels with the link, so there is no code to type. It applies to a new account, not one you already have. Bitget step by step: <a href="bitget-sign-up.html">Bitget sign-up guide</a>.</p></div></li>
  <li><div><b>Secure the account</b><p>Turn on two-factor authentication. On Deepcoin you can also set an anti-phishing code under avatar → Security Settings, which then appears in every genuine Deepcoin email (<a href="{DC_PHISH}" target="_blank" rel="noopener">how to set it</a>). Complete identity verification if the exchange asks for it.</p></div></li>
  <li><div><b>Copy your UID</b><p>Deepcoin: the help centre article "How to view my UID / invitation link" shows it under Account Settings. Bitget website: hover over the profile icon at the top right and click the UID to copy it. Bitget app: tap the profile icon at the top left of the Home page, then Profile (<a href="bitget-uid.html">screens here</a>).</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "Deepcoin + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key; we will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">Bitget UID steps from <a href="{BG45_UID}" target="_blank" rel="noopener">Bitget: How to check your Bitget account UID</a> (checked 23 Nov 2026). More: <a href="../exchanges/deepcoin.html">Deepcoin referral page</a> · <a href="../exchanges/bitget.html">Bitget referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Perpetual futures are leveraged, and you can lose your whole margin quickly, sometimes in a single move. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Keep leverage low, know that stops can slip, and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Deepcoin and Bitget each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs63 = [
        ("Is Deepcoin or Bitget cheaper for futures?",
         f"At list price they are the same: {pct(MAKER)} maker and {pct(TAKER)} taker on USDT-margined perpetuals (Deepcoin checked 12 Dec 2026, Bitget 23 Nov 2026). After {config['brand']}'s rebates, {rd63}% on Deepcoin and {rg63}% on Bitget, the effective taker rate is {p4d(dn_t)} on Deepcoin and {p4d(gn63_t)} on Bitget, and maker is {p4d(dn_m)} against {p4d(gn63_m)}."),
        ("Why did Deepcoin hold more balance than the fee I paid?",
         "Deepcoin reserves the opening fee at the taker rate when you place an order. If the order fills as a maker, or at a better price, the unused part is released back to your available balance once the order has fully filled."),
        ("Does the rebate cover funding on Deepcoin or Bitget?",
         "No. Funding passes between long and short holders, every 8 hours on Bitget and on a per-contract interval on Deepcoin (8 or 4 hours in its examples). Only trading fees are rebated."),
    ]
    out.append(dict(
        slug="deepcoin-vs-bitget-futures-fees",
        venue=xd63,
        title=f"Deepcoin vs Bitget Futures Fees 2026: Same Rates, Which Is Cheaper? | {config['brand']}",
        h1="Deepcoin vs Bitget: <em>one price list, two different bills.</em>",
        crumb="Deepcoin vs Bitget fees",
        desc=(f"Deepcoin vs Bitget futures fees: both {pct(MAKER)} maker / {pct(TAKER)} taker. A month of trades in dollars, fee reserve, "
              f"funding intervals, liquidation, and the rate after {rd63}% / {rg63}% rebates."),
        lede=(f"Both charge {pct(MAKER)} to make and {pct(TAKER)} to take on USDT perpetuals. With {rd63}% back on Deepcoin and {rg63}% on Bitget, "
              "one is cheaper on every fill. Here is by how much, and what can matter more."),
        published="2026-12-22", modified="2026-12-22", checked="23 Nov 2026 (Bitget) · 12 Dec 2026 (Deepcoin)",
        keyword="deepcoin vs bitget",
        body=body63, faqs=faqs63, signup=sign63d,
        side_big=p4d(dn_t), side_label=f"Deepcoin taker you effectively pay after the {rd63}% rebate (Bitget: {p4d(gn63_t)})",
    ))
    # ---- Binance vs Deepcoin futures fees (2026-12-23, 서이오) ---------------------------------------------
    # Target query: "binance vs deepcoin" / "deepcoin vs binance fees" (12/23 SERP: fxempire, coingecko, iseoptions, tradersunion,
    #  cryptonews review, OKX Learn — none does the maths after a rebate; iseoptions is a feature list). OpenSEO credits 28 -> skipped.
    # No new numbers. deepcoin.com help-centre re-read blocked again on 12/23 (fetch permission), so each fact keeps its check date:
    #  Deepcoin DC_CALC (updated 3 Sep 2026, checked 12 Dec): 0.02/0.06, fee reserved at taker rate, BTCUSDT 0.001 BTC.
    #   DC_PRO (12 Dec): KYC + application, 30d contract volume. DC_FUND (12 Dec): interval per pair (8h / 4h examples). DC_PHISH.
    #  Binance BN_FEES (updated 1 May 2026, checked 11 Dec): Regular User example 0.02/0.05, BNB -10% on standard USDS-M fees,
    #   BNB must sit in the USDS-M futures wallet. BN_FUND (updated 6 Mar 2026): 8h default 00/08/16 UTC, some 4h, cap/floor -> 1h.
    #   L_BN1: insurance clearance fee on liquidation, rate on a page we could not read -> not stated.
    # Result: taker -> Binance cheaper (0.025 vs 0.027; 0.0225 with BNB). Maker -> Deepcoin cheaper (0.009 vs 0.01), tie with BNB.
    xb64, xd64 = V["binance"], V["deepcoin"]
    assert (xb64["maker"], xb64["taker"]) == (BN_MAKER, BN_TAKER) == (0.02, 0.05), "Binance fee in VENUES no longer matches the verified numbers"
    assert (xd64["maker"], xd64["taker"]) == (DC_MAKER, DC_TAKER) == (0.02, 0.06), "Deepcoin fee in VENUES no longer matches the verified numbers"
    rb64, rd64 = xb64["rebate"], xd64["rebate"]
    bnb64 = 1 - BN_BNB / 100
    b_m64, b_t64 = net(BN_MAKER, rb64), net(BN_TAKER, rb64)
    bb_m64, bb_t64 = round(BN_MAKER * bnb64 * (1 - rb64 / 100), 4), round(BN_TAKER * bnb64 * (1 - rb64 / 100), 4)
    d_m64, d_t64 = net(DC_MAKER, rd64), net(DC_TAKER, rd64)
    assert b_t64 < d_t64 and d_m64 < b_m64 and bb_m64 == d_m64 and bb_t64 < b_t64, "after-rebate order changed: rewrite the prose"
    sign64b, sign64d = link(xb64, "guide-binance-vs-deepcoin"), link(xd64, "guide-binance-vs-deepcoin")
    def s64(x):
        x = round(x, 2)
        return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"
    pos64, n64 = 5000, 20
    rows64, res64 = "", []
    for h, k in [("Market in, market out", 0), ("Limit in, market out", 1), ("Limit in, limit out", 2)]:
        b_ = pos64 * (b_m64 * k + b_t64 * (2 - k)) / 100 * n64
        bb_ = pos64 * (bb_m64 * k + bb_t64 * (2 - k)) / 100 * n64
        d_ = pos64 * (d_m64 * k + d_t64 * (2 - k)) / 100 * n64
        res64.append((b_, bb_, d_))
        rows64 += f"<tr><td>{h}</td><td>{s64(b_)}</td><td>{s64(bb_)}</td><td>{s64(d_)}</td></tr>"
    assert res64[0][0] < res64[0][2] and res64[1][0] < res64[1][2] and res64[2][2] < res64[2][0], "monthly winners changed: rewrite the prose"
    t_gap64 = pos64 * (d_t64 - b_t64) / 100
    m_gap64 = pos64 * (b_m64 - d_m64) / 100
    fund64 = pos64 * 0.0001
    body64 = f"""
<h2>The short version</h2>
<p>On paper Binance is the cheaper futures exchange. A regular Binance account pays <b>{pct(BN_MAKER)} maker and {pct(BN_TAKER)} taker</b> on USDⓈ-M perpetuals, while Deepcoin lists <b>{pct(DC_MAKER)} maker and {pct(DC_TAKER)} taker</b> on its USDT-margined contracts. The maker rate is the same; Binance charges less on every taker fill.</p>
<p>Add the rebates and the picture splits in two. Through {config['brand']}, {rb64}% of your Binance futures fees and {rd64}% of your Deepcoin futures fees come back in USDT every Monday. Binance still wins on taker fills, at <b>{p4d(b_t64)}</b> against <b>{p4d(d_t64)}</b>. Deepcoin's larger rebate makes it the cheaper place to rest limit orders, at {p4d(d_m64)} against {p4d(b_m64)}, until you switch on Binance's BNB discount, which brings the maker side level.</p>
<p>So the answer depends on how you place orders. Below, in dollars.</p>
<p class="src">Sources: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance Futures Fee Structure &amp; Fee Calculations</a> (updated 1 May 2026, checked 11 Dec 2026) and <a href="{DC_CALC}" target="_blank" rel="noopener">Deepcoin Help Center: USDT contract trading fee calculation</a> (updated 3 Sep 2026, checked 12 Dec 2026). Binance labels its rates as a worked example for a regular user and keeps the live table on a separate page. We could not re-open either exchange's pages on 23 Dec 2026, so each figure keeps the date we read it. Your own order panel is the final word.</p>

<h2>The fee schedules side by side</h2>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Account</th><th>Maker</th><th>Taker</th><th>Rebate</th><th>Maker after</th><th>Taker after</th></tr></thead>
  <tbody>
    <tr><td>Binance (regular)</td><td>{pct(BN_MAKER)}</td><td>{pct(BN_TAKER)}</td><td>{rb64}%</td><td>{p4d(b_m64)}</td><td>{p4d(b_t64)}</td></tr>
    <tr><td>Binance, fees paid in BNB</td><td>{p4d(BN_MAKER * bnb64)}</td><td>{p4d(BN_TAKER * bnb64)}</td><td>{rb64}%</td><td>{p4d(bb_m64)}</td><td>{p4d(bb_t64)}</td></tr>
    <tr><td>Deepcoin (standard)</td><td>{pct(DC_MAKER)}</td><td>{pct(DC_TAKER)}</td><td>{rd64}%</td><td>{p4d(d_m64)}</td><td>{p4d(d_t64)}</td></tr>
  </tbody>
</table></div>
<p class="src">Effective rate = rate paid × (1 − rebate share). The BNB row applies Binance's {BN_BNB}% discount on standard USDⓈ-M futures fees; the rebate is a share of the fee you actually paid, so it is calculated on the discounted fee. Rebate shares are {config['brand']}'s current terms for new accounts opened through our links.</p>
<p>Both exchanges charge the fee on the full value of the position, on the way in and again on the way out, and neither pays makers a negative fee at these levels. Binance states it as notional value times the fee rate. Deepcoin counts in contracts, <i>contract size × number of contracts × fee rate × fill price</i>, with one BTCUSDT contract worth 0.001 BTC. Turn the contracts into dollars and the two formulas are the same thing.</p>

<h2>A month of trades on each exchange</h2>
<p>Take a trader who opens and closes a {s64(pos64)} position {n64} times in a month: {s64(pos64 * 2 * n64)} of volume, priced at the standard rates with no VIP or PRO tier. Here is what each account costs after the rebate, for three order habits.</p>
<div class="gd-scroll"><table class="gd-tbl">
  <thead><tr><th>Order habit</th><th>Binance after {rb64}%</th><th>Binance + BNB after {rb64}%</th><th>Deepcoin after {rd64}%</th></tr></thead>
  <tbody>{rows64}</tbody>
</table></div>
<p class="src">Arithmetic on the rates above. Funding, slippage, VIP or PRO tiers and promotions are not included. The table shows costs only, not whether any of these trades would make or lose money.</p>
<p>Read it row by row. If you trade with market orders, Binance is cheaper by {s64(res64[0][2] - res64[0][0])} a month on this pattern, or {s64(res64[0][2] - res64[0][1])} with BNB. On the most common habit, a limit order in and a market order or stop out, Binance is still ahead, by {s64(res64[1][2] - res64[1][0])}. Only a trader who gets filled as a maker on both legs pays less on Deepcoin, by {s64(res64[2][0] - res64[2][2])} a month, and the BNB discount wipes out even that.</p>
<p>Per fill the gaps are small: {s64(t_gap64)} on a {s64(pos64)} taker fill in Binance's favour, {s64(m_gap64)} on a maker fill in Deepcoin's. The bigger swing in the table is down each column. Moving from market orders to limit orders cuts the bill by more than half on either exchange. Our <a href="maker-vs-taker-fees.html">maker vs taker guide</a> explains when a limit order still fills as a taker.</p>

<h2>The BNB discount: worth it?</h2>
<p>Binance takes {BN_BNB}% off standard USDⓈ-M futures fees when they are paid in BNB. The BNB has to sit in your USDⓈ-M futures wallet, not in spot, and the balance has to cover the fee; otherwise the fee is charged in USDT at the full rate. Deepcoin has no equivalent discount that we have confirmed on its own pages.</p>
<p>On this trader's pattern the discount is worth {s64(res64[1][0] - res64[1][1])} a month on the limit-in, market-out habit. Holding BNB means holding a volatile coin whose price can move by more than that in an hour, so keep the buffer small. The <a href="binance-futures-fees.html">Binance futures fees guide</a> covers how to switch it on.</p>
<p class="src">Source: <a href="{BN_FEES}" target="_blank" rel="noopener">Binance Futures Fee Structure &amp; Fee Calculations</a>, checked 11 Dec 2026.</p>

<h2>Costs outside the fee schedule</h2>
<ul>
  <li><b>Fee reserve on Deepcoin.</b> When you place an order, Deepcoin sets aside the opening fee on top of your margin, at the taker rate, even if the order later fills as a maker. The unused part comes back once the order has fully filled. An order sized to use every dollar of your balance can be rejected, so leave a small buffer.</li>
  <li><b>Funding.</b> Longs and shorts pay each other a funding fee that keeps the perpetual near the spot price. Binance settles every 8 hours by default, at 00:00, 08:00 and 16:00 UTC, with some contracts on 4 hours and a move to hourly when a contract's funding hits its cap or floor. Deepcoin sets the interval per contract and its API documentation shows both 8-hour and 4-hour examples. At an illustrative 0.01%, a {s64(pos64)} position pays or receives {s64(fund64)} per settlement. Funding goes from trader to trader, so no rebate covers it on either exchange.</li>
  <li><b>Liquidation.</b> Binance charges an insurance clearance fee when it force-closes a position, at a rate set per contract on a page we could not read, so we do not quote one. We have not read a liquidation fee on Deepcoin's own pages either. Neither is free. Closing a losing position yourself costs a normal trading fee instead. See <a href="crypto-liquidation-fees.html">crypto liquidation fees compared</a>.</li>
</ul>
<p class="src">Funding: <a href="{BN_FUND}" target="_blank" rel="noopener">Introduction to Binance Futures Funding Rates</a> (updated 6 Mar 2026) and <a href="{DC_FUND}" target="_blank" rel="noopener">Deepcoin API: Get Funding Rate</a>. Liquidation: <a href="{L_BN1}" target="_blank" rel="noopener">What Fees are Generated in Binance Futures Trading?</a> All checked 11–12 Dec 2026.</p>

<h2>So which one costs less?</h2>
<p>For most retail traders, Binance. Market orders, stops and liquidations all fill as taker, and on taker fills Binance is cheaper both at list price and after the rebate. If almost every order you place rests on the book and fills as a maker, Deepcoin's {rd64}% rebate makes it slightly cheaper, unless you pay Binance fees in BNB, which levels the maker side.</p>
<p>The differences are a few dollars a month at this size. Availability in your country, the contracts each exchange lists and how you get money in and out will usually matter more. Pick the exchange that suits you on those, then use cheaper order habits on whichever you choose. For each exchange in depth, read the <a href="binance-futures-fees.html">Binance futures fees guide</a> and the <a href="deepcoin-futures-fees.html">Deepcoin futures fees guide</a>, or see <a href="deepcoin-vs-bitget-futures-fees.html">Deepcoin vs Bitget</a> and <a href="binance-vs-okx-futures-fees.html">Binance vs OKX</a>. Every venue we list is sorted by fee after rebate in the <a href="../index.html#venues">exchange ranking</a>, and the <a href="../tools/futures-fee-calculator.html">futures fee calculator</a> runs your own numbers.</p>

<h2>How to sign up and claim the rebate</h2>
<ol class="gd-steps">
  <li><div><b>Check that the exchange serves your country</b><p>Binance and Deepcoin each decide where they operate. Read their terms for your country of residence first.</p></div></li>
  <li><div><b>Open a new account through our link</b><p><a href="{sign64b}" target="_blank" rel="sponsored nofollow noopener">Sign up to Binance ({rb64}% back)</a> or <a href="{sign64d}" target="_blank" rel="sponsored nofollow noopener">sign up to Deepcoin ({rd64}% back)</a>. The referral travels with the link, so there is no code to type. It only works for a new account. Binance step by step: <a href="binance-sign-up.html">Binance sign-up guide</a>.</p></div></li>
  <li><div><b>Secure and verify the account</b><p>Turn on two-factor authentication and complete identity verification when asked. On Deepcoin you can also set an anti-phishing code under avatar → Security Settings (<a href="{DC_PHISH}" target="_blank" rel="noopener">how to set it</a>).</p></div></li>
  <li><div><b>Copy your UID</b><p>Binance: see <a href="binance-uid.html">how to find your Binance UID</a>. Deepcoin: the help centre article "How to view my UID / invitation link" shows it under Account Settings.</p></div></li>
  <li><div><b>Send the exchange name and your UID on Telegram</b><p>Message <a href="{tg_dm}" target="_blank" rel="noopener">@{config['telegram_dm']}</a>, for example "Binance + 12345678". We confirm within 24 hours. Never send a password, 2FA code or API key; we will never ask for them.</p></div></li>
  <li><div><b>Get paid every Monday</b><p>Last week's rebate on your futures trading fees arrives in USDT. The minimum payout is 10 USDT; smaller amounts roll over to the next week.</p></div></li>
</ol>
<p class="src">More: <a href="../exchanges/binance.html">Binance referral page</a> · <a href="../exchanges/deepcoin.html">Deepcoin referral page</a>.</p>

<div class="gd-risk">
  <h2>Before you trade</h2>
  <p>Perpetual futures are leveraged, and you can lose your whole margin quickly, sometimes in a single move. A lower fee or a rebate reduces costs; it does not make a losing strategy profitable, and it is not income. Keep leverage low, know that stops can slip, and only trade money you can afford to lose.</p>
  <p style="margin-top:12px">Binance and Deepcoin each decide which countries they serve, so check their terms for where you live. This site is not for residents of the Republic of Korea or the United States, or of any place where the exchange is not allowed to serve you. Nothing here is investment advice or a view on any price, including BNB's. {config['brand']} earns referral commissions from both exchanges and shares part of them with you as the rebate.</p>
</div>
"""
    faqs64 = [
        ("Is Binance or Deepcoin cheaper for futures?",
         f"At list price Binance is cheaper on taker fills: {pct(BN_TAKER)} against Deepcoin's {pct(DC_TAKER)}, with {pct(BN_MAKER)} maker on both (Binance checked 11 Dec 2026, Deepcoin 12 Dec 2026). After {config['brand']}'s rebates, {rb64}% on Binance and {rd64}% on Deepcoin, Binance's effective taker rate is {p4d(b_t64)} against {p4d(d_t64)}, while Deepcoin's effective maker rate is lower, {p4d(d_m64)} against {p4d(b_m64)}."),
        ("Does the BNB discount work together with the rebate?",
         f"Yes. Binance takes {BN_BNB}% off standard USDⓈ-M futures fees paid in BNB held in the futures wallet, and the rebate is a share of the fee you actually paid. With both, the effective Binance rate is {p4d(bb_m64)} maker and {p4d(bb_t64)} taker."),
        ("Does the rebate cover funding on Binance or Deepcoin?",
         "No. Funding passes between long and short holders, not to the exchange, so only trading fees are rebated. Binance settles every 8 hours by default; Deepcoin sets the interval per contract."),
    ]
    out.append(dict(
        slug="binance-vs-deepcoin-futures-fees",
        venue=xb64,
        title=f"Binance vs Deepcoin Futures Fees 2026: Which Is Cheaper After Rebate? | {config['brand']}",
        h1="Binance vs Deepcoin: <em>it depends how you fill.</em>",
        crumb="Binance vs Deepcoin fees",
        desc=(f"Binance vs Deepcoin futures fees: {pct(BN_MAKER)}/{pct(BN_TAKER)} vs {pct(DC_MAKER)}/{pct(DC_TAKER)}. A month of trades in dollars, "
              f"the BNB discount, funding, and the rate after {rb64}% / {rd64}% rebates."),
        lede=(f"Binance charges less to take, Deepcoin gives more back. After {rb64}% and {rd64}% rebates, one wins on market orders "
              "and the other on resting limit orders. Here is the maths in dollars."),
        published="2026-12-23", modified="2026-12-23", checked="11 Dec 2026 (Binance) · 12 Dec 2026 (Deepcoin)",
        keyword="binance vs deepcoin",
        body=body64, faqs=faqs64, signup=sign64b,
        side_big=p4d(b_t64), side_label=f"Binance taker you effectively pay after the {rb64}% rebate (Deepcoin: {p4d(d_t64)})",
    ))
    return out


def _with_mid_cta(body, g, v, esc):
    """E3: one compact sign-up card before the 3rd <h2>, so long guides have a button between the top and the bottom steps."""
    parts = body.split("<h2")
    if len(parts) < 4:
        return body
    card = (f'<div class="gd-mid" data-place="guide-mid"><div><span class="label">{esc(v["name"])} · {v["rebate"]}% rebate</span>'
            f'<span class="fine">{esc(g["side_label"])}</span></div>'
            f'<a class="btn" href="{esc(g["signup"])}" target="_blank" rel="sponsored nofollow noopener">Sign up to {esc(v["name"])} · {v["rebate"]}% back</a></div>')
    return "<h2".join(parts[:3]) + card + "<h2" + "<h2".join(parts[3:])


def build_guides(head, header, footer, esc, common_js, config, fab, venues, pct, net, link, tg_dm):
    """Returns [(slug, page_html)] for every guide; build.py writes guides/<slug>.html."""
    V = {v["slug"]: v for v in venues}
    pages = []
    for g in _guides(V, pct, net, link, config, tg_dm):
        canonical = f"{config['domain']}/guides/{g['slug']}.html"
        h1_plain = g["h1"].replace("<em>", "").replace("</em>", "")
        ld = [
            {"@context": "https://schema.org", "@type": "Article", "headline": h1_plain, "description": g["desc"],
             "datePublished": g["published"], "dateModified": g["modified"], "mainEntityOfPage": canonical,
             "image": f"{config['domain']}/assets/og/{g['slug']}.png",
             "author": {"@type": "Organization", "name": config["brand"], "url": config["domain"] + "/"},
             "publisher": {"@type": "Organization", "name": config["brand"], "url": config["domain"] + "/"}},
            {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faqs"]]},
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": config["brand"], "item": config["domain"] + "/"},
                {"@type": "ListItem", "position": 2, "name": "Guides", "item": f"{config['domain']}/guides/"},
                {"@type": "ListItem", "position": 3, "name": g["crumb"], "item": canonical}]},
        ]
        ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld)
        v = g["venue"]
        hd = head(g["title"], g["desc"], canonical, ld_html).replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">', 1)
        hd = hd.replace(f"{config['domain']}/assets/og.png", f"{config['domain']}/assets/og/{g['slug']}.png")
        page = hd + f"""<style>{CSS}</style><!--BODY-->{header('../')}
<main>
  <div class="wrap"><nav class="crumbs" aria-label="Breadcrumb" style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);padding-block:18px"><a href="../index.html" style="text-decoration:none">{config['brand']}</a> / <a href="./" style="text-decoration:none">Guides</a> / {esc(g['crumb'])}</nav></div>
  <section class="gd-hero"><div class="wrap">
    <span class="label">Guide · Fees</span>
    <h1>{g['h1']}</h1>
    <p class="lede">{esc(g['lede'])}</p>
    <div class="gd-top" data-place="guide-top">
      <div class="row"><span class="label">{esc(v['name'])} · {v['rebate']}% rebate</span><b class="num">{esc(g['side_big'])}</b></div>
      <span class="fine">{esc(g['side_label'])}</span>
      <a class="btn" href="{esc(g['signup'])}" target="_blank" rel="sponsored nofollow noopener">Sign up to {esc(v['name'])} · {v['rebate']}% back</a>
    </div>
    <div class="gd-meta"><span class="label">By the {config['brand']} desk</span><span class="label">Fees checked {esc(g['checked'])}</span><span class="label">Not for KR / US residents</span></div>
  </div></section>
  <div class="wrap gd">
    <article class="gd-body">
      {_with_mid_cta(g['body'], g, v, esc)}
      <section class="gd-faq" aria-labelledby="gdFaq">
        <h2 id="gdFaq">Questions</h2>
        <div class="faq">{''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in g['faqs'])}</div>
      </section>
    </article>
    <aside class="gd-side" aria-label="{esc(v['name'])} rebate">
      <div class="gd-card" data-place="guide-side">
        <span class="label">{esc(v['name'])} · {v['rebate']}% rebate</span>
        <b class="big num">{esc(g['side_big'])}</b>
        <span class="fine">{esc(g['side_label'])}</span>
        <a class="btn" href="{esc(g['signup'])}" target="_blank" rel="sponsored nofollow noopener">Sign up to {esc(v['name'])}</a>
        <a class="btn line" href="{tg_dm}" target="_blank" rel="noopener">Send my UID</a>
      </div>
      <div class="gd-card">
        <span class="label">Compare first</span>
        <a href="../index.html#venues">All 12 exchanges ranked by fee</a>
        <a href="../tools/futures-fee-calculator.html">Fee calculator: your monthly cost</a>
        <a href="../exchanges/{v['slug']}.html">{esc(v['name'])} referral page</a>
      </div>
    </aside>
  </div>
</main>
{footer('../')}
{fab}
<script>window.HOME="../index.html"; window.LANG="en";
{common_js}
btcPill();</script>"""
        pages.append((g["slug"], page, canonical))
    return pages


HUB_CSS = """
.gh-list{list-style:none;margin:0;padding:0;border-top:1px solid var(--ink);counter-reset:g}
.gh-list li{counter-increment:g;border-bottom:1px solid var(--hair)}
.gh-list a{display:grid;grid-template-columns:56px minmax(0,1fr) auto;gap:6px 18px;align-items:baseline;padding-block:26px;text-decoration:none;color:inherit}
.gh-list a::before{content:counter(g,upper-roman);font-family:var(--display);font-style:italic;font-size:24px;color:var(--tone);line-height:1.2}
.gh-list h2{font-size:clamp(24px,3vw,34px);line-height:1.12;margin:0;grid-column:2}
.gh-list p{grid-column:2;margin:6px 0 0;font-size:16px;font-weight:300;line-height:1.6;color:var(--muted);max-width:62ch}
.gh-list .when{grid-column:3;grid-row:1;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);white-space:nowrap}
.gh-list a:hover h2{text-decoration:underline;text-underline-offset:5px;text-decoration-thickness:1px}
@media (max-width:640px){.gh-list a{grid-template-columns:40px minmax(0,1fr)}.gh-list .when{grid-column:2;grid-row:auto;margin-top:8px}}
.gh-tools{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px 40px;margin-top:56px}
"""


def build_hub(head, header, footer, esc, common_js, config, fab, venues, pct, net, link, tg_dm):
    """guides/index.html — one crawlable index of every guide (newest first) + the calculator. 2026-11-18 strategy meeting."""
    V = {v["slug"]: v for v in venues}
    gs = sorted(_guides(V, pct, net, link, config, tg_dm), key=lambda g: g["published"], reverse=True)
    canonical = f"{config['domain']}/guides/"
    title = f"Crypto Futures Fee Guides: Maker/Taker, Funding, Rebates | {config['brand']}"
    desc = ("Plain-English guides to what crypto futures trading really costs: maker vs taker fees, funding, "
            "break-even price, scalping costs and how fee rebates work, with dollar examples.")
    import datetime as _dt
    def _d(iso):
        d = _dt.date.fromisoformat(iso); return f"{d.day} {d.strftime('%b')} {d.year}"
    ld = [
        {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Crypto futures fee guides", "description": desc, "url": canonical,
         "mainEntity": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "url": f"{config['domain']}/guides/{g['slug']}.html", "name": g["h1"].replace("<em>", "").replace("</em>", "")}
             for i, g in enumerate(gs)]}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": config["brand"], "item": config["domain"] + "/"},
            {"@type": "ListItem", "position": 2, "name": "Guides", "item": canonical}]},
    ]
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld)
    items = "".join(
        f'<li><a href="{g["slug"]}.html"><h2>{esc(g["h1"].replace("<em>", "").replace("</em>", ""))}</h2>'
        f'<span class="when">{_d(g["published"])}</span><p>{esc(g["desc"])}</p></a></li>' for g in gs)
    hd = head(title, desc, canonical, ld_html).replace(f"{config['domain']}/assets/og.png", f"{config['domain']}/assets/og/guides.png")
    page = hd + f"""<style>{CSS}{HUB_CSS}</style><!--BODY-->{header('../')}
<main>
  <div class="wrap"><nav class="crumbs" aria-label="Breadcrumb" style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);padding-block:18px"><a href="../index.html" style="text-decoration:none">{config['brand']}</a> / Guides</nav></div>
  <section class="gd-hero"><div class="wrap">
    <span class="label">Guides · {len(gs)} so far</span>
    <h1>What futures trading <em>really</em> costs.</h1>
    <p class="lede">Fees are the one cost of trading you can see before you place the order. These guides work through it in dollars: maker or taker, funding, where you break even, and what a rebate gives back. Every fee number is checked on the exchange's own page, with the date in the text.</p>
  </div></section>
  <div class="wrap" style="padding-block:clamp(40px,6vw,80px)">
    <ol class="gh-list">{items}</ol>
    <div class="gh-tools">
      <div class="gd-card"><span class="label">Tool</span><a href="../tools/futures-fee-calculator.html">Futures fee calculator: your monthly cost on 9 exchanges, before and after rebate</a></div>
      <div class="gd-card"><span class="label">Compare</span><a href="../index.html#venues">All exchanges ranked by fee after rebate</a></div>
    </div>
    <p class="fine" style="margin-top:40px;color:var(--muted)">Education only, not financial advice. Not for residents of Korea or the US.</p>
  </div>
</main>
{footer('../')}
{fab}
<script>window.HOME="../index.html"; window.LANG="en";
{common_js}
btcPill();</script>"""
    return page, canonical
