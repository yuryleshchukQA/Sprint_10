import allure

from data import TestData


@allure.suite("Отрисовка маршрута")
class TestRouteRendering:
    @allure.title("На карте отображаются две точки маршрута при разных адресах")
    def test_map_shows_two_route_points_for_different_addresses(
        self,
        route_with_different_addresses,
    ):
        pages = route_with_different_addresses
        assert pages.main.is_map_displayed()
        assert pages.main.get_route_markers_count() == 2

    @allure.title("Поля «Откуда» и «Куда» доступны на главной странице")
    def test_address_fields_are_displayed_on_main_page(self, open_main_page):
        pages = open_main_page
        pages.main.fill_from_address(TestData.HAMOVNICHESKY)
        pages.main.fill_to_address(TestData.ZUBOVSKY)
        pages.route.wait_route_block_visible()
        assert pages.route.is_route_block_displayed()
