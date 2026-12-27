from game import winner

def test_same_move_is_draw():
    assert winner("камень", "камень") == "ничья"

def test_rock_beats_scissors():
    assert winner("камень", "ножницы") == "ты"

def test_paper_beats_rock():
    assert winner("камень", "бумага") == "компьютер"
