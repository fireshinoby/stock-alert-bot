import json
import urllib.parse
import urllib.request

# Имитация выгрузки остатков из 1С / маркетплейса
products = [
    {"sku": "ART-101", "name": "Комплект постельного белья", "stock": 3},
    {"sku": "ART-102", "name": "Подушка анатомическая", "stock": 25},
    {"sku": "ART-103", "name": "Плед микрофибра", "stock": 2},
]

MIN_STOCK = 5
low_stock_items = [p for p in products if p["stock"] < MIN_STOCK]

if low_stock_items:
  lines = ["⚠️ Внимание! Заканчиваются товары на складе:\n"]
  for item in low_stock_items:
    lines.append(f"• {item['name']} ({item['sku']}): осталось {item['stock']} шт.")
  message = "\n".join(lines)
  print(message)
else:
  print("Все остатки в норме.")
