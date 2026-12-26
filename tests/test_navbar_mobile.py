import os
import pytest
from playwright.sync_api import expect
from pages.auth_modal import AuthModal
from pages.contact_modal import ContactModal

MOBILE_VIEWPORTS = [
    {"width": 320, "height": 568},
    {"width": 375, "height": 812},
    {"width": 390, "height": 844},
    {"width": 414, "height": 896},
]

CORE_NAV_LINKS = ("Home", "Contact", "About us", "Cart", "Log in", "Sign up")


def _expand_navbar_if_collapsed(page) -> None:
    toggler = page.locator(".navbar-toggler")
    if toggler.is_visible():
        expanded = toggler.get_attribute("aria-expanded")
        if expanded != "true":
            toggler.click()
            expect(page.locator("#navbarExample")).to_be_visible()


@pytest.mark.parametrize("page", [{"width": 320, "height": 568}], indirect=True)
def test_tc13_hamburger_toggle_opens_collapsed_menu(page):
    toggler = page.locator(".navbar-toggler")
    expect(toggler).to_be_visible()

    contact_link = page.locator("#navbarExample a.nav-link", has_text="Contact")
    expect(contact_link).to_be_hidden()

    toggler.click()
    expect(contact_link).to_be_visible()


@pytest.mark.parametrize(
    "page",
    [{"width": 375, "height": 812}, {"width": 390, "height": 844}],
    indirect=True,
)
def test_tc14_all_core_nav_links_visible_after_expand(page):
    _expand_navbar_if_collapsed(page)

    for label in CORE_NAV_LINKS:
        link = page.locator("#navbarExample a.nav-link", has_text=label).first
        expect(link).to_be_visible()
        box = link.bounding_box()
        assert box is not None and box["width"] > 0 and box["height"] > 0


@pytest.mark.parametrize(
    "page",
    [
        {"width": 320, "height": 568},
        {"width": 375, "height": 812},
        {"width": 414, "height": 896},
    ],
    indirect=True,
)
def test_tc15_no_nav_clipping_overlap_or_horizontal_overflow(page):
    _expand_navbar_if_collapsed(page)
    vp = page.viewport_size

    overflow = page.evaluate(
        "document.documentElement.scrollWidth > document.documentElement.clientWidth"
    )
    assert not overflow, f"Horizontal overflow at {vp}"

    boxes = []
    for label in CORE_NAV_LINKS:
        link = page.locator("#navbarExample a.nav-link", has_text=label).first
        box = link.bounding_box()
        assert box is not None
        assert box["x"] >= -1, f"{label} clipped on left at {vp}: {box}"
        assert box["x"] + box["width"] <= vp["width"] + 1, (
            f"{label} clipped on right at {vp}: {box}"
        )
        boxes.append((label, box))

    # Check for vertical/horizontal overlap between adjacent nav links
    for i in range(len(boxes)):
        name_a, a = boxes[i]
        for j in range(i + 1, len(boxes)):
            name_b, b = boxes[j]
            overlaps_x = a["x"] < b["x"] + b["width"] and b["x"] < a["x"] + a["width"]
            overlaps_y = a["y"] < b["y"] + b["height"] and b["y"] < a["y"] + a["height"]
            assert not (overlaps_x and overlaps_y), (
                f"Nav overlap between {name_a} and {name_b} at {vp}"
            )


@pytest.mark.parametrize("page", [{"width": 390, "height": 844}], indirect=True)
def test_tc16_mobile_contact_click_opens_modal(page):
    contact = ContactModal(page)
    contact.open_contact()
    expect(contact.modal).to_be_visible()


@pytest.mark.parametrize("page", [{"width": 390, "height": 844}], indirect=True)
def test_tc17_viewport_resize_resets_nav_cleanly(page):
    _expand_navbar_if_collapsed(page)
    page.set_viewport_size({"width": 1280, "height": 720})

    for label in CORE_NAV_LINKS:
        link = page.locator("#navbarExample a.nav-link", has_text=label).first
        expect(link).to_be_visible()

    overflow = page.evaluate(
        "document.documentElement.scrollWidth > document.documentElement.clientWidth"
    )
    assert not overflow


@pytest.mark.skipif(
    not (os.getenv("DEMOBLAZE_USER") and os.getenv("DEMOBLAZE_PASS")),
    reason="Set DEMOBLAZE_USER and DEMOBLAZE_PASS for TC-18",
)
@pytest.mark.parametrize("page", [{"width": 375, "height": 812}], indirect=True)
def test_tc18_logged_in_mobile_menu_swaps_auth_links(page):
    username = os.environ["DEMOBLAZE_USER"]
    password = os.environ["DEMOBLAZE_PASS"]

    auth = AuthModal(page)
    auth.login_expect_success(username, password)

    _expand_navbar_if_collapsed(page)
    expect(auth.welcome_label).to_be_visible()
    expect(auth.logout_nav).to_be_visible()
    expect(auth.login_nav).to_be_hidden()

    overflow = page.evaluate(
        "document.documentElement.scrollWidth > document.documentElement.clientWidth"
    )
    assert not overflow, "Overflow in logged-in mobile navbar at 375x812"