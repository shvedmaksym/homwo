import math
import os


class Figure:
    def area(self):
        return 0

    def perimeter(self):
        return 0


class Triangle(Figure):
    def __init__(self, a, b, c):
        self.a, self.b, self.c = a, b, c

    def perimeter(self):
        return self.a + self.b + self.c

    def area(self):
        p = self.perimeter() / 2
        # Перевірка на можливість існування трикутника
        arg = p * (p - self.a) * (p - self.b) * (p - self.c)
        return math.sqrt(max(0, arg))


class Rectangle(Figure):
    def __init__(self, a, b):
        self.a, self.b = a, b

    def perimeter(self):
        return 2 * (self.a + self.b)

    def area(self):
        return self.a * self.b


class Trapeze(Figure):
    def __init__(self, a, b, c, d):
        self.a, self.b, self.c, self.d = a, b, c, d

    def perimeter(self):
        return self.a + self.b + self.c + self.d

    def area(self):
        if abs(self.a - self.b) < 1e-9: return self.a * self.c  # спрощено
        diff = abs(self.a - self.b)
        h_sq = self.c ** 2 - (((diff ** 2 + self.c ** 2 - self.d ** 2) / (2 * diff)) ** 2)
        h = math.sqrt(max(0, h_sq))
        return ((self.a + self.b) / 2) * h


class Parallelogram(Figure):
    def __init__(self, a, b, h):
        self.a, self.b, self.h = a, b, h

    def perimeter(self):
        return 2 * (self.a + self.b)

    def area(self):
        return self.a * self.h


class Circle(Figure):
    def __init__(self, r):
        self.r = r

    def perimeter(self):
        return 2 * math.pi * self.r

    def area(self):
        return math.pi * (self.r ** 2)


def process_file(filename):
    figures = []
    if not os.path.exists(filename):
        print(f"Помилка: Файл {filename} не знайдено.")
        return

    with open(filename, 'r', encoding='utf-8') as file:
        for line in file:
            parts = line.split()
            if not parts: continue

            name = parts[0]
            try:
                params = list(map(float, parts[1:]))
                if name == "Triangle":
                    figures.append(Triangle(*params))
                elif name == "Rectangle":
                    figures.append(Rectangle(*params))
                elif name == "Trapeze":
                    figures.append(Trapeze(*params))
                elif name == "Parallelogram":
                    figures.append(Parallelogram(*params))
                elif name == "Circle":
                    figures.append(Circle(*params))
            except Exception:
                continue

    if not figures:
        print(f"Файл {filename} порожній або містить помилки.")
        return

    max_area_fig = max(figures, key=lambda f: f.area())
    max_perim_fig = max(figures, key=lambda f: f.perimeter())

    print(f"=== Результати для {filename} ===")
    print(f"Найбільша площа: {max_area_fig.area():.2f} ({type(max_area_fig).__name__})")
    print(f"Найбільший периметр: {max_perim_fig.perimeter():.2f} ({type(max_perim_fig).__name__})")
    print("-" * 30)


# Отримуємо шлях до папки, де лежить цей скрипт
current_dir = os.path.dirname(os.path.abspath(__file__))

for i in ["01", "02", "03"]:
    # З'єднуємо шлях до папки з ім'ям файлу
    file_path = os.path.join(current_dir, f"input{i}")
    process_file(file_path)