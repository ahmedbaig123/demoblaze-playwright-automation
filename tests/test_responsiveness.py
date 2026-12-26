import pytest

@pytest.mark.parametrize(
    "page",
    [
        {"width": 1280, "height": 720},
        {"width": 768, "height": 1024},
        {"width": 390, "height": 844},
    ],
    indirect=True,
)
def test_no_horizontal_overflow_and_images_loaded(page):
    overflow = page.evaluate(
        "document.documentElement.scrollWidth > document.documentElement.clientWidth"
    )
    assert not overflow, f"Horizontal overflow at {page.viewport_size}"

    broken_imgs = page.evaluate(
        """() => Array.from(document.images)
            .filter(img => img.complete && img.naturalWidth === 0)
            .map(img => img.src)"""
    )
    assert broken_imgs == [], f"Broken images found: {broken_imgs}"