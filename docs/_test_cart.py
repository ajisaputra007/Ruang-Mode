import os
from playwright.sync_api import sync_playwright
BASE='http://127.0.0.1:8000'
CHROME=r'C:\Program Files\Google\Chrome\Application\chrome.exe'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME, headless=True)
    ctx=b.new_context(viewport={'width':1440,'height':900})
    page=ctx.new_page()
    page.goto(BASE+'/login')
    page.fill('input[name=email]','rina@email.com')
    page.fill('input[name=password]','password')
    page.click('button[type=submit]')
    page.wait_for_url('**/store')
    page.goto(BASE+'/store/product/1')
    page.wait_for_timeout(1000)
    print('size buttons', page.locator('button.size-btn').count(), 'color buttons', page.locator('button.color-btn').count())
    print('btn disabled before', page.locator('#addToCartBtn').is_disabled())
    page.click('button.size-btn:has-text("L")')
    page.click('button.color-btn:has-text("Floral Pink")')
    page.wait_for_timeout(300)
    print('btn disabled after', page.locator('#addToCartBtn').is_disabled())
    print('size value', page.input_value('#selectedSize'), 'color', page.input_value('#selectedColor'))
    page.click('#addToCartBtn')
    page.wait_for_timeout(2000)
    print('url', page.url)
    print(page.locator('body').inner_text()[:800])
    b.close()
