class Details:
    def getName(self):
        self.name = input("Enter name: ")

    def getAge(self):
        self.age = input("Enter age: ")

class Employee(Details):
    def getEmployeeDetails(self):
        self.getName()
        self.getAge()
        self.employee_id = input("Enter Employee ID: ")
        self.department = input("Enter Department: ")

    def display(self):
        print(self.name, self.age, self.employee_id, self.department)

class Patient(Details):
    def getPatientDetails(self):
        self.getName()
        self.getAge()
        self.patient_id = input("Enter Patient ID: ")
        self.disease = input("Enter Disease: ")

    def display(self):
        print(self.name, self.age, self.patient_id, self.disease)

e = Employee()
print("Employee Details")
e.getEmployeeDetails()
e.display()

p = Patient()
print("Patient Details")
p.getPatientDetails()
p.display()
