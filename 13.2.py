class Restaurant:

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"Название ресторана: {self.restaurant_name}")
        print(f"Тип кухни: {self.cuisine_type}")

    def open_restaurant(self):
        print(f"Ресторан '{self.restaurant_name}' сейчас открыт!")

newRestaurant = Restaurant("Вкусно и точка", "Фаст-фуд")
restaurant2 = Restaurant("Много лосося","Японская кухня")
restaurant3 = Restaurant("Пхали Хинкали", "Грузинская кухня")
restaurant4 = Restaurant("La Pasta", "Итальянская кухня")

newRestaurant.describe_restaurant()
newRestaurant.open_restaurant()
restaurant2.describe_restaurant()
restaurant3.describe_restaurant()
restaurant4.describe_restaurant()