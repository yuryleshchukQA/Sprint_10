from selenium.webdriver.common.by import By


class MainPageLocators:
    INPUT_FROM = (By.ID, "from")
    INPUT_TO = (By.ID, "to")
    LABEL_FROM = (By.CSS_SELECTOR, "label[for='from']")
    LABEL_TO = (By.CSS_SELECTOR, "label[for='to']")
    ADDRESS_PICKER = (By.CSS_SELECTOR, ".pp-selector")
    ADDRESS_PICKER_BUTTON = (By.CSS_SELECTOR, ".pp-button.filled")
    MAP = (By.CSS_SELECTOR, ".map")
    MAP_ROUTE_POINT = (By.CSS_SELECTOR, "[class*='route-pin ']:not([class*='route-pin__'])")
    MAP_MARKER = (By.CSS_SELECTOR, ".dst-picker-marker")


class RoutePageLocators:
    MODES_CONTAINER = (By.CSS_SELECTOR, ".modes-container")
    RESULTS_CONTAINER = (By.CSS_SELECTOR, ".results-container")
    TRANSPORT_PICKER = (By.CSS_SELECTOR, ".type-picker.shown")
    TRANSPORT_TYPE = (By.CSS_SELECTOR, ".type-picker.shown .type")
    CALL_TAXI_BUTTON = (By.XPATH, "//button[normalize-space()='Вызвать такси']")
    BOOK_DRIVE_BUTTON = (By.XPATH, "//button[normalize-space()='Забронировать']")

    @staticmethod
    def route_mode(name: str) -> tuple[str, str]:
        return (
            By.XPATH,
            f"//div[contains(@class,'mode') and normalize-space()='{name}']",
        )

    @staticmethod
    def active_route_mode(name: str) -> tuple[str, str]:
        return (
            By.XPATH,
            f"//div[contains(@class,'mode') and contains(@class,'active') "
            f"and normalize-space()='{name}']",
        )

    @staticmethod
    def transport_type_by_index(index: int) -> tuple[str, str]:
        return (
            By.CSS_SELECTOR,
            f".type-picker.shown .type:nth-child({index + 1})",
        )

    @staticmethod
    def active_transport_type_by_index(index: int) -> tuple[str, str]:
        return (
            By.CSS_SELECTOR,
            f".type-picker.shown .type.active:nth-child({index + 1})",
        )

    @staticmethod
    def transport_type_drive() -> tuple[str, str]:
        return (By.CSS_SELECTOR, ".type-picker.shown .type.drive")

    @staticmethod
    def active_transport_type_drive() -> tuple[str, str]:
        return (By.CSS_SELECTOR, ".type-picker.shown .type.drive.active")


class TaxiOrderPageLocators:
    TARIFF_PICKER = (By.CSS_SELECTOR, ".tariff-picker")
    TARIFF_CARD = (By.CSS_SELECTOR, ".tcard")
    ACTIVE_TARIFF_CARD = (By.CSS_SELECTOR, ".tcard.active")
    TARIFF_TITLE = (By.CSS_SELECTOR, ".tcard-title")
    TARIFF_PRICE = (By.CSS_SELECTOR, ".tcard-price")
    TARIFF_ICON = (By.CSS_SELECTOR, ".tcard-icon")
    TARIFF_INFO_BUTTON = (By.CSS_SELECTOR, ".tcard-i")
    TARIFF_TOOLTIP = (By.CSS_SELECTOR, "[class*='tooltip']")
    TARIFF_TOOLTIP_VISIBLE = (By.CSS_SELECTOR, "[class*='tooltip'][class*='show']")
    TARIFFS_ARROW = (By.CSS_SELECTOR, ".tariffs-arrow-button")
    PHONE_FIELD = (By.CSS_SELECTOR, ".np-text")
    PAYMENT_FIELD = (By.CSS_SELECTOR, ".pp-text")
    COMMENT_INPUT = (By.ID, "comment")
    REQUIREMENTS_BLOCK = (By.CSS_SELECTOR, ".reqs-body")
    ORDER_BUTTON = (By.CSS_SELECTOR, ".smart-button")
    PHONE_INPUT = (By.ID, "phone")
    PHONE_SUBMIT_BUTTON = (By.XPATH, "//button[normalize-space()='Далее']")

    @staticmethod
    def tariff_card_by_name(name: str) -> tuple[str, str]:
        return (
            By.XPATH,
            f"//div[contains(@class,'tcard')]"
            f"[.//div[contains(@class,'tcard-title') and normalize-space()='{name}']]",
        )

    @staticmethod
    def requirement_switch(label: str) -> tuple[str, str]:
        return (
            By.XPATH,
            f"//div[normalize-space()='{label}']"
            f"/ancestor::div[contains(@class,'r-sw-container')]"
            f"//input[contains(@class,'switch-input')]",
        )


class OrderStatusPageLocators:
    ORDER_MODAL = (By.CSS_SELECTOR, ".order.shown")
    ORDER_TITLE = (By.CSS_SELECTOR, ".order-header-title")
    ORDER_TIMER = (By.CSS_SELECTOR, ".order-header-time")
    ORDER_CAR_NUMBER = (By.CSS_SELECTOR, ".order-number .number")
    ORDER_DRIVER_RATING = (By.CSS_SELECTOR, ".order-btn-rating")
    ORDER_DETAILS_PANEL = (By.CSS_SELECTOR, ".order-details")
    ORDER_DETAILS_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'order-btn-group')]"
        "[.//div[normalize-space()='Детали']]//button",
    )
    ORDER_CANCEL_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'order-btn-group')]"
        "[.//div[normalize-space()='Отменить']]//button",
    )
    ORDER_CLOSE_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'order-btn-group')]"
        "[.//div[normalize-space()='Отменить']]//button",
    )
    ORDER_DETAILS_CANCEL_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'order-details')]//button[normalize-space()='Отмена']",
    )
    ORDER_PICKUP_ADDRESS = (
        By.XPATH,
        "//div[contains(@class,'order-details-row')]"
        "[.//div[normalize-space()='Адрес подачи']]//div[contains(@class,'o-d-h')]",
    )
    ORDER_DESTINATION_ADDRESS = (
        By.XPATH,
        "//div[contains(@class,'order-details-row')]"
        "[.//div[normalize-space()='Адрес назначения']]//div[contains(@class,'o-d-h')]",
    )
    ORDER_PAYMENT_VALUE = (
        By.XPATH,
        "//div[contains(@class,'order-details-row')]"
        "[.//div[normalize-space()='Способ оплаты']]//div[contains(@class,'o-d-h')]",
    )
    ORDER_COST_VALUE = (
        By.XPATH,
        "//div[contains(@class,'order-details-row')]"
        "[.//div[normalize-space()='Еще про поездку']]//div[contains(@class,'o-d-sh')]",
    )
