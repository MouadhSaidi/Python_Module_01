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
        self._growth = 0.0
        self._stats = self._Stats()

    @staticmethod
    def check_age(n) -> None:
        print(f"Is {n} days more than a year? -> ", end="")
        if (n > 365):
            print("True")
        else:
            print("False")

    @classmethod
    def anonymous_plant(cls) -> "Plant":
        return cls("Unknown plant", 0, 0)

    def show(self) -> None:
        print(f"{self._name}: {self.get_height():.1f}cm, ", end="")
        print(self.get_age(), "days old")
        self._stats._show_calls += 1

    def grow(self) -> None:
        self._growth = self._growth + 0.8
        self._stats._grow_calls += 1

    def age(self) -> None:
        self._age = self._age + 1
        self._stats._age_calls += 1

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

    class _Stats:
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def display(self) -> None:
            print(f"Stats: {self._grow_calls} grow, ", end="")
            print(f"{self._age_calls} age, {self._show_calls} show")


class Flower(Plant):
    def __init__(self, name, height, age, color) -> None:
        super().__init__(name, height, age)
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
    def __init__(self, name, height, age, t_dia) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter: float = t_dia

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self._name} now produce a shade of ", end="")
        print(f"{self._height:.1f}cm long and ", end="")
        print(f"{self._trunk_diameter:.1f}cm wide.")
        self._stats._produce_shade_calls += 1

    class _Stats(Plant._Stats):
        def __init__(self) -> None:
            super().__init__()
            self._produce_shade_calls = 0

        def display(self) -> None:
            super().display()
            print(f"{self._produce_shade_calls} shade")


class Vegetable(Plant):
    def __init__(self, name, height, age, har_sea, nut_val) -> None:
        super().__init__(name, height, age)
        self._harvest_season = har_sea
        self._nutritional_value = nut_val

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


class Seed(Flower):
    def __init__(self, name, height, age, color) -> None:
        super().__init__(name, height, age, color)
        self._seeds = 0

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")

    def bloom(self):
        super().bloom()
        self._seeds += 42


def show_stats(Plant):
    print(f"[statistics for {Plant._name}]")
    Plant._stats.display()


def main() -> None:
    print("=== Garden Statistics ===")
    print("=== Check year-old")
    Plant.check_age(30)
    Plant.check_age(400)
    print("")
    print("=== Flower")
    Rose = Flower("Rose", 15, 10, "red")
    Rose.show()
    show_stats(Rose)
    print(f"[asking the {Rose._name} to grow and bloom]")
    Rose.bloom()
    Rose.grow()
    Rose.show()
    show_stats(Rose)
    print("")
    print("=== Tree")
    Oak = Tree("Oak", 200, 365, 5)
    Oak.show()
    show_stats(Oak)
    print(f"asking the {Oak._name} to produce shade")
    Oak.produce_shade()
    show_stats(Oak)
    print("")
    print("=== Seed")
    Sunflower = Seed("Sunflower", 80, 45, "yellow")
    Sunflower.show()
    print(f"[make {Sunflower._name} grow, age and bloom]")
    Sunflower.age()
    Sunflower.grow()
    Sunflower.bloom()
    Sunflower.show()
    show_stats(Sunflower)
    print("")
    print("=== Anonymous")
    Unknown = Plant.anonymous_plant()
    Unknown.show()
    show_stats(Unknown)


if __name__ == "__main__":
    main()
