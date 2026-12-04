from converter import celsius_to_fahrenheit, fahrenheit_to_celsius


def test_freezing_point():
    assert celsius_to_fahrenheit(0) == 32


def test_boiling_point():
    assert celsius_to_fahrenheit(100) == 212


def test_reverse_boiling():
    assert fahrenheit_to_celsius(212) == 100


def test_crossover_point():
    assert fahrenheit_to_celsius(-40) == -40
