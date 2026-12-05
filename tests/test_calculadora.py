import pytest

from src.calculadora import calcular, division, multiplica, potencia, resta, suma


def test_suma():
    assert suma(2, 3) == 5


def test_resta():
    assert resta(5, 3) == 2


def test_multiplica():
    assert multiplica(4, 3) == 12


def test_potencia():
    assert potencia(2, 3) == 8


def test_division():
    assert division(10, 2) == 5
    with pytest.raises(ValueError):
        division(10, 0)


def test_calcular():
    assert calcular(0) == 0
    assert calcular(5) == 6
    assert calcular(15) == 30
