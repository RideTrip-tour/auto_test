from playwright.sync_api import Page, expect
from pages.trip_page_selectors import TripPageSelectors

class TripPageActions:
    @staticmethod
    def check_resort_details(page: Page, resort_name: str, expected_text: str):
        card = TripPageSelectors.get_resort_card(page, resort_name)
        card.scroll_into_view_if_needed()
        expect(card).to_contain_text(expected_text)

    @staticmethod
    def fill_sport_activity(page: Page, activity: str):
        trigger = TripPageSelectors.get_sport_trigger(page)
        trigger.scroll_into_view_if_needed()
        trigger.click()
        option = TripPageSelectors.get_sport_option(page, activity)
        expect(option).to_be_visible()
        option.click()

    @staticmethod
    def select_date(page: Page, month_year: str):
        trigger = TripPageSelectors.get_date_trigger(page)
        trigger.click()
        option = TripPageSelectors.get_date_option(page, month_year)
        expect(option).to_be_visible()
        option.click()

    @staticmethod
    def select_location(page: Page, location: str):
        trigger = TripPageSelectors.get_location_trigger(page)
        trigger.click()
        option = TripPageSelectors.get_location_option(page, location)
        expect(option).to_be_visible()
        option.click()