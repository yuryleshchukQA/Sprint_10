class Urls:
    BASE = "https://qa-routes.education-services.ru/"


class TestData:
    HAMOVNICHESKY = "Хамовнический вал, 34"
    ZUBOVSKY = "Зубовский бульвар, 37"

    ROUTE_MODE_OPTIMAL = "Оптимальный"
    ROUTE_MODE_FAST = "Быстрый"
    ROUTE_MODE_CUSTOM = "Свой"

    TRANSPORT_CAR = "car"
    TRANSPORT_WALK = "walk"
    TRANSPORT_TAXI = "taxi"
    TRANSPORT_BIKE = "bike"
    TRANSPORT_SCOOTER = "scooter"
    TRANSPORT_DRIVE = "drive"

    TAXI_TARIFF_NAMES = (
        "Рабочий",
        "Сонный",
        "Отпускной",
        "Разговорчивый",
        "Утешительный",
        "Глянцевый",
    )
    TAXI_TARIFF_DESCRIPTIONS = {
        "Рабочий": "Для деловых особ, которых отвлекают",
        "Сонный": "Для тех, кто не выспался",
        "Отпускной": "Если пришла пора отдохнуть",
        "Разговорчивый": "Если мысли не выходят из головы",
        "Утешительный": "Если хочется свернуться калачиком",
        "Глянцевый": "Если нужно блистать",
    }

    REQUIREMENT_LAPTOP_TABLE = "Столик для ноутбука"

    ORDER_SEARCH_TITLE = "Поиск машины"
    ORDER_PAYMENT_METHOD = "Наличные"
    ORDER_PICKUP_LABEL = "Адрес подачи"
    ORDER_DESTINATION_LABEL = "Адрес назначения"
    ORDER_PAYMENT_LABEL = "Способ оплаты"
    ORDER_TRIP_INFO_TITLE = "Еще про поездку"
    ORDER_COST_LABEL = "Стоимость"

    FORM_PHONE_LABEL = "Телефон"
    FORM_PAYMENT_LABEL = "Способ оплаты"
    FORM_COMMENT_LABEL = "Комментарий водителю"
    FORM_REQUIREMENTS_LABEL = "Требования к заказу"
    FORM_ORDER_BUTTON_TEXT = "Ввести номер и заказать"

    SAME_ADDRESS_PRICE = "Авто Бесплатно"
    SAME_ADDRESS_TIME = "В пути 0 мин."

    ADDRESS_PICKER_TIMEOUT = 2
