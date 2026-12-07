from employee import Employee


class Manager(Employee):
    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        self.tasks = task
        self.position = position
        self.department = department
        Manager.mgr_count += 1

    # X = 13 (Bogdan Gabriel) -> 13 % 6 == 1 -> afiseaza doar numele
    def display_employee(self):
        print("Name : ", self.name)


# Y = 7 (Zaharia) -> Y/5 = 1 manager, Y/6 = 1 task
m1 = Manager(
    "Zaharia Bogdan Gabriel",
    8500,
    {"Setup baza de date": "In progress"},
    "Team Lead",
    "E22_Zaharia_Bodringa"
)

e1 = Employee("Alin", 5000)
e2 = Employee("Mihai", 5400)

m1.display_employee()
e1.display_employee()
e2.display_employee()

print("emp_count din Employee:", e1.emp_count)
print("emp_count din Manager:", m1.emp_count)
print("mgr_count:", Manager.mgr_count)
