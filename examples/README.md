# 📂 Примеры кода

Это готовые файлы из [гайда](../README.md). Скачай весь проект (зелёная кнопка **Code → Download ZIP**),
открой папку `examples` в редакторе и запускай.

| Файл | Что делает | Что установить | Как запустить |
|---|---|---|---|
| [hello.py](hello.py) | здоровается по имени | ничего | `python hello.py` |
| [tiny_llm.py](tiny_llm.py) | игрушечная языковая модель | ничего | `python tiny_llm.py` |
| [index.html](index.html) | страница с кнопкой | ничего | двойной щелчок |
| [game.py](game.py) | круг, которым управляешь стрелками | `pip install pygame-ce` | `python game.py` |
| [charts.py](charts.py) | таблица и график | `pip install pandas matplotlib` | `python charts.py` |
| [iris.py](iris.py) | модель, которая различает цветы | `pip install scikit-learn` | `python iris.py` |
| [server.py](server.py) | сервер на Python | `pip install flask` | `python server.py` |
| [server.js](server.js) | тот же сервер на JavaScript | Node.js, потом `npm install` | `node server.js` |
| [main.go](main.go) | тот же сервер на Go | Go | `go run main.go` |
| [site_test.py](site_test.py) | сам заполняет форму в браузере | Chrome и `pip install selenium` | `python site_test.py` |

**Ещё три папки:**

- [languages](languages/) — одна задача на семи языках
- [rock_paper_scissors](rock_paper_scissors/) — игра «камень, ножницы, бумага» и тесты к ней:
  `pip install pytest`, потом `python -m pytest rock_paper_scissors`
- [bugs](bugs/) — найди ошибку в готовом коде

- На macOS и Linux пиши `python3` вместо `python`
- Все библиотеки для Python сразу: `pip install -r requirements.txt`
- Не ставится или не запускается? Смотри [установку](../README.md#установка-python-на-свой-компьютер)
  и [что делать, когда ничего не работает](../README.md#-что-делать-когда-ничего-не-работает)

## Измени что-нибудь

Запустить чужой код — только начало. Попробуй:

- **hello.py** — спроси ещё и возраст, посчитай, сколько лет будет через десять лет
- **tiny_llm.py** — вставь текст любимой сказки
- **index.html** — пусть кнопка меняет цвет страницы
- **game.py** — добавь движение вверх и вниз и не выпускай круг за край экрана
- **charts.py** — замени продажи на свои данные: шаги, оценки, время за играми
- **iris.py** — поставь `test_size=0.5`. Изменилась ли точность?
- **server.py** — добавь ещё одну страницу, например `/bye`
