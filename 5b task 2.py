class person:
    def __init__(self, name):
        self.name = name


class job:
    def __init__self(self, salary):
        self.salary = salary


class employee(person, job):
    def __init__(self, name, salary):
        person.__init__(self, name)
        job.__init__(self, salary)


    def details(self):
        print(self.name,"earns",self.salary)


emp = employee("srinivas",50000)
emp.details()


#multilevel: person ->employee -> manager
class person:
    def __init__(self, name):
        self.name = name


class employee(person):
    def show_role(self):
        print(self.name,"is an employee")


class manager(employee):
    def department(self, dept):
        print(self.name, "manager", dept, "department")


mgr = manager("srinivas")
mgr.show_role()
mgr.department("CSE")