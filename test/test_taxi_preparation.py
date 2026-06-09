import allure

from data import TestData


@allure.suite("Подготовка к заказу такси")
class TestTaxiPreparation:
    @allure.title("Переключение Оптимальный/Быстрый меняет активный таб и стоимость маршрута")
    def test_switching_route_modes_changes_active_tab_and_price(
        self,
        route_with_different_addresses,
    ):
        pages = route_with_different_addresses
        pages.route.select_route_mode(TestData.ROUTE_MODE_OPTIMAL)
        optimal_info = pages.route.get_route_info_text()

        pages.route.select_route_mode(TestData.ROUTE_MODE_FAST)
        fast_info = pages.route.get_route_info_text()

        assert pages.route.is_route_mode_active(TestData.ROUTE_MODE_FAST)
        assert optimal_info != fast_info
        assert "мин" in optimal_info
        assert "мин" in fast_info

    @allure.title("Вид маршрута «Свой» активирует типы передвижения")
    def test_custom_route_mode_activates_transport_types(
        self,
        route_with_different_addresses,
    ):
        pages = route_with_different_addresses
        pages.route.select_route_mode(TestData.ROUTE_MODE_CUSTOM)

        assert pages.route.is_route_mode_active(TestData.ROUTE_MODE_CUSTOM)
        assert pages.route.is_transport_picker_displayed()
        assert pages.route.get_transport_types_count() == 6
        pages.route.select_transport_type_by_index(0)
        assert pages.route.is_transport_type_active_by_index(0)
        pages.route.select_transport_type_by_index(5)
        assert pages.route.is_drive_transport_type_active()

    @allure.title("При виде маршрута «Быстрый» активна кнопка «Вызвать такси»")
    def test_fast_route_mode_enables_call_taxi_button(
        self,
        route_with_different_addresses,
    ):
        pages = route_with_different_addresses
        pages.route.select_route_mode(TestData.ROUTE_MODE_FAST)

        assert pages.route.is_route_mode_active(TestData.ROUTE_MODE_FAST)
        assert pages.route.is_call_taxi_button_enabled()

    @allure.title("При виде «Свой» и типе «Драйв» активна кнопка «Забронировать»")
    def test_custom_route_with_drive_enables_book_button(
        self,
        route_with_different_addresses,
    ):
        pages = route_with_different_addresses
        pages.route.select_route_mode(TestData.ROUTE_MODE_CUSTOM)
        pages.route.select_drive_transport_type()

        assert pages.route.is_drive_transport_type_active()
        assert pages.route.is_book_drive_button_enabled()
