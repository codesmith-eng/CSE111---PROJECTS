# I exceed the requirement by adding extra test function for converting kpa to psi

from water_flow import water_column_height, \
    pressure_gain_from_water_height, \
    pressure_loss_from_pipe, \
    pressure_loss_from_fittings, \
    reynolds_number, \
    pressure_loss_from_pipe_reduction, \
    kpa_to_psi
from pytest import approx
import pytest

def test_water_column_height():
    column_height = water_column_height(0.0, 0.0)
    assert column_height == approx(0.0, abs=0.001)

    column_height = water_column_height(0.0, 10.0)
    assert column_height == approx(7.5, abs=0.001)

    column_height = water_column_height(25.0, 0.0)
    assert column_height == approx(25.0, abs=0.001)

    column_height = water_column_height(48.3, 12.8)
    assert column_height == approx(57.9, abs=0.001)


def test_pressure_gain_from_water_height():
    pressure_water = pressure_gain_from_water_height(0.0)
    assert pressure_water == approx(0.000, abs=0.001)

    pressure_water = pressure_gain_from_water_height(30.2)
    assert pressure_water == approx(295.628, abs=0.001)

    pressure_water = pressure_gain_from_water_height(50.0)
    assert pressure_water == approx(489.450, abs=0.001)

def test_pressure_loss_from_pipe():
    pressure_loss = pressure_loss_from_pipe(0.048692, 0.00, 0.18, 1.75)
    assert pressure_loss == approx(0.000, abs=0.001)

    pressure_loss = pressure_loss_from_pipe(0.048692, 200.00, 0.000, 1.75)
    assert pressure_loss == approx(0.000, abs=0.001)

    pressure_loss = pressure_loss_from_pipe(0.048692, 200.00, 0.018, 0.00)
    assert pressure_loss == approx(0.000, abs=0.001)

    pressure_loss = pressure_loss_from_pipe(0.048692, 200.00, 0.018, 1.75)
    assert pressure_loss == approx(-113.008, abs=0.001)

    pressure_loss = pressure_loss_from_pipe(0.048692, 200.00, 0.018, 1.65)
    assert pressure_loss == approx(-100.462, abs=0.001)

    pressure_loss = pressure_loss_from_pipe(0.286870, 1000.00, 0.013, 1.65)
    assert pressure_loss == approx(-61.576, abs=0.001)

    pressure_loss = pressure_loss_from_pipe(0.286870, 1800.75, 0.013, 1.65)
    assert pressure_loss == approx(-110.884, abs=0.001)


def test_pressure_loss_from_fittings():
    loss_from_fittings = pressure_loss_from_fittings(0.00, 3)
    assert loss_from_fittings == approx(0.000, abs=0.001)

    loss_from_fittings = pressure_loss_from_fittings(1.65, 0)
    assert loss_from_fittings == approx(0.000, abs=0.001)

    loss_from_fittings = pressure_loss_from_fittings(1.65, 2)
    assert loss_from_fittings == approx(-0.109, abs=0.001)

    loss_from_fittings = pressure_loss_from_fittings(1.75, 2)
    assert loss_from_fittings == approx(-0.122, abs=0.001)

    loss_from_fittings = pressure_loss_from_fittings(1.75, 5)
    assert loss_from_fittings == approx(-0.306, abs=0.001)


def test_reynolds_number():
    number = reynolds_number(0.048692, 0.00)
    assert number == approx(0, abs=1)

    number = reynolds_number(0.048692, 1.65)
    assert number == approx(80069, abs=1)

    number = reynolds_number(0.048692, 1.75)
    assert number == approx(84922, abs=1)

    number = reynolds_number(0.286870, 1.65)
    assert number == approx(471729, abs=1)

    number = reynolds_number(0.286870, 1.75)
    assert number == approx(500318, abs=1)


def test_pressure_loss_from_pipe_reduction():
    test_pressure = pressure_loss_from_pipe_reduction(0.28687, 0.00, 1, 0.048692)
    assert test_pressure == approx(0.000, abs=0.001)

    test_pressure = pressure_loss_from_pipe_reduction(0.28687, 1.65, 471729, 0.048692)
    assert test_pressure == approx(-163.744, abs=0.001)

    test_pressure = pressure_loss_from_pipe_reduction(0.28687, 1.75, 500318, 0.048692)
    assert test_pressure == approx(-184.182, abs=0.001)

def test_kpa_to_psi():
    kpa = kpa_to_psi(45.30)
    assert kpa == approx(6.57, abs=0.01)

    kpa = kpa_to_psi(67.24)
    assert kpa == approx(9.75, abs=0.01)

    kpa = kpa_to_psi(120.56)
    assert kpa == approx(17.49, abs=0.01)

    kpa = kpa_to_psi(158.7)
    assert kpa == approx(23.02, abs=0.01)




# Call the main function that is part of pytest so that the
# computer will execute the test functions in this file.
pytest.main(["-v", "--tb=line", "-rN", __file__])