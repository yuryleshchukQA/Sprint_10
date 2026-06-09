import allure
import pytest

from data import TestData


@allure.suite("Полный сценарий заказа такси")
class TestTaxiOrderFlow:
    @allure.title("Полный флоу заказа тарифа «Рабочий» от поиска машины до закрытия деталей")
    def test_full_taxi_order_flow(self, route_with_different_addresses):
        pages = route_with_different_addresses
        pages.route.select_route_mode(TestData.ROUTE_MODE_FAST)
        pages.route.click_call_taxi()
        pages.taxi_order.wait_order_form_visible()

        selected_price = pages.taxi_order.get_tariff_price(TestData.TAXI_TARIFF_NAMES[0])
        pages.taxi_order.select_tariff(TestData.TAXI_TARIFF_NAMES[0])
        pages.taxi_order.enable_requirement(TestData.REQUIREMENT_LAPTOP_TABLE)
        pages.taxi_order.submit_order()

        pages.order_status.wait_search_window_visible()
        assert pages.order_status.get_order_title() == TestData.ORDER_SEARCH_TITLE
        assert pages.order_status.is_search_timer_displayed()
        assert pages.order_status.is_cancel_button_displayed()
        assert pages.order_status.is_details_button_displayed()

        pages.order_status.wait_completed_order_visible()
        assert "приедет" in pages.order_status.get_order_title()
        assert pages.order_status.is_car_number_displayed()
        assert pages.order_status.is_driver_rating_displayed()

        pages.order_status.open_details()
        assert TestData.HAMOVNICHESKY.lower() in pages.order_status.get_pickup_address().lower()
        assert TestData.ZUBOVSKY.lower() in pages.order_status.get_destination_address().lower()
        assert pages.order_status.get_payment_method() == TestData.ORDER_PAYMENT_METHOD
        assert TestData.ORDER_COST_LABEL in pages.order_status.get_trip_cost()
        assert selected_price.replace(" ", "") in pages.order_status.get_trip_cost().replace(" ", "")

        pages.order_status.close_order()

    @allure.title("В окне деталей есть кнопка «Отмена» по ТЗ")
    @pytest.mark.xfail(reason="В приложении отсутствует кнопка «Отмена», есть только «Отменить»", strict=True)
    def test_details_window_has_cancel_button(self, route_with_different_addresses):
        pages = route_with_different_addresses
        pages.route.select_route_mode(TestData.ROUTE_MODE_FAST)
        pages.route.click_call_taxi()
        pages.taxi_order.wait_order_form_visible()
        pages.taxi_order.select_tariff(TestData.TAXI_TARIFF_NAMES[0])
        pages.taxi_order.submit_order()
        pages.order_status.wait_completed_order_visible()
        pages.order_status.open_details()

        assert pages.order_status.is_details_cancel_button_displayed()

    @allure.title("Кнопка заказа содержит текст «Ввести номер и заказать»")
    def test_order_button_has_expected_text(self, taxi_order_form):
        pages = taxi_order_form
        order_button_text = pages.taxi_order.get_order_button_text()

        assert TestData.FORM_ORDER_BUTTON_TEXT in order_button_text
