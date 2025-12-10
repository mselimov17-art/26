
groupmates = [
    {
        "name": "Александр",
        "surname": "Иванов", 
        "exams": ["Информатика", "ЭЭИС", "Web"],
        "marks": [4, 3, 5]
    },
    {
        "name": "Иван",
        "surname": "Петров",
        "exams": ["История", "АИГ", "КТП"], 
        "marks": [4, 4, 4]
    },
    {
        "name": "Кирилл",
        "surname": "Смирнов",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 5, 5]
    }
]


def print_students(students):
    print("Имя".ljust(15), "Фамилия".ljust(10), "Экзамены".ljust(30), "Оценки".ljust(20))
    for student in students:
        print(student["name"].ljust(15), student["surname"].ljust(10), str(student["exams"]).ljust(30), str(student["marks"]).ljust(20))


def filter_by_average(students, average):
    result = []
    for student in students:
        avg = sum(student["marks"]) / len(student["marks"])
        if avg > average:
            result.append(student)
    return result


print("Список всех студентов:")
print_students(groupmates)

print("\n--- Фильтрация по среднему баллу ---")
avg = float(input("Введите средний балл для фильтрации: "))
filtered = filter_by_average(groupmates, avg)

print(f"\nСтуденты со средним баллом выше {avg}:")
print_students(filtered)