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

    @staticmethod
    def prepare_fast_route_mode(pages):
        pages.route.select_route_mode(TestData.ROUTE_MODE_OPTIMAL)
        pages.route.select_route_mode(TestData.ROUTE_MODE_FAST)
        return pages

    @staticmethod
    def prepare_optimal_route_mode(pages):
        pages.route.select_route_mode(TestData.ROUTE_MODE_OPTIMAL)
        return pages

    @staticmethod
    def prepare_compared_route_modes(pages):
        pages.route.select_route_mode(TestData.ROUTE_MODE_OPTIMAL)
        optimal_info = pages.route.get_route_info_text()
        pages.route.select_route_mode(TestData.ROUTE_MODE_FAST)
        fast_info = pages.route.get_route_info_text()
        return pages, optimal_info, fast_info

    @staticmethod
    def prepare_custom_route_mode(pages):
        pages.route.select_route_mode(TestData.ROUTE_MODE_CUSTOM)
        return pages

    @staticmethod
    def prepare_custom_route_with_car(pages):
        pages.route.select_route_mode(TestData.ROUTE_MODE_CUSTOM)
        pages.route.select_transport_type_by_index(0)
        return pages

    @staticmethod
    def prepare_custom_route_with_drive(pages):
        pages.route.select_route_mode(TestData.ROUTE_MODE_CUSTOM)
        pages.route.select_drive_transport_type()
        return pages

    @staticmethod
    def prepare_submitted_taxi_order(pages):
        pages.route.select_route_mode(TestData.ROUTE_MODE_FAST)
        pages.route.click_call_taxi()
        pages.taxi_order.wait_order_form_visible()
        selected_price = pages.taxi_order.get_tariff_price(TestData.TAXI_TARIFF_NAMES[0])
        pages.taxi_order.select_tariff(TestData.TAXI_TARIFF_NAMES[0])
        pages.taxi_order.enable_requirement(TestData.REQUIREMENT_LAPTOP_TABLE)
        pages.taxi_order.submit_order()
        return pages, selected_price
