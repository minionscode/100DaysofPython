def add(a, b):
    return a + b

# def test_add():
#     assert add(2, 3) == 5

# def test_add_mixed():
#     assert add(-1, 1) == 0

# def test_add_negative():
#     assert add(-1, -1) == -2

# import pytest

# @pytest.fixture
# def sample_data():
#     return [1, 2, 3, 4, 5]

# def test_length(sample_data):
#     assert len(sample_data) == 5

# def test_sum(sample_data):
#     assert sum(sample_data) == 15

# import pytest 

# @pytest.mark.parametrize("a, b, result", [(2, 3, 5),
#     (1, 1, 2),
#     (0, 5, 5),
#     (-1, 1, 0),
#     (10, -5, 5)
# ])

# def test_add(a, b, result):
#     assert add(a, b) == result

import pytest
def divide(a, b):
    return a / b

def test_divide_zero():
    with pytest.raises(ZeroDivisionError):
        divide(5, 0)

test_divide_zero()
ṣṣ