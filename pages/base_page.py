from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators.locators import OrderStatusPageLocators


class BasePage:
    def __init__(self, driver: WebDriver, timeout: int = 15):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str) -> None:
        self.driver.get(url)

    def wait_presence(self, locator) -> None:
        self.wait.until(EC.presence_of_element_located(locator))

    def wait_visible(self, locator) -> None:
        self.wait.until(EC.visibility_of_element_located(locator))

    def wait_visible_with_timeout(self, locator, timeout: int) -> None:
        WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator),
        )

    def wait_clickable(self, locator) -> None:
        self.wait.until(EC.element_to_be_clickable(locator))

    def wait_invisible(self, locator) -> None:
        self.wait.until(EC.invisibility_of_element_located(locator))

    def wait_until(self, condition, timeout: int | None = None) -> None:
        waiter = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        waiter.until(condition)

    def find_element(self, locator) -> WebElement:
        return self.driver.find_element(*locator)

    def find_visible(self, locator) -> WebElement:
        self.wait_visible(locator)
        return self.find_element(locator)

    def find_clickable(self, locator) -> WebElement:
        self.wait_clickable(locator)
        return self.find_element(locator)

    def find_elements(self, locator) -> list[WebElement]:
        return self.driver.find_elements(*locator)

    def find_child_element(self, parent: WebElement, child_locator) -> WebElement:
        return parent.find_element(*child_locator)

    def get_child_text(self, parent: WebElement, child_locator) -> str:
        return self.find_child_element(parent, child_locator).text

    def scroll_into_view(self, element: WebElement) -> None:
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            element,
        )

    def click_js(self, element: WebElement) -> None:
        self.driver.execute_script("arguments[0].click();", element)

    def click(self, locator) -> None:
        element = self.find_clickable(locator)
        self.scroll_into_view(element)
        try:
            element.click()
        except ElementClickInterceptedException:
            self.click_js(element)

    def send_keys(self, locator, text: str) -> None:
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(text)

    def trigger_input_events(self, locator) -> None:
        element = self.find_element(locator)
        self.driver.execute_script(
            """
            const el = arguments[0];
            const nativeInputValueSetter = Object.getOwnPropertyDescriptor(
                window.HTMLInputElement.prototype,
                'value',
            ).set;
            nativeInputValueSetter.call(el, el.value);
            el.dispatchEvent(new Event('input', { bubbles: true }));
            el.dispatchEvent(new Event('change', { bubbles: true }));
            """,
            element,
        )

    def hover_element(self, element: WebElement) -> None:
        ActionChains(self.driver).move_to_element(element).perform()

    def hover_and_click_element(self, element: WebElement) -> None:
        ActionChains(self.driver).move_to_element(element).click(element).perform()

    def text(self, locator) -> str:
        return self.find_visible(locator).text

    def is_displayed(self, locator) -> bool:
        self.wait_visible(locator)
        return self.find_element(locator).is_displayed()

    def is_element_displayed(self, element: WebElement) -> bool:
        return element.is_displayed()

    def is_enabled(self, locator) -> bool:
        return self.find_visible(locator).is_enabled()

    def count_elements(self, locator) -> int:
        return len(self.find_elements(locator))

    def hover(self, locator) -> None:
        element = self.find_visible(locator)
        self.scroll_into_view(element)
        self.hover_element(element)

    def get_attribute(self, locator, attribute: str) -> str:
        return self.find_visible(locator).get_attribute(attribute) or ""

    def get_element_attribute(self, element: WebElement, attribute: str) -> str:
        return element.get_attribute(attribute) or ""

    def is_css_displayed(self, locator) -> bool:
        element = self.find_visible(locator)
        return self.driver.execute_script(
            "return window.getComputedStyle(arguments[0]).display !== 'none';",
            element,
        )

    def wait_for_order_car_number(self, timeout: int = 45) -> None:
        WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(
                OrderStatusPageLocators.ORDER_CAR_NUMBER,
            ),
        )

    def wait_for_search_timer_completion(self, timeout_ms: int = 45000) -> None:
        self.driver.set_script_timeout(timeout_ms / 1000 + 5)
        self.driver.execute_async_script(
            """
            const callback = arguments[arguments.length - 1];
            const deadline = Date.now() + arguments[0];
            const checkCompletion = () => {
                const carNumber = document.querySelector('.order-number .number');
                if (carNumber && carNumber.offsetParent !== null) {
                    callback(true);
                    return;
                }
                if (Date.now() >= deadline) {
                    callback(false);
                    return;
                }
                setTimeout(checkCompletion, 500);
            };
            checkCompletion();
            """,
            timeout_ms,
        )

    def try_wait_visible(self, locator, timeout: int) -> bool:
        try:
            self.wait_visible_with_timeout(locator, timeout)
            return True
        except TimeoutException:
            return False
