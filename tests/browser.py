from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    page=browser.new_page(viewport={"width":390,"height":844},locale='en-US')
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.goto(Path('monitor.html').resolve().as_uri())
    assert page.locator("strong").first.inner_text()=='50 %'
    page.locator("input").fill("0")
    assert page.locator("strong").first.inner_text()=='—'
    page.locator("button").click()
    assert page.locator("h1").inner_text()=='Odczyty szklarni'
    page.goto(Path('index.html').resolve().as_uri())
    page.wait_for_timeout(2400)
    print(errors, page.locator('#moist-pct').inner_text())
    assert page.evaluate('IS_DEMO') and not errors
    assert page.evaluate('obliczWilgotnosc({raw_adc:2000,air_val:2000,water_val:2000})===null')
    browser.close()
