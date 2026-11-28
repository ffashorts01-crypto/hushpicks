# Screenshots of the local preview (run: python3 scripts/shoot.py). Output: /workspace/adult-reviews/site-screenshots/
import asyncio
from playwright.async_api import async_playwright
BASE="http://127.0.0.1:4321"; OUT="/workspace/adult-reviews/site-screenshots"
PAGES=[("home","/"),("hub-cam-sites","/cam-sites/"),("best-ai-girlfriend-apps","/best/ai-girlfriend-apps/")]
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome",headless=True)
        for dev,vp,scale in [("desktop",{"width":1280,"height":800},1),("mobile",{"width":390,"height":844},2)]:
            ctx=await b.new_context(viewport=vp,device_scale_factor=scale,is_mobile=(dev=="mobile"),has_touch=(dev=="mobile"))
            await ctx.add_cookies([{"name":"hp_age","value":"1","url":BASE}])
            for name,path in PAGES:
                p=await ctx.new_page(); await p.goto(BASE+path,wait_until="networkidle"); await p.wait_for_timeout(500)
                await p.screenshot(path=f"{OUT}/{name}-{dev}.png",full_page=True); await p.close()
            await ctx.close()
            ctx=await b.new_context(viewport=vp,device_scale_factor=scale,is_mobile=(dev=="mobile"))
            p=await ctx.new_page(); await p.goto(BASE+"/",wait_until="networkidle"); await p.wait_for_timeout(400)
            await p.screenshot(path=f"{OUT}/agegate-{dev}.png"); await ctx.close()
        await b.close()
asyncio.run(main())
