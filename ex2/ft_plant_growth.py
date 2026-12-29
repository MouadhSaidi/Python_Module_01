class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self._age = age
        self.growth = 0

    def show(self) -> None:
        total_height = self.height + self.growth
        print(f"{self.name}: {total_height:.1f}cm, {self._age} days old")

    def grow(self) -> None:
        self.growth = self.growth + 0.8

    def age(self) -> None:
        self._age = self._age + 1

    def print_growth(self) -> None:
        print(f"Groth this week: {self.growth}cm")


def main() -> None:
    Plant1 = Plant("Rose", 25, 30)
    print("=== Garden Plant Growth ===")
    Plant1.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        Plant1.grow()
        Plant1.age()
        Plant1.show()
    Plant1.print_growth()


if __name__ == "__main__":
    main()
