import allure
import pytest

from data import TestData


@allure.suite("Отрисовка блока с выбором маршрута")
class TestRouteBlock:
    @allure.title("Блок выбора маршрута отображается при разных адресах")
    def test_route_block_displayed_for_different_addresses(
        self,
        route_with_different_addresses,
    ):
        pages = route_with_different_addresses
        assert pages.route.is_route_block_displayed()
        assert pages.route.is_route_mode_active(TestData.ROUTE_MODE_FAST)

    @allure.title("При одинаковых адресах отображается блок с текстом «Авто Бесплатно В пути 0 мин.»")
    @pytest.mark.xfail(reason="Блок информации разбит на две строки вместо одной по ТЗ", strict=True)
    def test_route_block_shows_free_auto_for_same_addresses(
        self,
        route_with_same_addresses,
    ):
        pages = route_with_same_addresses
        route_info = pages.route.get_route_info_text()
        expected_info = f"{TestData.SAME_ADDRESS_PRICE} {TestData.SAME_ADDRESS_TIME}"
        assert pages.route.is_route_block_displayed()
        assert expected_info in route_info
