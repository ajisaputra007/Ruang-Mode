import os, sys, json, time
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright

BASE = 'http://127.0.0.1:8000'
OUT = os.path.abspath('docs/screenshots')
os.makedirs(OUT, exist_ok=True)
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

results = {}

def shot(page, name, full=False):
    page.wait_for_timeout(800)
    path = os.path.join(OUT, name + '.png')
    page.screenshot(path=path, full_page=full)
    print('SHOT', name, page.url, page.title())
    return path

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=CHROME, headless=True)
    ctx = browser.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=1.25)
    page = ctx.new_page()
    page.set_default_timeout(20000)

    # Login
    page.goto(BASE + '/login', wait_until='domcontentloaded')
    page.wait_for_timeout(1500)
    shot(page, '01-login')
    results['login_title'] = page.title()

    # Register
    page.goto(BASE + '/register', wait_until='domcontentloaded')
    page.wait_for_timeout(1000)
    shot(page, '02-register')

    # Invalid login test
    page.goto(BASE + '/login', wait_until='domcontentloaded')
    page.fill('input[name=email]', 'rina@email.com')
    page.fill('input[name=password]', 'salah')
    page.click('button[type=submit]')
    page.wait_for_timeout(1000)
    results['invalid_login_error'] = page.locator('.bg-red-50').first.inner_text() if page.locator('.bg-red-50').count() else 'NO ERROR'
    shot(page, '03-login-error')

    # Login as customer
    page.goto(BASE + '/login', wait_until='domcontentloaded')
    page.fill('input[name=email]', 'rina@email.com')
    page.fill('input[name=password]', 'password')
    page.click('button[type=submit]')
    page.wait_for_url('**/store', timeout=15000)
    page.wait_for_timeout(2500)
    shot(page, '04-store-home')
    results['after_login_url'] = page.url

    # search test
    page.fill('input[name=search]', 'Blouse')
    page.click('button:has-text("Filter")')
    page.wait_for_timeout(1500)
    results['search_count'] = page.locator('#products a:has-text("Blouse")').count()
    shot(page, '05-store-search')

    # reset
    page.goto(BASE + '/store', wait_until='domcontentloaded')
    page.wait_for_timeout(1500)

    # product detail
    page.click('a:has-text("Blouse Floral Premium")')
    page.wait_for_timeout(2000)
    shot(page, '06-product-detail')
    results['product_detail_title'] = page.locator('h1').first.inner_text()

    # choose size L and color
    page.click('button.size-btn:has-text("L")')
    page.click('button.color-btn:has-text("Floral Pink")')
    page.fill('#qtyInput', '2')
    page.click('#addToCartBtn')
    page.wait_for_url('**/store/cart', timeout=15000)
    page.wait_for_timeout(1500)
    shot(page, '07-cart')
    results['cart_url'] = page.url
    results['cart_text'] = page.locator('body').inner_text()[:500]

    # checkout
    page.click('button:has-text("Perbarui & Checkout")')
    page.wait_for_url('**/store/checkout', timeout=15000)
    page.wait_for_timeout(1200)
    shot(page, '08-checkout')
    results['checkout_title'] = page.title()

    # fill checkout step by step
    page.fill('textarea[name=shipping_address]', 'Jl. Sudirman No. 15, Jakarta')
    page.click('button:has-text("Lanjut ke Pembayaran")')
    page.wait_for_timeout(600)
    page.check('input[value=transfer]')
    page.click('button:has-text("Review Pesanan")')
    page.wait_for_timeout(600)
    page.fill('textarea[name=notes]', 'Hubungi sebelum pengiriman.')
    shot(page, '08b-checkout-review')
    page.click('button:has-text("Konfirmasi & Buat Pesanan")')
    page.wait_for_url('**/store/orders/*', timeout=20000)
    page.wait_for_timeout(2000)
    shot(page, '09-order-confirmation')
    results['order_url'] = page.url
    results['order_success'] = page.locator('.bg-green-50').first.inner_text() if page.locator('.bg-green-50').count() else 'NO SUCCESS'
    results['order_number'] = page.locator('h1, h2, h3').first.inner_text() if page.locator('h1, h2, h3').count() else ''

    # order history
    page.goto(BASE + '/store/orders', wait_until='domcontentloaded')
    page.wait_for_timeout(1200)
    shot(page, '10-order-history')

    # profile
    page.goto(BASE + '/store/profile', wait_until='domcontentloaded')
    page.wait_for_timeout(1000)
    shot(page, '11-profile')

    # admin
    ctx2 = browser.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=1.25)
    ap = ctx2.new_page()
    ap.set_default_timeout(20000)
    ap.goto(BASE + '/login', wait_until='domcontentloaded')
    ap.fill('input[name=email]', 'admin@fashionstore.id')
    ap.fill('input[name=password]', 'password')
    ap.click('button[type=submit]')
    ap.wait_for_url('**/dashboard', timeout=15000)
    ap.wait_for_timeout(2000)
    shot(ap, '12-admin-dashboard')

    ap.goto(BASE + '/products', wait_until='domcontentloaded')
    ap.wait_for_timeout(1200)
    shot(ap, '13-admin-products')

    ap.goto(BASE + '/categories', wait_until='domcontentloaded')
    ap.wait_for_timeout(1000)
    shot(ap, '14-admin-categories')

    ap.goto(BASE + '/customers', wait_until='domcontentloaded')
    ap.wait_for_timeout(1000)
    shot(ap, '15-admin-customers')

    ap.goto(BASE + '/orders', wait_until='domcontentloaded')
    ap.wait_for_timeout(1200)
    shot(ap, '16-admin-orders')

    # Open first order detail
    ap.click('a:has-text("Detail")')
    ap.wait_for_timeout(1500)
    shot(ap, '17-admin-order-detail')
    results['admin_order_detail_url'] = ap.url

    ap.goto(BASE + '/reports?period=monthly', wait_until='domcontentloaded')
    ap.wait_for_timeout(1500)
    shot(ap, '18-admin-reports')

    # product create form
    ap.goto(BASE + '/products/create', wait_until='domcontentloaded')
    ap.wait_for_timeout(1000)
    shot(ap, '19-admin-product-create')

    # order create form
    ap.goto(BASE + '/orders/create', wait_until='domcontentloaded')
    ap.wait_for_timeout(1000)
    shot(ap, '20-admin-order-create')

    browser.close()

print(json.dumps(results, indent=2, ensure_ascii=False))
with open(os.path.join(OUT, 'results.json'), 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2, ensure_ascii=False)
