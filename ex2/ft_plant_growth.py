class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self.height: float = height
        self._age: int = age
        self.growth: float = 0

    def show(self) -> None:
        total_height: float = self.height + self.growth
        print(f"{self.name}: {total_height:.1f}cm, {self._age} days old")

    def grow(self) -> None:
        self.growth = self.growth + 0.8

    def age(self) -> None:
        self._age = self._age + 1

    def print_growth(self) -> None:
        print(f"Growth this week: {self.growth:.1f}cm")


def main() -> None:
    rose = Plant("Rose", 25, 30)
    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age()
        rose.show()
    rose.print_growth()


if __name__ == "__main__":
    main()
