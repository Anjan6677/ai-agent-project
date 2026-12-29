from tools import calculator, word_count

def test_calculator():
    assert calculator(10, 20) == 30

def test_word_count():
    assert word_count("Anjan loves AI agents") == 4

from tools import current_date

def test_current_date():
    assert len(current_date()) == 10
