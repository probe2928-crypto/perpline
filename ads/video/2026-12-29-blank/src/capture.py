"""실제 가이드 '가입 후 레퍼럴 코드 추가' 페이지를 로컬 파일에서 캡처(외부 요청 차단, 폰트는 로컬 woff2, 로고·헤더·시세 숨김)."""
import pathlib, asyncio, json
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]
SITE = ROOT.parents[2]
F = ROOT / "assets/fonts"
CSS = "".join(f'@font-face{{font-family:"{fam}";font-style:{st};font-weight:{w};src:url("file://{F/fn}") format("woff2")}}'
  for fam, st, w, fn in [("DM Serif Display","normal",400,"dm-serif-display-latin-400-normal.woff2"),("DM Serif Display","italic",400,"dm-serif-display-latin-400-italic.woff2"),
   ("Jost","normal",300,"jost-latin-300-normal.woff2"),("Jost","normal",400,"jost-latin-400-normal.woff2"),("Jost","normal",500,"jost-latin-500-normal.woff2"),("Jost","normal",600,"jost-latin-600-normal.woff2")])
HIDE = "header,nav,.btc-pill,#btcPill,.gbar,.gsticky,img,iframe,[class*=chat],[id*=chat],[class*=popup],[class*=topbar],.fab,.help{display:none!important}"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 430, "height": 1400}, device_scale_factor=3)
        async def route(r):
            u = r.request.url
            if u.startswith("file://"): return await r.continue_()
            if "fonts.googleapis.com" in u: return await r.fulfill(status=200, content_type="text/css", body=CSS)
            return await r.abort()
        await pg.route("**/*", route)
        await pg.goto((SITE / "guides/add-referral-code-after-sign-up.html").as_uri(), wait_until="load")
        await pg.add_style_tag(content=HIDE); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(500)
        # 셋째 열(원문 인용)만 숨긴 실제 페이지 렌더: 거래소·판정 두 열이 페이지 자체 CSS로 다시 흐른다
        await pg.add_style_tag(content="table th:nth-child(3),table td:nth-child(3){display:none!important} table{background:#FBF4EC}")
        await pg.wait_for_timeout(200)
        r = await pg.evaluate("""()=>{const t=document.querySelector('table');let h=t.previousElementSibling;while(h&&!/^H[1-6]$/.test(h.tagName))h=h.previousElementSibling;
          const a=(h||t).getBoundingClientRect(),b=t.getBoundingClientRect();const rows=[...t.querySelectorAll('tr')].map(r=>[r.innerText.replace(/\\s+/g,' ').slice(0,30),r.getBoundingClientRect().top-a.top,r.getBoundingClientRect().height]);
          return {x:0,y:a.top+scrollY-24,w:430,h:b.bottom-a.top+48,rows,head:h?h.innerText:null}}""")
        print(json.dumps(r))
        await pg.screenshot(path=str(ROOT / "assets/img/table.png"), clip={"x":r["x"],"y":r["y"],"width":r["w"],"height":r["h"]}, full_page=True)
        info = await pg.evaluate("""()=>{const t=document.querySelector('table');const q=t.getBoundingClientRect();
          return {table:[q.left,q.top+scrollY,q.width,q.height], h1:(()=>{const e=document.querySelector('h1').getBoundingClientRect();return [e.left,e.top+scrollY,e.width,e.height]})(),
          rows:[...t.querySelectorAll('tr')].map(r=>{const e=r.getBoundingClientRect();return [r.innerText.slice(0,40),e.top+scrollY,e.height]})}}""")
        print(json.dumps(info))
        await b.close()
asyncio.run(main())
