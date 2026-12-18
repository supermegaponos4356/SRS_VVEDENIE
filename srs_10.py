# 1. Нормализация лишних пробелов
text = "   Привет,    как   дела?   "
clean_text = " ".join(text.split())
print("Без лишних пробелов:", clean_text)

# 2. Подсчёт частоты слова в тексте
sentence = "яблоко груша яблоко банан яблоко".lower()
target = "яблоко"
count = sentence.split().count(target)
print(f"Слово '{target}' встречается {count} раз(а)")

# 3. Форматирование карточки товара через f-строки
product = {"name": "Ноутбук", "price": 55000, "stock": 4}
card = (
    f"--- КАРТОЧКА ТОВАРА ---\n"
    f"Название: {product['name']}\n"
    f"Цена:     {product['price']} сом\n"
    f"В наличии: {product['stock']} шт."
)
print(card)
