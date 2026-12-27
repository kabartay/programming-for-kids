"""Собирает картинки для README.md: python3 assets/build_visuals.py

Все числа лежат в списках ниже. Изменились данные — поправь их, запусти скрипт
и обнови подпись alt у картинки в README.
Сторонние библиотеки не нужны.
"""

from html import escape
from pathlib import Path

OUT = Path(__file__).parent
WIDTH = 800
BG, PANEL, LINE = "#221657", "#2E2070", "#4A3B94"
INK, MUTED, DARK = "#F4F1FF", "#C3B9EE", "#1B1140"
YELLOW, GREEN, BLUE, CORAL = "#FFBF1F", "#4CC36B", "#3D8BFF", "#FF4F6D"
AMBER = "#C98500"
FONT = "-apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif"


def text(x, y, value, size=18, fill=INK, weight=400, anchor="start"):
    return (
        f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}" '
        f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>'
    )


def rect(x, y, w, h, fill, radius=0):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{radius}" fill="{fill}"/>'


def line(x1, y1, x2, y2, color=LINE, width=1, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" '
        f'stroke="{color}" stroke-width="{width}"{extra}/>'
    )


def save(name, height, label, parts):
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" '
        f'width="{WIDTH}" height="{height}" role="img" aria-label="{escape(label)}" '
        f'font-family="{FONT}">\n'
        f"{rect(0, 0, WIDTH, height, BG, 24)}\n" + "\n".join(parts) + "\n</svg>\n"
    )
    (OUT / name).write_text(svg, encoding="utf-8")


def roadmap():
    steps = [
        ("0", "Пробую", "силы", "1–2 недели", "нравится?", YELLOW),
        ("1", "Блоки", "Scratch", "9–11 лет", "своя игра", "#A6C947"),
        ("2", "Первый", "язык: Python", "с 11–12 лет", "функции", GREEN),
        ("3", "Свои", "проекты", "с 12–13 лет", "3 проекта", "#45B0B0"),
        ("4", "Своё", "направление", "с 13–14 лет", "свой проект", BLUE),
        ("5", "Глубже", "и дальше", "с 15 лет", "", "#B18CFF"),
    ]
    height, col, base = 440, WIDTH / 6, 262
    parts = ['<clipPath id="c"><rect width="800" height="440" rx="24"/></clipPath>', '<g clip-path="url(#c)">']
    for x, y, r in [(40, 120, 2), (150, 150, 3), (215, 125, 2), (330, 95, 2), (450, 40, 3), (560, 85, 2), (770, 30, 2)]:
        parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}"/>')
    parts.append(text(28, 44, "Карта пути", 28, INK, 800))
    parts.append(text(28, 72, "Шаг за шагом, а не по возрасту", 18, MUTED))
    for i, (num, one, two, age, check, color) in enumerate(steps):
        x, y = i * col, base - i * 20
        parts.append(
            f'<path d="M{x:.1f} {y} h40 a6 6 0 0 0 6 6 h22 a6 6 0 0 0 6 -6 h{col - 74:.1f} '
            f'V{height} h-{col:.1f}z" fill="{color}"/>'
        )
        parts += [
            text(x + 12, y + 50, num, 38, DARK, 800),
            text(x + 12, y + 82, one, 19, DARK, 800),
            text(x + 12, y + 104, two, 18, DARK, 700),
            text(x + 12, y + 132, age, 16, DARK),
        ]
        if check:
            parts.append(text(x + 12, y + 157, "✓ " + check, 15, DARK, 600))
    parts.append(
        '<g transform="translate(728 92) rotate(28) scale(.95)">'
        f'<path d="M-9 34 Q0 70 9 34z" fill="{YELLOW}"/>'
        f'<path d="M-14 18l-14 20 14-4zM14 18l14 20-14-4z" fill="{CORAL}"/>'
        f'<path d="M0-46C22-24 20 14 14 34h-28C-20 14-22-24 0-46z" fill="{INK}"/>'
        f'<path d="M0-46C9-37 14-27 16-18h-32C-14-27-9-37 0-46z" fill="{CORAL}"/>'
        f'<circle cy="2" r="8.5" fill="{BLUE}" stroke="{DARK}" stroke-width="3.5"/></g></g>'
    )
    save("roadmap.svg", height, "Карта пути: шесть шагов от первой пробы до своего направления", parts)


def calendar():
    months = ["авг", "сен", "окт", "ноя", "дек", "янв", "фев", "мар", "апр", "май", "июн", "июл"]
    # (название, [(начало, конец) в месяцах от августа], запись?)
    rows = [
        ("Т-Поколение: отбор", [(0, 1)], True),
        ("Яндекс Лицей: набор", [(0.8, 1.4), (5, 6)], True),
        ("«Код будущего»: набор", [(0.8, 2)], True),
        ("ВсОШ: школьный этап", [(1, 3)], False),
        ("ВсОШ: муниципальный", [(3, 5)], False),
        ("«Час ИИ»", [(4, 5)], False),
        ("ВсОШ: региональный", [(5, 7)], False),
        ("ВсОШ: финал", [(7, 9)], False),
        ("IT-куб, Кванториум", [(10.7, 12)], True),
    ]
    left, col, top, step = 248, 44, 118, 34
    height = top + step * len(rows) + 24
    parts = [text(28, 44, "Когда что происходит", 26, INK, 800)]
    parts += [rect(28, 60, 14, 14, AMBER, 4), text(50, 73, "запись и отбор", 16, MUTED)]
    parts += [rect(190, 60, 14, 14, BLUE, 4), text(212, 73, "соревнования и события", 16, MUTED)]
    for i, month in enumerate(months):
        parts.append(text(left + col * (i + 0.5), top - 14, month, 16, MUTED, anchor="middle"))
        parts.append(line(left + col * i, top - 4, left + col * i, height - 20))
    for r, (name, spans, signup) in enumerate(rows):
        y = top + step * r
        parts.append(text(28, y + 19, name, 17))
        for start, end in spans:
            parts.append(rect(left + col * start + 2, y + 5, col * (end - start) - 4, 18, AMBER if signup else BLUE, 6))
    save("calendar.svg", height, "Календарь учебного года: наборы на программы и этапы олимпиад", parts)


def salaries():
    # Медианы, тыс. ₽ в месяц: джуниор, мидл, сеньор.
    # Калькулятор зарплат Хабр Карьеры, 27 декабря 2026 года
    rows = [
        ("Data Scientist", 113, 238, 380),
        ("ML-разработчик (AI)", 113, 221, 367),
        ("DevOps", 110, 223, 352),
        ("Бэкенд", 98, 218, 346),
        ("Инженер данных", 137, 230, 342),
        ("Фронтенд", 88, 189, 336),
        ("Автотестирование", 108, 202, 303),
        ("Аналитик данных", 103, 181, 292),
        ("Ручное тестирование", 79, 143, 222),
    ]
    average = 109  # Росстат, январь–август 2026 года
    colors = ["#CFE1FF", "#7FB0FF", BLUE]
    left, right, top, step = 226, 770, 150, 44
    height = top + step * len(rows) + 44

    def pos(value):
        return left + (right - left) * value / 410

    bottom = top + step * len(rows)
    parts = [
        text(28, 44, "Опыт меняет зарплату сильнее, чем направление", 25, INK, 800),
        text(28, 70, "Медианы в IT, тыс. ₽ в месяц, Россия, декабрь 2026 года", 16, MUTED),
    ]
    for i, name in enumerate(["джуниор", "мидл", "сеньор"]):
        parts += [f'<circle cx="{35 + i * 112}" cy="94" r="7" fill="{colors[i]}"/>', text(48 + i * 112, 100, name, 16)]
    parts += [
        line(pos(average), top - 12, pos(average), bottom, YELLOW, 2, "5 5"),
        text(pos(average), top - 18, f"средняя зарплата в стране: {average}", 15, YELLOW, anchor="middle"),
    ]
    for r, (name, *values) in enumerate(rows):
        y = top + step * r + 28
        parts += [text(28, y + 6, name, 17), line(pos(values[0]), y, pos(values[2]), y, "#6C5CB8", 3)]
        for value, color in zip(values, colors):
            x = pos(value)
            parts += [
                f'<circle cx="{x:.1f}" cy="{y}" r="7" fill="{color}" stroke="{BG}" stroke-width="2"/>',
                f'<text x="{x:.1f}" y="{y - 12}" font-size="16" font-weight="600" text-anchor="middle" fill="{INK}" '
                f'stroke="{BG}" stroke-width="4" paint-order="stroke">{value}</text>',
            ]
    parts.append(text(28, height - 14, "Источники: калькулятор Хабр Карьеры; Росстат, январь–август 2026", 14, MUTED))
    save("salaries.svg", height, "Медианные зарплаты в IT, тыс. ₽ (джуниор, мидл, сеньор). "
         + "; ".join(f"{n}: {a}, {b}, {c}" for n, a, b, c in rows), parts)


def projects():
    groups = [
        ("Шаг 1", "Scratch", "#A6C947", [
            ("Открытка с анимацией", "порядок команд, события"),
            ("Догонялки или лабиринт", "циклы, касания, условия"),
            ("Викторина со счётом", "переменные"),
        ]),
        ("Шаг 2", "Python", GREEN, [
            ("«Угадай число»", "ввод, while, if"),
            ("Калькулятор оценок", "списки, функции"),
            ("«Виселица»", "строки, игровой цикл"),
        ]),
        ("Шаг 3", "Свои проекты", "#45B0B0", [
            ("Змейка на Pygame", "координаты, столкновения"),
            ("Чат-бот для класса", "библиотеки, секретный токен"),
            ("Сайт-портфолио", "HTML, CSS, публикация"),
        ]),
        ("Шаг 4", "Направление", BLUE, [("Проект для других людей", "всё сразу и отзывы")]),
    ]
    parts = [text(28, 44, "Десять проектов: от открытки до своей программы", 25, INK, 800)]
    y, number = 72, 1
    for step, kind, color, items in groups:
        tall = 40 * len(items) + 8 if len(items) > 1 else 56
        parts += [
            rect(28, y, 744, tall, PANEL, 12), rect(28, y, 140, tall, color, 12), rect(150, y, 18, tall, color),
            text(42, y + tall / 2 - 3, step, 20, DARK, 800), text(42, y + tall / 2 + 18, kind, 16, DARK),
        ]
        for i, (name, skill) in enumerate(items):
            row = y + tall / 2 + 6 + (i - (len(items) - 1) / 2) * 40
            parts += [
                text(208, row, number, 18, YELLOW, 800, "end"),
                text(222, row, name, 18, INK, 700), text(500, row, skill, 17, MUTED),
            ]
            number += 1
        y += tall + 10
    save("projects.svg", y + 14, "Десять проектов по шагам", parts)


def ai_steps():
    rows = [
        ("0–1", "Scratch", "не нужен", "если интересно — вместе со взрослым", "#A6C947"),
        ("2", "Первый язык", "объясняет", "ошибку или тему; код пишешь сам", GREEN),
        ("3", "Свои проекты", "+ подсказывает", "даёт задачи и советы по твоему коду", "#45B0B0"),
        ("4", "Направление", "+ дописывает", "куски, которые ты можешь объяснить", BLUE),
        ("5", "Глубже", "+ работает агентом", "в отдельном проекте, с Git и тестами", "#B18CFF"),
    ]
    parts = [text(28, 44, "Что можно поручить ИИ", 25, INK, 800), text(28, 70, "Каждый шаг добавляет новое к предыдущему", 16, MUTED)]
    for i, (step, name, main, detail, color) in enumerate(rows):
        y = 92 + 62 * i
        parts += [
            rect(28, y, 744, 52, PANEL, 12), rect(28, y, 196, 52, color, 12), rect(206, y, 18, 52, color),
            text(42, y + 34, step, 22, DARK, 800), text(92, y + 33, name, 17, DARK, 700),
            text(244, y + 33, main, 18, INK, 700), text(436, y + 33, detail, 17, MUTED),
        ]
    save("ai-steps.svg", 92 + 62 * len(rows) + 14, "Что можно поручить ИИ на каждом шаге", parts)


def bars(name, title, subtitle, rows, maximum, source):
    left, right, top, step = 268, 700, 100, 46
    height = top + step * len(rows) + 40
    parts = [text(28, 44, title, 25, INK, 800), text(28, 70, subtitle, 16, MUTED)]
    for r, (label, value, shown, color) in enumerate(rows):
        y, width = top + step * r, (right - left) * value / maximum
        parts += [text(28, y + 21, label, 17), rect(left, y + 3, width, 24, color, 4), text(left + width + 12, y + 23, shown, 20, INK, 800)]
    parts += [line(left, top - 4, left, top + step * len(rows) - 8, MUTED), text(28, height - 14, source, 14, MUTED)]
    save(name, height, title + ". " + "; ".join(f"{a}: {c}" for a, _, c, _ in rows), parts)


def flow(name, title, boxes, labels=(), back="", back_to=0):
    """Ряд блоков со стрелками. labels — подписи над стрелками, back — подпись обратной стрелки."""
    gap = 78 if labels else 26
    box = (WIDTH - 56 - gap * (len(boxes) - 1)) / len(boxes)
    top, box_h = 74, 92
    height = top + box_h + (64 if back else 28)
    colors = [YELLOW, "#A6C947", GREEN, "#45B0B0", BLUE, "#B18CFF"]
    parts = [text(28, 44, title, 24, INK, 800)]
    for i, (one, two) in enumerate(boxes):
        x, middle = 28 + i * (box + gap), top + box_h / 2
        parts += [
            rect(x, top, box, box_h, PANEL, 12),
            rect(x + 12, top + 12, 26, 5, colors[i], 2),
            text(x + 12, top + 46, one, 17, INK, 700),
            text(x + 12, top + 70, two, 16, MUTED),
        ]
        if i < len(boxes) - 1:
            end = x + box + gap - 5
            parts += [
                line(x + box + 5, middle, end - 7, middle, INK, 2),
                f'<path d="M{end:.1f} {middle} l-9 -6 v12z" fill="{INK}"/>',
            ]
            if labels:
                parts.append(text(x + box + gap / 2, middle - 12, labels[i], 14, YELLOW, 700, "middle"))
    if back:
        start, end = 28 + (len(boxes) - 1) * (box + gap) + box / 2, 28 + back_to * (box + gap) + box / 2
        low = top + box_h + 34
        parts += [
            f'<path d="M{start:.1f} {top + box_h + 5} V{low - 10} q0 10 -10 10 H{end + 10:.1f} q-10 0 -10 -10 V{top + box_h + 13}" '
            f'fill="none" stroke="{INK}" stroke-width="2"/>',
            f'<path d="M{end:.1f} {top + box_h + 5} l-6 9 h12z" fill="{INK}"/>',
            rect((start + end) / 2 - len(back) * 4.6 - 10, low - 13, len(back) * 9.2 + 20, 26, BG),
            text((start + end) / 2, low + 5, back, 15, YELLOW, 700, "middle"),
        ]
    save(name, height, title + ": " + ", ".join(f"{a} {b}".strip() for a, b in boxes), parts)


def badges():
    rows = [
        # файл, подпись, значение, ширина подписи и значения, цвет, цвет текста
        ("age", "возраст", "9–15 лет", 74, 78, YELLOW, DARK),
        ("free", "начать", "бесплатно", 66, 88, GREEN, DARK),
        ("checked", "проверено", "декабрь 2026", 90, 108, "#B18CFF", DARK),
        ("license", "лицензия", "MIT", 82, 46, BLUE, DARK),
        ("fixes", "исправления", "приветствуются", 104, 124, CORAL, DARK),
    ]
    (OUT / "badges").mkdir(exist_ok=True)
    for name, label, value, left, right, color, ink in rows:
        width = left + right
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 26" width="{width}" height="26" '
            f'role="img" aria-label="{label}: {value}" font-family="{FONT}">\n'
            f'<clipPath id="r"><rect width="{width}" height="26" rx="6"/></clipPath>\n<g clip-path="url(#r)">\n'
            f"{rect(0, 0, left, 26, BG)}\n{rect(left, 0, right, 26, color)}\n</g>\n"
            f'{text(left / 2, 17.5, label, 13, INK, 500, "middle")}\n'
            f'{text(left + right / 2, 17.5, value, 13, ink, 700, "middle")}\n</svg>\n'
        )
        (OUT / "badges" / f"{name}.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    badges()
    roadmap()
    calendar()
    salaries()
    projects()
    ai_steps()
    bars(
        "competition.svg", "Резюме на одну вакансию", "Чем больше, тем труднее найти работу. hh.ru, 2026 год",
        [("IT, март", 22.9, "22,9", BLUE), ("IT, ноябрь", 32.6, "32,6", BLUE), ("Все профессии, ноябрь", 9.6, "9,6", "#8F82CF")],
        33, "Источник: обзор Tproger по данным hh.ru, декабрь 2026",
    )
    bars(
        "ai-study.svg", "С ИИ сделали, но поняли хуже", "Средний результат теста после работы с новой библиотекой",
        [("Работали с ИИ", 50, "50%", BLUE), ("Работали без ИИ", 67, "67%", BLUE)],
        100, "Источник: Anthropic, 2026. 52 взрослых программиста, одна библиотека",
    )
    flow(
        "debugging.svg", "Программа не работает? Иди по порядку",
        [("Прочитай", "ошибку"), ("Проверь", "print()"), ("Сократи", "код"),
         ("Объясни", "утёнку"), ("Поищи", "ошибку"), ("Спроси", "человека")],
    )
    flow(
        "git.svg", "Как код попадает на GitHub",
        [("Файлы", "твоя папка"), ("Отобрано", "для версии"), ("История", "всех версий"), ("GitHub", "в интернете")],
        labels=["add", "commit", "push"], back="git pull",
    )
    flow(
        "agent.svg", "Как работать с ИИ-агентом",
        [("Коммит", "сохранись"), ("Задача", "опиши точно"), ("План", "прочитай"),
         ("Изменение", "одно за раз"), ("Проверка", "запусти")],
        back="не понял или сломалось — уточни задачу", back_to=1,
    )
