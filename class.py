from abc import ABC, abstractmethod
from typing import List


class Food(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @property
    @abstractmethod
    def mood_bonus(self) -> int:
        pass


class Fish(Food):
    @property
    def name(self) -> str:
        return "Рыба"

    @property
    def mood_bonus(self) -> int:
        return 20


class Meat(Food):
    @property
    def name(self) -> str:
        return "Мясо"

    @property
    def mood_bonus(self) -> int:
        return 30


class Toy:
    def __init__(self, name: str, fun_factor: int):
        self.name = name
        self.fun_factor = fun_factor


class Bowl:
    def __init__(self, capacity: int = 3):
        self.capacity = capacity
        self.food_items: List[Food] = []

    def fill(self, food: Food) -> None:
        if len(self.food_items) < self.capacity:
            self.food_items.append(food)
            print(f"В миску положили: {food.name}")
        else:
            print("Миска уже полная!")

    def take_food(self) -> Food | None:
        if self.food_items:
            return self.food_items.pop()
        return None


class Pet(ABC):
    def __init__(self, name: str, age: int, bowl: Bowl):
        self.name = name
        self.age = age
        self.bowl = bowl
        self.mood = 50

    @abstractmethod
    def speak(self) -> None:
        pass

    def eat(self) -> None:
        food = self.bowl.take_food()
        if food:
            self.mood += food.mood_bonus
            if self.mood > 100:
                self.mood = 100
            print(f"{self.name} съел {food.name}. Настроение: {self.mood}")
        else:
            self.mood -= 10
            print(f"{self.name} смотрит в пустую миску и грустит. Настроение: {self.mood}")

    def play(self, toy: Toy) -> None:
        self.mood += toy.fun_factor
        if self.mood > 100:
            self.mood = 100
        print(f"{self.name} поиграл с {toy.name}. Настроение: {self.mood}")


class Cat(Pet):
    def speak(self) -> None:
        print(f"{self.name}: Мяу!")


class Dog(Pet):
    def speak(self) -> None:
        print(f"{self.name}: Гав!")


class House:
    def __init__(self):
        self.pets: List[Pet] = []
        self.toys: List[Toy] = []

    def add_pet(self, pet: Pet) -> None:
        self.pets.append(pet)
        print(f"В доме новый питомец: {pet.name}")

    def add_toy(self, toy: Toy) -> None:
        self.toys.append(toy)
        print(f"Куплена новая игрушка: {toy.name}")

    def morning_routine(self) -> None:
        print("\n Утренняя перекличка")
        for pet in self.pets:
            pet.speak()

    def playtime(self) -> None:
        print("\n Время игр")
        if not self.toys:
            print("Игрушек нет!")
            return
        for pet in self.pets:
            pet.play(self.toys[0])


if __name__ == "__main__":
    bowl1 = Bowl()
    bowl2 = Bowl()

    cat = Cat("Барсик", 3, bowl1)
    dog = Dog("Рекс", 5, bowl2)

    mouse_toy = Toy("Заводная мышь", 15)
    ball_toy = Toy("Теннисный мячик", 25)

    my_house = House()
    my_house.add_pet(cat)
    my_house.add_pet(dog)
    my_house.add_toy(mouse_toy)
    my_house.add_toy(ball_toy)

    my_house.morning_routine()

    fish = Fish()
    meat = Meat()

    bowl1.fill(fish)
    bowl2.fill(meat)

    print("\n Завтрак")
    cat.eat()
    dog.eat()

    cat.eat()

    my_house.playtime()