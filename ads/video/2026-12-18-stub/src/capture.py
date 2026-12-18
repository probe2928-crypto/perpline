"""실제 Binance 가이드 페이지 상단(제목·0.025% 카드·버튼·확인일)를 로컬 파일에서 캡처(외부 요청 차단, 폰트는 로컬 woff2)."""
import pathlib, asyncio
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]
SITE = ROOT.parents[2]
F = ROOT / "assets/fonts"
CSS = "".join(f'@font-face{{font-family:"{fam}";font-style:{st};font-weight:{w};src:url("file://{F/fn}") format("woff2")}}'
  for fam, st, w, fn in [("DM Serif Display","normal",400,"dm-serif-display-latin-400-normal.woff2"),("DM Serif Display","italic",400,"dm-serif-display-latin-400-italic.woff2"),
   ("Jost","normal",300,"jost-latin-300-normal.woff2"),("Jost","normal",400,"jost-latin-400-normal.woff2"),("Jost","normal",500,"jost-latin-500-normal.woff2"),("Jost","normal",600,"jost-latin-600-normal.woff2")])
HIDE = "header,nav,.btc-pill,#btcPill,.gbar,.gsticky,img,iframe,[class*=chat],[id*=chat]{display:none!important}"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 430, "height": 1400}, device_scale_factor=3)
        async def route(r):
            u = r.request.url
            if u.startswith("file://"): return await r.continue_()
            if "fonts.googleapis.com" in u: return await r.fulfill(status=200, content_type="text/css", body=CSS)
            return await r.abort()
        await pg.route("**/*", route)
        await pg.goto((SITE / "guides/binance-futures-fees.html").as_uri(), wait_until="load")
        await pg.add_style_tag(content=HIDE); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
        box = await pg.evaluate("""()=>{const h=document.querySelector('.gd-hero');const q=h.getBoundingClientRect();
          const r=s=>{const e=h.querySelector(s).getBoundingClientRect();return [e.left-q.left,e.top-q.top,e.width,e.height]};
          return {x:q.left,y:q.top+scrollY,w:q.width,h:q.height,num:r('.gd-top .num'),fine:r('.gd-top .fine'),btn:r('.gd-top .btn'),meta:r('.gd-meta'),top:r('.gd-top'),h1:r('h1')}}""")
        print(box)
        await pg.screenshot(path=str(ROOT / "assets/img/page-hero.png"), clip={"x": box["x"], "y": box["y"], "width": box["w"], "height": box["h"]}, full_page=True)
        await b.close()
asyncio.run(main())
