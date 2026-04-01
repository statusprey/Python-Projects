class Employee:
  def __init__(self, firstname, lastname):
    self.firstname = firstname
    self.lastname = lastname
    self.fullname = firstname + " " + lastname
    self.email = firstname + "." + lastname + "@company.com"
emp_1 = Employee("John", "Smith")
emp_2 = Employee("Vedant", "Doshi")
print(emp_1.fullname)
print(emp_1.email)
print(emp_1.firstname)
print(emp_2.fullname)
print(emp_2.lastname)
print(emp_2.email)
