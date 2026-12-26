import pytest
from playwright.sync_api import sync_playwright

BASE_URL = "https://www.demoblaze.com"
@pytest.fixture
def page(request):
    viewport = getattr(request, "param", {"width":1280,"height":720})
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(viewport=viewport)
        page = context.new_page()
        page.set_default_timeout(15000)
        page.goto(BASE_URL, wait_until="domcontentloaded")
        yield page
        context.close()
        browser.close()


