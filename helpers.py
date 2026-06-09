from data import TestData, Urls


class RouteSetup:
    @staticmethod
    def open_main_page(pages):
        pages.main.open_main(Urls.BASE)
        return pages

    @staticmethod
    def prepare_different_addresses(pages):
        pages.main.fill_from_address(TestData.HAMOVNICHESKY)
        pages.main.fill_to_address(TestData.ZUBOVSKY)
        pages.route.wait_route_block_visible()
        return pages

    @staticmethod
    def prepare_same_addresses(pages):
        pages.main.fill_from_address(TestData.HAMOVNICHESKY)
        pages.main.fill_to_address(TestData.HAMOVNICHESKY)
        pages.route.wait_route_block_visible()
        return pages

    @staticmethod
    def prepare_taxi_order_form(pages):
        pages.route.select_route_mode(TestData.ROUTE_MODE_FAST)
        pages.route.click_call_taxi()
        pages.taxi_order.wait_order_form_visible()
        return pages
