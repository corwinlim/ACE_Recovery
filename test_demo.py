"""Run with Python Playwright and system Chromium."""
from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path='/usr/bin/chromium')
    for width in (390, 1280):
        page = browser.new_page(viewport=dict(width=width, height=900))
        page.set_default_timeout(3000)
        page.clock.install(time='2027-01-06T12:00:00')
        page.goto("http://127.0.0.1:8000/")
        assert page.evaluate('document.body.scrollWidth <= innerWidth')
        page.locator('#tasks input').first.check()
        page.click('#check')
        page.click('#daily form button')
        assert page.is_visible('#daily')
        for field in page.locator('#daily form select').all():
            field.select_option('3')
        page.click('#daily form button')
        page.reload()
        assert page.inner_text('#count') == '2 of 4 complete'
        page.click('#check')
        page.select_option('[name=Pain]', '2')
        page.click('#daily form button')
        page.select_option('#metric', 'Pain')
        assert page.locator('.bar').last.inner_text() == '2'
        page.click('#historyBtn')
        assert page.locator('#entries p').count() == 7
        page.click('#closeBtn')
        page.clock.fast_forward(86400000)
        assert page.inner_text('#count') == '0 of 4 complete'
        page.click("#addSession")
        page.fill("#minutes", "0")
        page.click("#sessionForm button")
        assert page.is_visible("#dialysis")
        page.fill("#minutes", "240")
        page.click("#sessionForm button")
        page.reload()
        assert "1 session · 240 min" in page.inner_text("#totals")
        page.click("#sessions button")
        page.fill("#minutes", "180")
        page.click("#sessionForm button")
        assert "1 session · 180 min" in page.inner_text("#totals")
        page.clock.fast_forward(7 * 86400000)
        assert "0 sessions" in page.inner_text("#totals")
        assert "180 min" in page.inner_text("#sessions")
        page.close()
    browser.close()
    print('Mobile and desktop passed')
