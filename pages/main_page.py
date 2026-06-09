import allure

from data import TestData
from locators.locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step("Открыть главную страницу")
    def open_main(self, url: str) -> None:
        self.open(url)

    @allure.step("Заполнить поле «Откуда»")
    def fill_from_address(self, address: str) -> None:
        self.click(MainPageLocators.LABEL_FROM)
        self.send_keys(MainPageLocators.INPUT_FROM, address)
        self._confirm_address(MainPageLocators.INPUT_FROM)

    @allure.step("Заполнить поле «Куда»")
    def fill_to_address(self, address: str) -> None:
        self.click(MainPageLocators.LABEL_TO)
        self.send_keys(MainPageLocators.INPUT_TO, address)
        self._confirm_address(MainPageLocators.INPUT_TO)

    @allure.step("Подтвердить выбранный адрес")
    def _confirm_address(self, input_locator) -> None:
        picker_visible = self.try_wait_visible(
            MainPageLocators.ADDRESS_PICKER,
            TestData.ADDRESS_PICKER_TIMEOUT,
        )
        if picker_visible:
            self.click(MainPageLocators.ADDRESS_PICKER_BUTTON)
        else:
            self.trigger_input_events(input_locator)

    @allure.step("Карта отображается")
    def is_map_displayed(self) -> bool:
        return self.is_displayed(MainPageLocators.MAP)

    @allure.step("Получить количество маркеров маршрута на карте")
    def get_route_markers_count(self) -> int:
        route_points = self.count_elements(MainPageLocators.MAP_ROUTE_POINT)
        picker_markers = self.count_elements(MainPageLocators.MAP_MARKER)
        return route_points if route_points == 2 else picker_markers
