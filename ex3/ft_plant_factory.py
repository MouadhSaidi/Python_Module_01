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
    Rose = Plant("Rose", 25, 30)
    Oak = Plant("Oak", 200, 365)
    Cactus = Plant("Cactus", 5, 90)
    Sunflower = Plant("Sunflower", 80, 45)
    Fern = Plant("Fern", 15, 120)
    print("=== Plant Factory Output ===")
    print("Created: ", end="")
    Rose.show()
    print("Created: ", end="")
    Oak.show()
    print("Created: ", end="")
    Cactus.show()
    print("Created: ", end="")
    Sunflower.show()
    print("Created: ", end="")
    Fern.show()


if __name__ == "__main__":
    main()
