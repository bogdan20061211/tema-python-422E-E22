from employee import Employee
from problema1 import Manager


def test_creare_manager():
    nr_initial = Manager.mgr_count
    m = Manager("Test Popescu", 7000, {"Task1": "New"}, "Dev", "E22_Zaharia_Bodringa")
    assert Manager.mgr_count == nr_initial + 1
    assert m.position == "Dev"
    assert m.department == "E22_Zaharia_Bodringa"


def test_display_nume(capsys):
    m = Manager("Zaharia Bogdan Gabriel", 8500, {"Task1": "New"}, "QA", "E22_Zaharia_Bodringa")
    m.display_employee()
    iesire = capsys.readouterr().out
    assert "Zaharia Bogdan Gabriel" in iesire
    assert "8500" not in iesire
