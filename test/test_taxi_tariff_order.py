import allure
import pytest

from data import TestData


@allure.suite("Заказ тарифа Такси")
class TestTaxiTariffOrder:
    @allure.title("Форма заказа содержит 6 тарифов")
    def test_taxi_order_form_shows_six_tariffs(self, taxi_order_form):
        pages = taxi_order_form
        assert pages.taxi_order.get_tariffs_count() == 6

    @allure.title("На форме заказа один тариф активный")
    def test_taxi_order_form_has_active_tariff(self, taxi_order_form):
        pages = taxi_order_form
        assert pages.taxi_order.is_active_tariff_displayed()

    @allure.title("Названия тарифов соответствуют ТЗ")
    def test_taxi_order_form_tariff_names_match_specification(self, taxi_order_form):
        pages = taxi_order_form
        assert pages.taxi_order.get_tariff_names() == list(TestData.TAXI_TARIFF_NAMES)

    @allure.title("Тултип тарифа «{tariff_name}» соответствует описанию по ТЗ")
    @pytest.mark.parametrize(
        ("tariff_name", "expected_description"),
        [
            ("Рабочий", TestData.TAXI_TARIFF_DESCRIPTIONS["Рабочий"]),
            pytest.param(
                "Сонный",
                TestData.TAXI_TARIFF_DESCRIPTIONS["Сонный"],
                marks=pytest.mark.xfail(
                    reason="Баг: описание тарифа «Сонный» не соответствует ТЗ",
                    strict=True,
                ),
            ),
            ("Отпускной", TestData.TAXI_TARIFF_DESCRIPTIONS["Отпускной"]),
            pytest.param(
                "Разговорчивый",
                TestData.TAXI_TARIFF_DESCRIPTIONS["Разговорчивый"],
                marks=pytest.mark.xfail(
                    reason="Баг: описание тарифа «Разговорчивый» не соответствует ТЗ",
                    strict=True,
                ),
            ),
            ("Утешительный", TestData.TAXI_TARIFF_DESCRIPTIONS["Утешительный"]),
            ("Глянцевый", TestData.TAXI_TARIFF_DESCRIPTIONS["Глянцевый"]),
        ],
    )
    def test_tariff_tooltip_matches_specification(
        self,
        taxi_order_form,
        tariff_name,
        expected_description,
    ):
        pages = taxi_order_form
        tooltip_text = pages.taxi_order.hover_tariff_info(tariff_name)

        assert expected_description in tooltip_text

    @allure.title("На форме заказа отображается поле «Телефон»")
    def test_phone_field_is_displayed(self, taxi_order_form):
        pages = taxi_order_form
        assert pages.taxi_order.is_phone_field_displayed()

    @allure.title("На форме заказа отображается поле «Способ оплаты»")
    def test_payment_field_is_displayed(self, taxi_order_form):
        pages = taxi_order_form
        assert pages.taxi_order.is_payment_field_displayed()

    @allure.title("На форме заказа отображается поле «Комментарий водителю»")
    def test_comment_field_is_displayed(self, taxi_order_form):
        pages = taxi_order_form
        assert pages.taxi_order.is_comment_field_displayed()

    @allure.title("На форме заказа отображается блок «Требования к заказу»")
    def test_requirements_block_is_displayed(self, taxi_order_form):
        pages = taxi_order_form
        assert pages.taxi_order.is_requirements_block_displayed()

    @allure.title("Кнопка заказа содержит текст «Ввести номер и заказать»")
    def test_order_button_has_expected_text(self, taxi_order_form):
        pages = taxi_order_form
        order_button_text = pages.taxi_order.get_order_button_text()

        assert TestData.FORM_ORDER_BUTTON_TEXT in order_button_text
