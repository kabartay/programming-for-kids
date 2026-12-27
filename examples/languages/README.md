# 🌍 Одна задача на семи языках

Все файлы делают одно и то же: считают пятёрки в списке `5, 4, 5, 3, 5` и печатают ответ `3`.
Открой два файла рядом и найди в каждом список, цикл, условие и счётчик. В SQL цикла нет: там ты
описываешь, **что** найти, а как искать, решает база данных.

| Язык | Файл | Как запустить |
|---|---|---|
| Python | [grades.py](grades.py) | `python grades.py` |
| JavaScript | [grades.mjs](grades.mjs) | `node grades.mjs` |
| C++ | [grades.cpp](grades.cpp) | `c++ -std=c++17 grades.cpp -o grades`, потом `./grades` |
| Go | [grades.go](grades.go) | `go run grades.go` |
| Rust | [grades.rs](grades.rs) | `rustc grades.rs`, потом `./grades` |
| Swift | [grades.swift](grades.swift) | `swift grades.swift` |
| SQL | [grades.sql](grades.sql) | `sqlite3 :memory: < grades.sql` |

**Задание:** посчитай средний балл хотя бы на двух языках.
