import pytest
from water_flow import pressure_loss_from_fittings, reynolds_number


# ---------- Basic placeholder ----------
def test_placeholder():
    assert True


# ---------- Tests for pressure_loss_from_fittings ----------
def test_pressure_loss_from_fittings_case1():
    result = pressure_loss_from_fittings(0, 3)
    assert result == 0


def test_pressure_loss_from_fittings_case2():
    result = pressure_loss_from_fittings(1.65, 0)
    assert result == pytest.approx(0.0, abs=0.001)


def test_pressure_loss_from_fittings_case3():
    result = pressure_loss_from_fittings(1.65, 2)
    assert result == pytest.approx(-0.109, abs=0.001)


def test_pressure_loss_from_fittings_case4():
    result = pressure_loss_from_fittings(1.75, 2)
    assert result == pytest.approx(-0.122, abs=0.001)


def test_pressure_loss_from_fittings_case5():
    result = pressure_loss_from_fittings(1.75, 5)
    assert result == pytest.approx(-0.306, abs=0.001)


# ---------- Tests for reynolds_number ----------
def test_reynolds_number_case1():
    result = reynolds_number(0.048692, 0)
    assert result == 0
