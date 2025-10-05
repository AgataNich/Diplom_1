# Данные для TestBurger

bun_data = {
    "name": "White Bun",
    "price": 100.0,
}

ingredient_sauce_data = {
    "type": "SAUCE",
    "name": "Ketchup",
    "price": 20.0,
}

ingredient_filling_data = {
    "type": "FILLING",
    "name": "Beef",
    "price": 200.0,
}

# Наборы данных для параметризации теста get_price
price_test_cases = [
    ([], 200.0),  # только булка
    ([("SAUCE", "Ketchup", 20.0)], 220.0),  # булка + соус
    ([("FILLING", "Beef", 200.0)], 400.0),  # булка + начинка
    ([("SAUCE", "Mayo", 10.0), ("FILLING", "Chicken", 150.0)], 360.0),  # булка + соус + начинка
]
