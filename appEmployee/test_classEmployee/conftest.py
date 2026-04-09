import pytest

from appEmployee.classes.ClassEmployee import Employee


@pytest.fixture
def employee_class():
    Employee.get_employee_list().clear()
    return Employee


@pytest.fixture
def employee_object():
    Employee.get_employee_list().clear()
    return Employee('test', 'testov', 'test_phone')
