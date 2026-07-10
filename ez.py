import sys
import asyncio
from playwright.async_api import async_playwright

async def ez(url):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        res = None

        async def check_ratio(req):
            nonlocal res
            url_req = req.url
            if "dotrab.com" in url_req or "sharecloudy.com" in url_req:
                res = url_req
                print(res)

        page.on("request", check_ratio)

        try:
            await page.goto(url, wait_until="load", timeout=60000)
            await asyncio.sleep(4)
            await page.click(".vjs-big-play-button, [class*='play'], #play, button")
            await asyncio.sleep(6)
        except:
            pass
        finally:
            await browser.close()
        return res

async def main():
    if len(sys.argv) < 2:
        sys.exit(1)
    
    url = sys.argv[1]
    final = await ez(url)
    
    if final:
        print(f"\n{final}")
    else:
        print("\nPas trouver.")

if __name__ == "__main__":
    asyncio.run(main())
