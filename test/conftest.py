import os

import pytest
from selenium import webdriver

from helpers import RouteSetup
from pages.main_page import MainPage
from pages.order_status_page import OrderStatusPage
from pages.route_page import RoutePage
from pages.taxi_order_page import TaxiOrderPage


class Pages:
    def __init__(self, driver):
        self.main = MainPage(driver)
        self.route = RoutePage(driver)
        self.taxi_order = TaxiOrderPage(driver)
        self.order_status = OrderStatusPage(driver)


@pytest.fixture(scope="function", params=("chrome",))
def driver(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-search-engine-choice-screen")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    if os.getenv("CI"):
        options.add_argument("--headless=new")

    remote_url = request.config.getoption("--remote-url", default=None)
    if remote_url:
        drv = webdriver.Remote(command_executor=remote_url, options=options)
    else:
        drv = webdriver.Chrome(options=options)

    yield drv
    drv.quit()


@pytest.fixture
def pages(driver):
    return Pages(driver)


@pytest.fixture
def open_main_page(pages):
    return RouteSetup.open_main_page(pages)


@pytest.fixture
def route_with_different_addresses(open_main_page):
    return RouteSetup.prepare_different_addresses(open_main_page)


@pytest.fixture
def route_with_same_addresses(open_main_page):
    return RouteSetup.prepare_same_addresses(open_main_page)


@pytest.fixture
def fast_route_mode(route_with_different_addresses):
    return RouteSetup.prepare_fast_route_mode(route_with_different_addresses)


@pytest.fixture
def optimal_route_mode(route_with_different_addresses):
    return RouteSetup.prepare_optimal_route_mode(route_with_different_addresses)


@pytest.fixture
def compared_route_modes(route_with_different_addresses):
    return RouteSetup.prepare_compared_route_modes(route_with_different_addresses)


@pytest.fixture
def custom_route_mode(route_with_different_addresses):
    return RouteSetup.prepare_custom_route_mode(route_with_different_addresses)


@pytest.fixture
def custom_route_with_car(route_with_different_addresses):
    return RouteSetup.prepare_custom_route_with_car(route_with_different_addresses)


@pytest.fixture
def custom_route_with_drive(route_with_different_addresses):
    return RouteSetup.prepare_custom_route_with_drive(route_with_different_addresses)


@pytest.fixture
def taxi_order_form(route_with_different_addresses):
    return RouteSetup.prepare_taxi_order_form(route_with_different_addresses)


@pytest.fixture
def submitted_taxi_order(route_with_different_addresses):
    return RouteSetup.prepare_submitted_taxi_order(route_with_different_addresses)


@pytest.fixture
def taxi_search_window(submitted_taxi_order):
    pages, _ = submitted_taxi_order
    pages.order_status.wait_search_window_visible()
    return pages


@pytest.fixture
def taxi_completed_order(submitted_taxi_order):
    pages, _ = submitted_taxi_order
    pages.order_status.wait_search_window_visible()
    pages.order_status.wait_completed_order_visible()
    return pages


@pytest.fixture
def taxi_order_details(taxi_completed_order):
    taxi_completed_order.order_status.open_details()
    return taxi_completed_order


@pytest.fixture
def taxi_order_details_with_price(submitted_taxi_order):
    pages, selected_price = submitted_taxi_order
    pages.order_status.wait_search_window_visible()
    pages.order_status.wait_completed_order_visible()
    pages.order_status.open_details()
    return pages, selected_price


def pytest_addoption(parser):
    parser.addoption(
        "--remote-url",
        action="store",
        default=None,
        help="URL Selenium Grid / Selenoid",
    )
