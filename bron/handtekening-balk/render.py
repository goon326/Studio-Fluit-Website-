import sys,asyncio
from playwright.async_api import async_playwright
async def m(s,out):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(device_scale_factor=s,viewport={'width':560,'height':104})
        await pg.goto(__import__('pathlib').Path(__file__).with_name('balk.html').resolve().as_uri()); await pg.wait_for_timeout(300)
        await pg.locator('#b').screenshot(path=out); await b.close()
asyncio.run(m(float(sys.argv[1]),sys.argv[2]))
