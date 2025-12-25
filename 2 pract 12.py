prices = [1500,500,2000,3500,1000,4500]

print(f"Список цен товаров: {prices}")

max_price = max(prices)
print(f"Самый дорогой товар: {max_price}")

min_price = min(prices)
print(f"Самый дешевый товар: {min_price}")

sum_prices = sum(prices)
print(f"Общая стоимость всех товаров: {sum_prices}")

average_sum_prices = sum(prices)/len(prices)
print(f"Средняя цена товара: {average_sum_prices}")