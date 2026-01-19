class ProductsPage:

    def __init__(self, page):
        self.page = page
        self.sort_dropdown = page.locator("[data-test='product-sort-container']")


    def sort_by(self, option: str):
        self.sort_dropdown.select_option(value=option)

    def get_all_products_names(self):
        return self.page.locator("[data-test='inventory-item-name']").all_inner_texts()

    def get_all_products_prices(self) -> list[float]:
        price_texts = self.page.locator("[data-test='inventory-item-price']").all_inner_texts()
        return [float(price.replace("$", "")) for price in price_texts]
