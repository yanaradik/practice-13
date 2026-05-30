class Restaurant:

    def __init__(self, restaurant_name, cuisine_type, rating=0.0):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.rating = rating

    def describe_restaurant(self):
        print(f"Название ресторана: {self.restaurant_name}")
        print(f"Тип кухни: {self.cuisine_type}")
        print(f"Текущий рейтинг: {self.rating} ★")

    def open_restaurant(self):
        print(f"Ресторан '{self.restaurant_name}' сейчас открыт!")

    def update_rating(self, new_rating):
        if 0 <= new_rating <= 5:
            self.rating = new_rating
            print(f"Рейтинг обновлён до {new_rating}")
        else:
            print("Рейтинг должен быть от 0 до 5")


newRestaurant = Restaurant("Вкусно и точка", "Фаст-фуд", "4.0")


newRestaurant.describe_restaurant()
newRestaurant.update_rating(4.9)
newRestaurant.open_restaurant()
