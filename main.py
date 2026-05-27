class Shoe:

    def __init__(self, gender_type, shoe_kind, color, price, manufacturer, size):
        self.gender_type = gender_type
        self.shoe_kind = shoe_kind
        self.color = color
        self.price = price
        self.manufacturer = manufacturer
        self.size = size

    def update_price(self, new_price):
        if new_price > 0:
            self.price = new_price
            print(f"Ціну на {self.manufacturer} {self.shoe_kind} оновлено до {self.price} грн.")
        else:
            print("Помилка: ціна повинна бути більшою за 0.")

    def change_color(self, new_color):
        self.color = new_color

    def display_info(self):
        print(f"Картка товару: {self.manufacturer} {self.shoe_kind}")
        print(f"Категорія: {self.gender_type} взуття")
        print(f"Колір: {self.color} | Розмір: {self.size}")
        print(f"Ціна: {self.price} грн.\n")


class Recipe:

    def __init__(self, name, author, dish_type, description, video_link, ingredients, cuisine):
        self.name = name
        self.author = author
        self.dish_type = dish_type
        self.description = description
        self.video_link = video_link
        self.ingredients = ingredients
        self.cuisine = cuisine
    def add_ingredient(self, item):
        if item not in self.ingredients:
            self.ingredients.append(item)
            print(f"Інгредієнт '{item}' додано до рецепту '{self.name}'.")

    def remove_ingredient(self, item):
        if item in self.ingredients:
            self.ingredients.remove(item)
        else:
            print(f"Інгредієнт '{item}' не знайдено у рецепті.")

    def show_recipe(self):
        print(f"Рецепт: {self.name}")
        print(f"Кухня: {self.cuisine} | Тип: {self.dish_type} | Автор: {self.author}")
        print(f"Опис: {self.description}")
        print(f"Інгредієнти: {', '.join(self.ingredients)}")
        print(f"Відео-інструкція: {self.video_link}\n")


if __name__ == "__main__":
    print("ТЕСТУВАННЯ КЛАСУ ВЗУТТЯ")
    boot = Shoe("Жіноче", "Чоботи", "Бордовий", 4500, "Ecco", 38)
    boot.display_info()

    boot.update_price(4100)
    boot.display_info()

    print("=" * 40)
    print("ТЕСТУВАННЯ КЛАСУ РЕЦЕПТ")

    my_ingredients = ["Картопля", "Буряк", "Капуста", "М'ясо", "Цибуля"]
    borscht = Recipe(
        name="Український Борщ",
        author="Бабуся",
        dish_type="Перші страви",
        description="Традиційний густий борщ на свинних реберцях.",
        video_link="https://youtube.com/example_borscht",
        ingredients=my_ingredients,
        cuisine="Українська"
    )

    borscht.show_recipe()

    borscht.add_ingredient("Сметана")
    print()
    borscht.show_recipe()