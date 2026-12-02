import matplotlib.pyplot as plt  # Построение графиков
import numpy as np               # Работа с массивами
from pathlib import Path         # Работа с путями и папками


charts = Path(__file__).resolve().parent / "charts"
# Папка charts рядом с main.py независимо от места запуска.

charts.mkdir(exist_ok=True)
# Создаём папку. Если она уже есть, ошибки не будет.


# Задание 1. Посещения библиотеки

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

fig, ax = plt.subplots(figsize=(8, 4))
# fig — весь рисунок, ax — область одного графика.
# figsize задаёт ширину и высоту рисунка в дюймах.

ax.plot(days, visitors, marker="o")
# Рисуем линию. marker="o" добавляет круглые точки.

ax.set_title("Посещения библиотеки за неделю")
ax.set_xlabel("День недели")
ax.set_ylabel("Посетители, чел.")

ax.grid(True)
# Добавляем сетку.

fig.tight_layout()
# Подбираем отступы, чтобы подписи помещались.

fig.savefig(charts / "01_library.png")
# Сохраняем рисунок в PNG.

plt.close(fig)
# Закрываем рисунок после сохранения.


# Задание 2. Выбор факультативов

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

fig, ax = plt.subplots(figsize=(8, 4))

bars = ax.bar(courses, students)
# Строим столбцы и сохраняем их в переменную bars.

ax.bar_label(bars, padding=3)
# Добавляем числа над столбцами.
# padding — расстояние между столбцом и подписью.

ax.set_title("Запись на факультативы")
ax.set_xlabel("Факультатив")
ax.set_ylabel("Студенты, чел.")

ax.set_ylim(0, 40)
# Ось Y начинается с 0 и заканчивается на 40.

fig.tight_layout()
fig.savefig(charts / "02_courses.png")
plt.close(fig)

