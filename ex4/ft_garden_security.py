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
        self._growth: float = 0

    def show(self) -> None:
        print(f"{self._name}: ", self.get_height(), "cm, ", end="", sep="")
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


def main() -> None:
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15, 10)
    print("Plant created: ", end="")
    rose.show()
    print()
    rose.set_height(25)
    rose.set_age(30)
    print()
    rose.set_height(-10)
    rose.set_age(-20)
    print()
    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    main()
