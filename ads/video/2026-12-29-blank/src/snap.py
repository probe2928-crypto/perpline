"""빠른 확인용: index.html을 Playwright로 열고 시점별 프레임을 찍어 시트로 묶는다. python3 src/snap.py out.png t1 t2 ..."""
import sys, asyncio, pathlib
from playwright.async_api import async_playwright
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parents[1]
async def main(out, ts):
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto((ROOT/"index.html").as_uri()); await pg.wait_for_timeout(600)
        ims=[]
        for t in ts:
            await pg.evaluate(f"window.dispatchEvent(new CustomEvent('hf-seek',{{detail:{{time:{t}}}}}))")
            f=f"/tmp/claude-0/-home-claude/70bb3967-3b7e-5a65-9744-d28cc86a7304/scratchpad/s_{t}.png"
            await pg.screenshot(path=f); ims.append(Image.open(f).resize((360,640)))
        await b.close()
    W=Image.new("RGB",(364*len(ims),644),"gray")
    for i,im in enumerate(ims): W.paste(im,(i*364+2,2))
    W.save(out)
asyncio.run(main(sys.argv[1],[float(x) for x in sys.argv[2:]]))
