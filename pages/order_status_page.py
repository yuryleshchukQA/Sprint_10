import allure

from locators.locators import OrderStatusPageLocators
from pages.base_page import BasePage


class OrderStatusPage(BasePage):
    @allure.step("Дождаться окна поиска машины")
    def wait_search_window_visible(self) -> None:
        self.wait_visible(OrderStatusPageLocators.ORDER_MODAL)
        self.wait_visible(OrderStatusPageLocators.ORDER_TITLE)

    @allure.step("Дождаться окна совершенного заказа")
    def wait_completed_order_visible(self) -> None:
        self.wait_for_search_timer_completion()
        self.wait_visible(OrderStatusPageLocators.ORDER_CAR_NUMBER)

    @allure.step("Заголовок окна заказа")
    def get_order_title(self) -> str:
        return self.text(OrderStatusPageLocators.ORDER_TITLE)

    @allure.step("Таймер поиска машины отображается")
    def is_search_timer_displayed(self) -> bool:
        return self.is_displayed(OrderStatusPageLocators.ORDER_TIMER)

    @allure.step("Номер автомобиля отображается")
    def is_car_number_displayed(self) -> bool:
        return self.is_displayed(OrderStatusPageLocators.ORDER_CAR_NUMBER)

    @allure.step("Рейтинг водителя отображается")
    def is_driver_rating_displayed(self) -> bool:
        return self.is_displayed(OrderStatusPageLocators.ORDER_DRIVER_RATING)

    @allure.step("Кнопка «Отменить» отображается")
    def is_cancel_button_displayed(self) -> bool:
        return self.is_displayed(OrderStatusPageLocators.ORDER_CANCEL_BUTTON)

    @allure.step("Кнопка «Детали» отображается")
    def is_details_button_displayed(self) -> bool:
        return self.is_displayed(OrderStatusPageLocators.ORDER_DETAILS_BUTTON)

    @allure.step("Открыть окно «Детали»")
    def open_details(self) -> None:
        self.click(OrderStatusPageLocators.ORDER_DETAILS_BUTTON)
        self.wait_visible(OrderStatusPageLocators.ORDER_DETAILS_PANEL)
        self.wait_until_details_visible()

    @allure.step("Окно «Детали» отображается")
    def wait_until_details_visible(self) -> None:
        self.wait_until(
            lambda _: self.is_css_displayed(OrderStatusPageLocators.ORDER_DETAILS_PANEL),
        )

    @allure.step("Адрес подачи в деталях заказа")
    def get_pickup_address(self) -> str:
        return self.text(OrderStatusPageLocators.ORDER_PICKUP_ADDRESS)

    @allure.step("Адрес назначения в деталях заказа")
    def get_destination_address(self) -> str:
        return self.text(OrderStatusPageLocators.ORDER_DESTINATION_ADDRESS)

    @allure.step("Способ оплаты в деталях заказа")
    def get_payment_method(self) -> str:
        return self.text(OrderStatusPageLocators.ORDER_PAYMENT_VALUE)

    @allure.step("Стоимость в деталях заказа")
    def get_trip_cost(self) -> str:
        return self.text(OrderStatusPageLocators.ORDER_COST_VALUE)

    @allure.step("Кнопка «Отмена» в деталях отображается")
    def is_details_cancel_button_displayed(self) -> bool:
        elements = self.find_elements(OrderStatusPageLocators.ORDER_DETAILS_CANCEL_BUTTON)
        return bool(elements) and self.is_element_displayed(elements[0])

    @allure.step("Окно заказа отображается")
    def is_order_modal_displayed(self) -> bool:
        elements = self.find_elements(OrderStatusPageLocators.ORDER_MODAL)
        return bool(elements) and self.is_element_displayed(elements[0])

    @allure.step("Закрыть окно заказа кнопкой «Отменить»")
    def close_order(self) -> None:
        self.click(OrderStatusPageLocators.ORDER_CLOSE_BUTTON)
        self.wait_invisible(OrderStatusPageLocators.ORDER_MODAL)
