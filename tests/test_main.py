import pytest
from src.main import process_data

def test_process_data_with_none():
    assert process_data(None) is None

def test_process_data_with_integer():
    assert process_data(42) == 42

def test_process_data_with_string():
    assert process_data("hello") == "hello"

def test_process_data_with_list():
    assert process_data([1, 2, 3]) == [1, 2, 3]

def test_process_data_with_dictionary():
    assert process_data({"key": "value"}) == {"key": "value"}

def test_process_data_with_boolean():
    assert process_data(True) is True
