import allure
import pytest

from data import TestData


@allure.suite("Полный сценарий заказа такси")
class TestTaxiOrderFlow:
    @allure.title("После заказа отображается заголовок «Поиск машины»")
    def test_search_window_title_is_poisk_mashiny(self, taxi_search_window):
        pages = taxi_search_window
        assert pages.order_status.get_order_title() == TestData.ORDER_SEARCH_TITLE

    @allure.title("В окне поиска машины отображается таймер")
    def test_search_window_shows_timer(self, taxi_search_window):
        pages = taxi_search_window
        assert pages.order_status.is_search_timer_displayed()

    @allure.title("В окне поиска машины отображается кнопка «Отменить»")
    def test_search_window_shows_cancel_button(self, taxi_search_window):
        pages = taxi_search_window
        assert pages.order_status.is_cancel_button_displayed()

    @allure.title("В окне поиска машины отображается кнопка «Детали»")
    def test_search_window_shows_details_button(self, taxi_search_window):
        pages = taxi_search_window
        assert pages.order_status.is_details_button_displayed()

    @allure.title("После поиска заголовок содержит «приедет»")
    def test_completed_order_title_contains_prieedet(self, taxi_completed_order):
        pages = taxi_completed_order
        assert "приедет" in pages.order_status.get_order_title()

    @allure.title("В окне совершённого заказа отображается номер автомобиля")
    def test_completed_order_shows_car_number(self, taxi_completed_order):
        pages = taxi_completed_order
        assert pages.order_status.is_car_number_displayed()

    @allure.title("В окне совершённого заказа отображается рейтинг водителя")
    def test_completed_order_shows_driver_rating(self, taxi_completed_order):
        pages = taxi_completed_order
        assert pages.order_status.is_driver_rating_displayed()

    @allure.title("В деталях заказа указан адрес подачи")
    def test_details_show_pickup_address(self, taxi_order_details):
        pages = taxi_order_details
        assert TestData.HAMOVNICHESKY.lower() in pages.order_status.get_pickup_address().lower()

    @allure.title("В деталях заказа указан адрес назначения")
    def test_details_show_destination_address(self, taxi_order_details):
        pages = taxi_order_details
        assert TestData.ZUBOVSKY.lower() in pages.order_status.get_destination_address().lower()

    @allure.title("В деталях заказа указан способ оплаты")
    def test_details_show_payment_method(self, taxi_order_details):
        pages = taxi_order_details
        assert pages.order_status.get_payment_method() == TestData.ORDER_PAYMENT_METHOD

    @allure.title("В деталях заказа указана стоимость выбранного тарифа")
    def test_details_show_tariff_price(self, taxi_order_details_with_price):
        pages, selected_price = taxi_order_details_with_price
        trip_cost = pages.order_status.get_trip_cost()
        assert selected_price.replace(" ", "") in trip_cost.replace(" ", "")

    @allure.title("Окно заказа закрывается по кнопке «Отменить»")
    def test_order_window_closes_on_cancel_button(self, taxi_completed_order):
        pages = taxi_completed_order
        pages.order_status.close_order()
        assert not pages.order_status.is_order_modal_displayed()

    @allure.title("В окне деталей есть кнопка «Отмена» по ТЗ")
    @pytest.mark.xfail(reason="В приложении отсутствует кнопка «Отмена», есть только «Отменить»", strict=True)
    def test_details_window_has_cancel_button(self, taxi_order_details):
        pages = taxi_order_details
        assert pages.order_status.is_details_cancel_button_displayed()
