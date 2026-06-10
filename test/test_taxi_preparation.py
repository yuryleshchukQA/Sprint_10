import allure

from data import TestData


@allure.suite("Подготовка к заказу такси")
class TestTaxiPreparation:
    @allure.title("После переключения на «Быстрый» активен соответствующий таб")
    def test_fast_route_mode_is_active_after_switch(self, fast_route_mode):
        pages = fast_route_mode
        assert pages.route.is_route_mode_active(TestData.ROUTE_MODE_FAST)

    @allure.title("При переключении Оптимальный/Быстрый меняется информация о маршруте")
    def test_route_info_differs_between_optimal_and_fast(self, compared_route_modes):
        _, optimal_info, fast_info = compared_route_modes
        assert optimal_info != fast_info

    @allure.title("Информация маршрута «Оптимальный» содержит время в пути")
    def test_optimal_route_info_contains_travel_time(self, optimal_route_mode):
        pages = optimal_route_mode
        assert "мин" in pages.route.get_route_info_text()

    @allure.title("Информация маршрута «Быстрый» содержит время в пути")
    def test_fast_route_info_contains_travel_time(self, fast_route_mode):
        pages = fast_route_mode
        assert "мин" in pages.route.get_route_info_text()

    @allure.title("Вид маршрута «Свой» становится активным")
    def test_custom_route_mode_is_active(self, custom_route_mode):
        pages = custom_route_mode
        assert pages.route.is_route_mode_active(TestData.ROUTE_MODE_CUSTOM)

    @allure.title("При виде маршрута «Свой» отображается панель типов передвижения")
    def test_custom_route_mode_shows_transport_picker(self, custom_route_mode):
        pages = custom_route_mode
        assert pages.route.is_transport_picker_displayed()

    @allure.title("При виде маршрута «Свой» доступно 6 типов передвижения")
    def test_custom_route_mode_shows_six_transport_types(self, custom_route_mode):
        pages = custom_route_mode
        assert pages.route.get_transport_types_count() == 6

    @allure.title("Тип передвижения «Машина» становится активным после выбора")
    def test_car_transport_type_is_active_after_selection(self, custom_route_with_car):
        pages = custom_route_with_car
        assert pages.route.is_transport_type_active_by_index(0)

    @allure.title("Тип передвижения «Драйв» становится активным после выбора")
    def test_drive_transport_type_is_active_after_selection(self, custom_route_with_drive):
        pages = custom_route_with_drive
        assert pages.route.is_drive_transport_type_active()

    @allure.title("При виде маршрута «Быстрый» активна кнопка «Вызвать такси»")
    def test_fast_route_mode_enables_call_taxi_button(self, fast_route_mode):
        pages = fast_route_mode
        assert pages.route.is_call_taxi_button_enabled()

    @allure.title("При виде «Свой» и типе «Драйв» активна кнопка «Забронировать»")
    def test_book_drive_button_is_enabled(self, custom_route_with_drive):
        pages = custom_route_with_drive
        assert pages.route.is_book_drive_button_enabled()
