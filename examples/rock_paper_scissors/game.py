import random

beats = {"камень": "ножницы", "ножницы": "бумага", "бумага": "камень"}

def winner(player, computer):
    if player == computer:
        return "ничья"
    if beats[player] == computer:
        return "ты"
    return "компьютер"


def play():
    score = {"ты": 0, "компьютер": 0, "ничья": 0}
    while score["ты"] < 3 and score["компьютер"] < 3:
        player = input("Твой ход: ")
        if player not in beats:
            print("Такого хода нет")
            continue
        computer = random.choice(list(beats))
        result = winner(player, computer)
        score[result] += 1
        print(f"Мой ход: {computer}. Победа: {result}. Счёт {score['ты']}:{score['компьютер']}")
    print("Игра окончена")


# Игра начнётся, только если запустить этот файл, а не подключить его из теста
if __name__ == "__main__":
    play()
