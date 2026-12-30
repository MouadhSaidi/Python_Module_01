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
        self._stats = self._Stats()

    @staticmethod
    def check_age(n: int) -> None:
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
        print(f"Growth this week: {self._growth:.1f}cm")

    def set_height(self, height: int) -> None:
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

    class _Stats:
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def display(self) -> None:
            print(f"Stats: {self._grow_calls} grow, ", end="")
            print(f"{self._age_calls} age, {self._show_calls} show")


class Flower(Plant):
    def __init__(self, n: str, h: float, a: int, color: str) -> None:
        super().__init__(n, h, a)
        self._color: str = color
        self._bloom: int = 0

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
        self._tree_stats: Tree._Stats = Tree._Stats()
        self._stats = self._tree_stats

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self._name} now produces a shade of ", end="")
        print(f"{self.get_height():.1f}cm long and ", end="")
        print(f"{self._trunk_diameter:.1f}cm wide.")
        self._tree_stats.record_shade()

    class _Stats(Plant._Stats):
        def __init__(self) -> None:
            super().__init__()
            self._produce_shade_calls: int = 0

        def display(self) -> None:
            super().display()
            print(f"{self._produce_shade_calls} shade")

        def record_shade(self) -> None:
            self._produce_shade_calls += 1


class Vegetable(Plant):
    def __init__(self, n: str, h: float, a: int, h_s: str, n_v: float) -> None:
        super().__init__(n, h, a)
        self._harvest_season: str = h_s
        self._nutritional_value: float = n_v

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
    def __init__(self, n: str, h: float, a: int, color: str) -> None:
        super().__init__(n, h, a, color)
        self._seeds: int = 0

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")

    def bloom(self) -> None:
        super().bloom()
        self._seeds = 42


def show_stats(plant: Plant) -> None:
    print(f"[statistics for {plant._name}]")
    plant._stats.display()


def main() -> None:
    print("=== Garden Statistics ===")
    print("=== Check year-old")
    Plant.check_age(30)
    Plant.check_age(400)
    print("")
    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()
    show_stats(rose)
    print(f"[asking the {rose._name} to grow and bloom]")
    rose.bloom()
    rose.grow()
    rose.show()
    show_stats(rose)
    print("")
    print("=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    oak.show()
    show_stats(oak)
    print(f"[asking the {oak._name} to produce shade]")
    oak.produce_shade()
    show_stats(oak)
    print("")
    print("=== Seed")
    sunflower = Seed("Sunflower", 80, 45, "yellow")
    sunflower.show()
    print(f"[make {sunflower._name} grow, age and bloom]")
    sunflower.age()
    sunflower.grow()
    sunflower.bloom()
    sunflower.show()
    show_stats(sunflower)
    print("")
    print("=== Anonymous")
    unknown = Plant.anonymous_plant()
    unknown.show()
    show_stats(unknown)


if __name__ == "__main__":
    main()
