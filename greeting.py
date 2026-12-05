def greet(name):
    if not name.strip():
        return "Ошибка: имя не может быть пустым"
    return f"Привет, {name}!"

print(greet("Мир"))
print(greet(""))