import allure

from locators.locators import RoutePageLocators
from pages.base_page import BasePage


class RoutePage(BasePage):
    @allure.step("Дождаться блока выбора маршрута")
    def wait_route_block_visible(self) -> None:
        self.wait_visible(RoutePageLocators.MODES_CONTAINER)

    @allure.step("Выбрать вид маршрута «{mode_name}»")
    def select_route_mode(self, mode_name: str) -> None:
        self.click(RoutePageLocators.route_mode(mode_name))
        self.wait_visible(RoutePageLocators.active_route_mode(mode_name))

    @allure.step("Вид маршрута «{mode_name}» активен")
    def is_route_mode_active(self, mode_name: str) -> bool:
        return self.is_displayed(RoutePageLocators.active_route_mode(mode_name))

    @allure.step("Блок выбора маршрута отображается")
    def is_route_block_displayed(self) -> bool:
        return self.is_displayed(RoutePageLocators.MODES_CONTAINER)

    @allure.step("Получить текст блока информации о маршруте")
    def get_route_info_text(self) -> str:
        return self.text(RoutePageLocators.RESULTS_CONTAINER)

    @allure.step("Выбрать тип передвижения по индексу {index}")
    def select_transport_type_by_index(self, index: int) -> None:
        self.wait_visible(RoutePageLocators.TRANSPORT_PICKER)
        self.click(RoutePageLocators.transport_type_by_index(index))
        self.wait_visible(RoutePageLocators.active_transport_type_by_index(index))

    @allure.step("Тип передвижения по индексу {index} активен")
    def is_transport_type_active_by_index(self, index: int) -> bool:
        return self.is_displayed(RoutePageLocators.active_transport_type_by_index(index))

    @allure.step("Выбрать тип передвижения «Драйв»")
    def select_drive_transport_type(self) -> None:
        self.wait_visible(RoutePageLocators.TRANSPORT_PICKER)
        self.click(RoutePageLocators.transport_type_drive())
        self.wait_visible(RoutePageLocators.active_transport_type_drive())

    @allure.step("Тип передвижения «Драйв» активен")
    def is_drive_transport_type_active(self) -> bool:
        return self.is_displayed(RoutePageLocators.active_transport_type_drive())

    @allure.step("Панель типов передвижения отображается")
    def is_transport_picker_displayed(self) -> bool:
        return self.is_displayed(RoutePageLocators.TRANSPORT_PICKER)

    @allure.step("Получить количество типов передвижения")
    def get_transport_types_count(self) -> int:
        self.wait_visible(RoutePageLocators.TRANSPORT_PICKER)
        return self.count_elements(RoutePageLocators.TRANSPORT_TYPE)

    @allure.step("Кнопка «Вызвать такси» активна")
    def is_call_taxi_button_enabled(self) -> bool:
        return self.is_enabled(RoutePageLocators.CALL_TAXI_BUTTON)

    @allure.step("Кнопка «Забронировать» активна")
    def is_book_drive_button_enabled(self) -> bool:
        return self.is_enabled(RoutePageLocators.BOOK_DRIVE_BUTTON)

    @allure.step("Нажать кнопку «Вызвать такси»")
    def click_call_taxi(self) -> None:
        self.click(RoutePageLocators.CALL_TAXI_BUTTON)
