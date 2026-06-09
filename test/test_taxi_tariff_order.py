import allure
import pytest

from data import TestData


@allure.suite("Заказ тарифа Такси")
class TestTaxiTariffOrder:
    @allure.title("Форма заказа содержит 6 тарифов, один из них активный")
    def test_taxi_order_form_shows_six_tariffs_with_one_active(
        self,
        taxi_order_form,
    ):
        pages = taxi_order_form
        assert pages.taxi_order.get_tariffs_count() == 6
        assert pages.taxi_order.is_active_tariff_displayed()
        assert pages.taxi_order.get_tariff_names() == list(TestData.TAXI_TARIFF_NAMES)

    @allure.title("При наведении на иконку i отображается описание тарифа по ТЗ")
    @pytest.mark.xfail(
        reason="Баг: у тарифов «Сонный» и «Разговорчивый» перепутаны описания",
        strict=True,
    )
    def test_tariff_tooltips_match_specification(self, taxi_order_form):
        pages = taxi_order_form
        tooltip_texts = pages.taxi_order.collect_tariff_tooltip_texts()

        assert TestData.TAXI_TARIFF_DESCRIPTIONS["Рабочий"] in tooltip_texts["Рабочий"]
        assert TestData.TAXI_TARIFF_DESCRIPTIONS["Сонный"] in tooltip_texts["Сонный"]
        assert TestData.TAXI_TARIFF_DESCRIPTIONS["Отпускной"] in tooltip_texts["Отпускной"]
        assert TestData.TAXI_TARIFF_DESCRIPTIONS["Разговорчивый"] in tooltip_texts["Разговорчивый"]
        assert TestData.TAXI_TARIFF_DESCRIPTIONS["Утешительный"] in tooltip_texts["Утешительный"]
        assert TestData.TAXI_TARIFF_DESCRIPTIONS["Глянцевый"] in tooltip_texts["Глянцевый"]

    @allure.title("Под тарифами отображаются поля формы заказа такси")
    def test_taxi_order_form_fields_are_displayed(self, taxi_order_form):
        pages = taxi_order_form
        form_text = pages.taxi_order.get_order_form_text()

        assert TestData.FORM_PHONE_LABEL in form_text
        assert TestData.FORM_PAYMENT_LABEL in form_text
        assert TestData.FORM_COMMENT_LABEL in form_text
        assert TestData.FORM_REQUIREMENTS_LABEL in form_text
        assert pages.taxi_order.is_phone_field_displayed()
        assert pages.taxi_order.is_payment_field_displayed()
        assert pages.taxi_order.is_comment_field_displayed()
        assert pages.taxi_order.is_requirements_block_displayed()
