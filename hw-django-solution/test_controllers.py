from typing import Optional

import pytest

from controllers import operation


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (1, 2, 3),
        (5, -4, 1),
        (7, 8, 15),
        (None, 1, None),
        (1, None, None),
        (None, None, None),
    ],
)
def test_operation(a: Optional[int], b: Optional[int], expected: Optional[int]) -> None:
    received = operation(a, b)
    assert received == expected
