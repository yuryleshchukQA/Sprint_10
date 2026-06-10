import allure

from data import TestData
from locators.locators import TaxiOrderPageLocators
from pages.base_page import BasePage


class TaxiOrderPage(BasePage):
    @allure.step("Дождаться формы заказа такси")
    def wait_order_form_visible(self) -> None:
        self.wait_visible(TaxiOrderPageLocators.TARIFF_PICKER)

    @allure.step("Получить количество тарифов")
    def get_tariffs_count(self) -> int:
        return self.count_elements(TaxiOrderPageLocators.TARIFF_CARD)

    @allure.step("Активный тариф отображается")
    def is_active_tariff_displayed(self) -> bool:
        return self.is_displayed(TaxiOrderPageLocators.ACTIVE_TARIFF_CARD)

    @allure.step("Выбрать тариф «{tariff_name}»")
    def select_tariff(self, tariff_name: str) -> None:
        self.click(TaxiOrderPageLocators.tariff_card_by_name(tariff_name))
        self.wait_visible(TaxiOrderPageLocators.ACTIVE_TARIFF_CARD)

    @allure.step("Получить стоимость тарифа «{tariff_name}»")
    def get_tariff_price(self, tariff_name: str) -> str:
        card = self.find_visible(TaxiOrderPageLocators.tariff_card_by_name(tariff_name))
        return self.get_child_text(card, TaxiOrderPageLocators.TARIFF_PRICE)

    @allure.step("Прокрутить карусель тарифов к тарифу «{tariff_name}»")
    def scroll_to_tariff(self, tariff_name: str) -> None:
        locator = TaxiOrderPageLocators.tariff_card_by_name(tariff_name)
        for _ in range(len(TestData.TAXI_TARIFF_NAMES)):
            cards = self.find_elements(locator)
            if cards and self.is_element_displayed(cards[0]):
                return
            arrow_buttons = self.find_elements(TaxiOrderPageLocators.TARIFFS_ARROW)
            if arrow_buttons:
                self.click_js(arrow_buttons[0])

    @allure.step("Кликнуть иконку тарифа «{tariff_name}»")
    def click_tariff_icon(self, tariff_name: str) -> None:
        card = self.find_visible(TaxiOrderPageLocators.tariff_card_by_name(tariff_name))
        self.scroll_into_view(card)
        tariff_icon = self.find_child_element(card, TaxiOrderPageLocators.TARIFF_ICON)
        self.hover_and_click_element(tariff_icon)
        self.wait_visible(TaxiOrderPageLocators.ACTIVE_TARIFF_CARD)

    @allure.step("Убрать курсор с иконки информации тарифа")
    def move_cursor_away_from_info(self) -> None:
        neutral_element = self.find_visible(TaxiOrderPageLocators.TARIFF_PICKER)
        self.hover_element(neutral_element)

    @allure.step("Навести курсор на иконку информации тарифа «{tariff_name}»")
    def hover_tariff_info(self, tariff_name: str) -> str:
        self.scroll_to_tariff(tariff_name)
        self.click_tariff_icon(tariff_name)
        card = self.find_visible(TaxiOrderPageLocators.tariff_card_by_name(tariff_name))
        info_button = self.find_child_element(card, TaxiOrderPageLocators.TARIFF_INFO_BUTTON)
        self.hover_element(info_button)
        self.wait_until(lambda _: self.get_visible_tooltip_text() != "")
        tooltip_text = self.get_visible_tooltip_text()
        self.move_cursor_away_from_info()
        return tooltip_text

    @allure.step("Получить текст всплывающего описания тарифа")
    def get_visible_tooltip_text(self) -> str:
        for tooltip in self.find_elements(TaxiOrderPageLocators.TARIFF_TOOLTIP):
            css_class = self.get_element_attribute(tooltip, "class")
            if self.is_element_displayed(tooltip) and "show" in css_class and tooltip.text.strip():
                return tooltip.text
        return ""

    @allure.step("Включить требование «{requirement_label}»")
    def enable_requirement(self, requirement_label: str) -> None:
        switch = self.find_element(
            TaxiOrderPageLocators.requirement_switch(requirement_label),
        )
        self.click_js(switch)

    @allure.step("Нажать кнопку «Ввести номер и заказать»")
    def submit_order(self) -> None:
        self.click(TaxiOrderPageLocators.ORDER_BUTTON)

    @allure.step("Поле «Телефон» отображается")
    def is_phone_field_displayed(self) -> bool:
        return self.is_displayed(TaxiOrderPageLocators.PHONE_FIELD)

    @allure.step("Поле «Способ оплаты» отображается")
    def is_payment_field_displayed(self) -> bool:
        return self.is_displayed(TaxiOrderPageLocators.PAYMENT_FIELD)

    @allure.step("Поле «Комментарий водителю» отображается")
    def is_comment_field_displayed(self) -> bool:
        return self.is_displayed(TaxiOrderPageLocators.COMMENT_INPUT)

    @allure.step("Блок «Требования к заказу» отображается")
    def is_requirements_block_displayed(self) -> bool:
        return TestData.FORM_REQUIREMENTS_LABEL in self.get_order_form_text()

    @allure.step("Текст кнопки заказа такси")
    def get_order_button_text(self) -> str:
        return self.text(TaxiOrderPageLocators.ORDER_BUTTON)

    @allure.step("Получить текст формы заказа такси")
    def get_order_form_text(self) -> str:
        return self.text(TaxiOrderPageLocators.TARIFF_PICKER)

    @allure.step("Получить названия всех тарифов")
    def get_tariff_names(self) -> list[str]:
        cards = self.find_elements(TaxiOrderPageLocators.TARIFF_CARD)
        return [
            self.get_child_text(card, TaxiOrderPageLocators.TARIFF_TITLE)
            for card in cards
        ]

    @allure.step("Проверить описания всех тарифов через hover")
    def collect_tariff_tooltip_texts(self) -> dict[str, str]:
        tooltip_texts = {}
        for tariff_name in TestData.TAXI_TARIFF_NAMES:
            tooltip_texts[tariff_name] = self.hover_tariff_info(tariff_name)
        return tooltip_texts
