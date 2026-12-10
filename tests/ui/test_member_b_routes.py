import json
import re

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


pytestmark = [pytest.mark.ui, pytest.mark.regression]
PRODUCT_LIST = re.compile(r"/products(?:\?.*)?$")
EMPTY_PAGE = {
    "current_page": 1,
    "data": [],
    "from": None,
    "last_page": 1,
    "per_page": 9,
    "to": None,
    "total": 0,
}


def test_blocking_images_keeps_catalogue_usable(page):
    """Goal: verify the catalogue remains usable when image requests are blocked.
    Precondition: image requests are aborted with page.route. Expected: product names render while image requests fail."""
    blocked_images = []

    def block_image(route):
        blocked_images.append(route.request.url)
        route.abort()

    page.route(re.compile(r"\.(?:png|jpe?g|webp|avif|svg)(?:\?.*)?$", re.I), block_image)
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    assert blocked_images, "No image requests were blocked"


def test_mocked_empty_catalogue_shows_empty_state(page):
    """Goal: verify the UI handles an empty products API response.
    Precondition: /products is mocked with an empty, valid paginated response. Expected: empty state is visible and no product card is rendered."""
    page.route(
        PRODUCT_LIST,
        lambda route: route.fulfill(
            status=200, content_type="application/json", body=json.dumps(EMPTY_PAGE)
        ),
    )
    home = HomePage(page).open()
    expect(home.no_results).to_have_text("There are no products found.")
    expect(home.product_names).to_have_count(0)
