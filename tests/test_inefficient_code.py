
from src.inefficient_code import sum_numbers, find_duplicates, build_message


def test_sum_numbers():
    assert sum_numbers([1, 2, 3, 4]) == 10


def test_find_duplicates():
    assert find_duplicates([1, 2, 2, 3, 3, 3]) == [2, 3]


def test_build_message():
    assert build_message("Hi") == " ".join(["Hi"] * 100)
