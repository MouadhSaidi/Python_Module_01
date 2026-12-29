# DID NOT FINISH, still needs Vegetale class

class Plant:
    def __init__(self, name, height, age):
        self._name = name
        self._height = height
        if (height < 0):
            self._height = 0
            print(f"{self._name}: Error, height can't be negative")
            print("plant height is now 0cm (default)")
        self._age = age
        if (age < 0):
            self._age = 0
            print(f"{self._name}: Error, height can't be negative")
            print("plant height is now 0 days (default)")
        self._growth = 0

    def show(self) -> None:
        print(f"{self._name}: ", self.get_height(), "cm, ", end="")
        print(self.get_age(), "days old")

    def grow(self) -> None:
        self._growth = self._growth + 0.8

    def age(self) -> None:
        self._age = self._age + 1

    def print_growth(self) -> None:
        print(f"Groth this week: {self._growth}cm")

    def set_height(self, height: int) -> None:
        if (height < 0):
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            print(f"Height updated: {height}cm")
            self._height = height

    def set_age(self, age: int) -> None:
        if (age < 0):
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            print(f"Age updated: {age} days")
            self._age = age

    def get_height(self) -> int:
        total_height = self._height + self._growth
        return total_height

    def get_age(self) -> int:
        return self._age


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._did_bloom = 0

    def bloom(self) -> None:
        self._did_bloom = 1

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if (bloom == 1):
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int, t_dia: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = t_dia

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self._name} now produce a shade of ", end="")
        print(f"{self._height}cm long and {self._trunk_diameter}cm wide.")



def main() -> None:
    print("=== Garden Security System ===")
    Rose = Plant("Rose", 15, 10)
    print("Plant created: ", end="")
    Rose.show()
    print("\n")
    Rose.set_height(25)
    Rose.set_age(30)
    print("\n")
    Rose.set_height(-10)
    Rose.set_age(-20)
    print("\n")
    print("Current state: ")
    Rose.show()


if __name__ == "__main__":
    main()
