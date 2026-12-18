# 1. Поиск общих элементов двух множеств
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}
common = set_a & set_b
print("Общие элементы:", common)

# 2. Частотный словарь слов
text = "кот пес кот мышь пес кот"
freq = {}
for word in text.split():
    freq[word] = freq.get(word, 0) + 1
print("Частотный словарь:", freq)

# 3. База данных студентов на основе словаря
students = {
    "Айбек": {"age": 19, "gpa": 3.8},
    "Алина": {"age": 20, "gpa": 4.0},
}
students["Тимур"] = {"age": 18, "gpa": 3.5}  # Добавление
for name, info in students.items():
    print(f"Студент: {name}, Возраст: {info['age']}, GPA: {info['gpa']}")
