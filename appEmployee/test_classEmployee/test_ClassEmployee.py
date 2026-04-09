def test_01_get_employee_list(employee_class, employee_object):
    assert len(employee_class.get_employee_list()) == 1


def test_02_name(employee_object):
    assert employee_object.name == 'test'


def test_03_surname(employee_object):
    assert employee_object.surname == 'testov'


def test_04_phone(employee_object):
    assert employee_object.phone == 'test_phone'


def test_05_surname_setter(employee_object):
    employee_object.surname = 'testov1'
    assert employee_object.surname == 'testov1'
    employee_object.surname = '   '
    assert employee_object.surname == 'testov1'
    employee_object.surname = 3
    assert employee_object.surname == 'testov1'


def test_06_obtain_salary(employee_object):
    assert employee_object.obtain_salary(50000) == 'Работник test testov, получил зарплату 50000'


def test_07_display_employees_data(employee_class):
    assert employee_class.display_employees_data() is False
    employee_class('test_cls', 'testov_cls', 'test_phone_cls')
    assert employee_class.display_employees_data() is True


def test_08_fire_employee(employee_class, employee_object):
    assert len(employee_class.get_employee_list()) == 1
    assert employee_class.fire_employee(employee_object) == 'Сотрудник: test testov был уволен'
    assert employee_class.fire_employee(employee_object) == 'Сотрудник: test testov не числится в организации'
    assert len(employee_class.get_employee_list()) == 0
    assert employee_class.fire_employee('test_str_obj') == 'А это точно сотрудник (Employee)??'
