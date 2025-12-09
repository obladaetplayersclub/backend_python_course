class Product:
    def __init__(self, name: str, category: str, price: int) -> None:
        self.name = name
        self.category = category
        self.price = price
        self.sale = 0

    def edit_category(self, new_category: str) -> None:
        if not isinstance(new_category, str) or not new_category.strip(): raise TypeError("Новая категория должна быть НЕ пустой строкой")
        self.category = new_category

    def edit_price(self, new_price: int) -> None:
        if (new_price < 0): raise ValueError("Цена не должна быть меньше нуля")
        self.price = new_price

    def set_sale(self, sale: int) -> None:
        if (sale < 0 or sale > 100): raise ValueError("Скидка не должна быть меньше нуля")
        self.sale = sale

    def cancel_sale(self) -> None:
        self.sale = 0

    def get_price(self) -> float:
        return self.price - self.price * (self.sale / 100)
    
    def __repr__(self) -> str:
        sale_info = f"{self.sale}%" if self.sale > 0 else "нет"
        return f"Информация о продукте: Название = {self.name}, Категория = {self.category}, Цена = {self.price}, Скидка = {sale_info}"
