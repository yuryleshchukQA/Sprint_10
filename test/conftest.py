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
def taxi_order_form(route_with_different_addresses):
    return RouteSetup.prepare_taxi_order_form(route_with_different_addresses)


def pytest_addoption(parser):
    parser.addoption(
        "--remote-url",
        action="store",
        default=None,
        help="URL Selenium Grid / Selenoid",
    )
