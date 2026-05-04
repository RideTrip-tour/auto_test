from playwright.sync_api import Page

class TripPageSelectors:
    # Общие
    @staticmethod
    def get_location_input(page: Page):
        return page.get_by_text("Местоположение")

    @staticmethod
    def get_resort_card(page: Page, resort_name: str):
        return page.locator(f'div:has-text("{resort_name}")').first

    @staticmethod
    def get_advantage(page: Page, advantage_text: str):
        return page.get_by_text(advantage_text)

    # Спорт и отдых
    @staticmethod
    def get_sport_trigger(page: Page):
        # Ищем триггер по тексту "Например, "Сноуборд""
        return page.get_by_text('Например, "Сноуборд"').first

    @staticmethod
    def get_sport_option(page: Page, activity: str):
        # Опция в выпадающем списке
        return page.locator(f'div[class*="_iconselect__optionText"]:has-text("{activity}")').first

    # Даты
    @staticmethod
    def get_date_trigger(page: Page):
        # Метка "Даты" (не меняется)
        return page.locator('span[class*="_iconselect__labelText"]:has-text("Даты")').first

    @staticmethod
    def get_date_option(page: Page, month_year: str):
        return page.locator(f'div[class*="_iconselect__optionText"]:has-text("{month_year}")').first

    # Местоположение
    @staticmethod
    def get_location_trigger(page: Page):
        return page.locator('span[class*="_iconselect__labelText"]:has-text("Местоположение")').first

    @staticmethod
    def get_location_option(page: Page, location: str):
        return page.locator(f'div[class*="_iconselect__optionText"]:has-text("{location}")').first