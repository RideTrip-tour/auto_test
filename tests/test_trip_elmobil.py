import pytest
from playwright.sync_api import Page, expect
from pages.trip_page_selectors import TripPageSelectors
from pages.trip_page_actions import TripPageActions
from config import BASE_URL

def test_block_nas_vybirayut(page: Page):
    page.goto(BASE_URL)
    expect(page.get_by_text("выбирать отдых стало")).to_be_visible()
    advantages = ["Подбор по уровню", "Поездка за 3 шага", "Прозрачные условия", "Реальные отзывы"]
    for advantage in advantages:
        locator = TripPageSelectors.get_advantage(page, advantage)
        expect(locator).to_be_visible()

def test_resort_card_sheregesh(page: Page):
    page.goto(BASE_URL)
    expect(page.get_by_text("выбирать отдых стало")).to_be_visible()
    TripPageActions.check_resort_details(page, "Шерегеш", "12 трасс")
    TripPageActions.check_resort_details(page, "Шерегеш", "Подъемник рядом")

def test_select_sport(page: Page):
    page.goto(BASE_URL)
    expect(page.get_by_text("выбирать отдых стало")).to_be_visible()
    TripPageActions.fill_sport_activity(page, "Сноуборд")
    # Проверяем, что выбранное значение появилось на странице
    expect(page.get_by_text("Сноуборд")).to_be_visible()

def test_select_date(page: Page):
    page.goto(BASE_URL)
    expect(page.get_by_text("выбирать отдых стало")).to_be_visible()
    TripPageActions.select_date(page, "Май 2026")
    expect(page.get_by_text("Май 2026")).to_be_visible()

def test_select_location(page: Page):
    page.goto(BASE_URL)
    expect(page.get_by_text("выбирать отдых стало")).to_be_visible()
    TripPageActions.select_location(page, "Турция")
    expect(page.get_by_text("Турция")).to_be_visible()