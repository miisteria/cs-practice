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

# Задание 3. Время на дорогу

travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52
])

fig, ax = plt.subplots(figsize=(8, 4))

ax.hist(travel_minutes, bins=6, edgecolor="black")
# Гистограмма: делим время на 6 интервалов.
# Высота столбца — сколько студентов попало в интервал.
# edgecolor задаёт цвет границ столбцов.

ax.set_title("Время на дорогу до университета")
ax.set_xlabel("Время, мин")
ax.set_ylabel("Число студентов")

ax.grid(axis="y", alpha=0.4)
# Горизонтальная сетка.
# alpha задаёт прозрачность: 0 — невидимо, 1 — непрозрачно.

fig.tight_layout()
fig.savefig(charts / "03_travel_time.png")
plt.close(fig)


# Задание 4. Подготовка и тест

study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

fig, ax = plt.subplots(figsize=(8, 4))

ax.scatter(study_hours, test_score, s=70, alpha=0.7)
# Каждая точка — одна пара: часы подготовки и баллы.
# s=70 задаёт размер точек, alpha=0.7 — прозрачность.

ax.set_title("Подготовка и результат теста")
ax.set_xlabel("Подготовка, часы")
ax.set_ylabel("Баллы")

fig.tight_layout()
fig.savefig(charts / "04_study_score.png")
plt.close(fig)


# Задание 5. Две панели

fig, axes = plt.subplots(1, 2, figsize=(12, 4))
# Создаём один рисунок: 1 строка, 2 графика.
# axes[0] — левый график, axes[1] — правый.


# Левая панель: повторяем график посещений.

axes[0].plot(days, visitors, marker="o")
axes[0].set_title("Посещения библиотеки за неделю")
axes[0].set_xlabel("День недели")
axes[0].set_ylabel("Посетители, чел.")
axes[0].grid(True)


# Правая панель: повторяем столбчатую диаграмму.

bars = axes[1].bar(courses, students)
axes[1].bar_label(bars, padding=3)

axes[1].set_title("Запись на факультативы")
axes[1].set_xlabel("Факультатив")
axes[1].set_ylabel("Студенты, чел.")
axes[1].set_ylim(0, 40)

axes[1].tick_params(axis="x", labelrotation=15)
# Немного поворачиваем длинные подписи факультативов.


fig.suptitle("Данные студенческого кампуса")
# Общий заголовок всего рисунка.

fig.tight_layout()
fig.savefig(charts / "05_two_panels.png")
plt.close(fig)