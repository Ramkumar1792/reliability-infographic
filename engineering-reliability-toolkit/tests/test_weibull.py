import numpy as np
import pytest
from src.reliability_analysis import weibull_reliability, weibull_hazard


def test_reliability_at_zero_is_one():
    assert weibull_reliability([0],2,100)[0] == pytest.approx(1.0)


def test_reliability_decreases_with_time():
    values=weibull_reliability([10,50,100],2,100)
    assert values[0] > values[1] > values[2]


def test_invalid_parameters_raise():
    with pytest.raises(ValueError):
        weibull_reliability([1],0,100)
    with pytest.raises(ValueError):
        weibull_hazard([-1],2,100)


def test_hazard_shape_two():
    assert weibull_hazard([100],2,100)[0] == pytest.approx(.02)
