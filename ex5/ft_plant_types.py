class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name
        self._height: float = height
        if (height < 0):
            self._height = 0
            print(f"{self._name}: Error, height can't be negative")
            print("plant height is now 0cm (default)")
        self._age: int = age
        if (age < 0):
            self._age = 0
            print(f"{self._name}: Error, age can't be negative")
            print("plant age is now 0 days (default)")
        self._growth: float = 0.0

    def show(self) -> None:
        print(f"{self._name}: {self.get_height():.1f}cm, ", end="")
        print(self.get_age(), "days old")

    def grow(self) -> None:
        self._growth = self._growth + 0.8

    def age(self) -> None:
        self._age = self._age + 1

    def print_growth(self) -> None:
        print(f"Growth this week: {self._growth:.1f}cm")

    def set_height(self, height: float) -> None:
        if (height < 0):
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            print(f"Height updated: {height}cm")
            self._growth = 0.0
            self._height = height

    def set_age(self, age: int) -> None:
        if (age < 0):
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            print(f"Age updated: {age} days")
            self._age = age

    def get_height(self) -> float:
        total_height = self._height + self._growth
        return total_height

    def get_age(self) -> int:
        return self._age


class Flower(Plant):
    def __init__(self, n: str, h: float, a: int, color: str) -> None:
        super().__init__(n, h, a)
        self._color = color
        self._bloom = 0

    def bloom(self) -> None:
        self._bloom = 1

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if (self._bloom == 1):
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Tree(Plant):
    def __init__(self, n: str, h: float, a: int, t_dia: float) -> None:
        super().__init__(n, h, a)
        self._trunk_diameter: float = t_dia

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self._name} now produces a shade of ", end="")
        print(f"{self.get_height():.1f}cm long and ", end="")
        print(f"{self._trunk_diameter:.1f}cm wide.")


class Vegetable(Plant):
    def __init__(self, n: str, h: float, a: int, h_s: str, n_v: float) -> None:
        super().__init__(n, h, a)
        self._harvest_season = h_s
        self._nutritional_value = n_v

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season}")
        print(f"Nutritional value: {self._nutritional_value:.0f}")

    def age(self) -> None:
        super().age()
        self._nutritional_value += 0.5

    def grow(self) -> None:
        super().grow()
        self._nutritional_value += 0.5


def main() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()
    print(f"[asking the {rose._name} to bloom]")
    rose.bloom()
    rose.show()

    print("=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    oak.show()
    print(f"[asking the {oak._name} to produce shade]")
    oak.produce_shade()

    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5, 10, "April", 0)
    print(f"[make {tomato._name} grow and age for 20 days]")
    for i in range(20):
        tomato.grow()
        tomato.age()
    tomato.show()


if __name__ == "__main__":
    main()
