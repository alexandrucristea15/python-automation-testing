import pytest
from pages.products_page import ProductsPage
from pages.login_page import LoginPage


@pytest.fixture(autouse=True)
def before_each(page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("standard_user", "secret_sauce")


def test_sort_products_by_name_asc(page):
    products_page = ProductsPage(page)
    products_page.sort_by('az')
    product_names = products_page.get_all_products_names()
    assert product_names == sorted(product_names)

def test_sort_products_by_name_desc(page):
    products_page = ProductsPage(page)
    products_page.sort_by('za')
    product_names = products_page.get_all_products_names()
    assert product_names == sorted(product_names, reverse=True)

def test_sort_products_by_price_asc(page):
    products_page = ProductsPage(page)
    products_page.sort_by('lohi')
    product_prices = products_page.get_all_products_prices()
    assert product_prices == sorted(product_prices)

def test_sort_products_by_price_desc(page):
    products_page = ProductsPage(page)
    products_page.sort_by('hilo')
    product_prices = products_page.get_all_products_prices()
    assert product_prices == sorted(product_prices, reverse=True)

