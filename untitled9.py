
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Person Details:")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")


class Employee(Person):
    def __init__(self, name="", age=0, employee_id="", salary=0.0):
        super().__init__(name, age)
        self.__employee_id = employee_id
        self.__salary = float(salary)

    def get_employee_id(self):
        return self.__employee_id

    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        self.__salary = float(salary)

    def display(self):
        print("Employee Details:")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Employee ID: {self.__employee_id}")
        print(f"Salary: ${self.__salary}")

    def __del__(self):
        pass


class Manager(Employee):
    def __init__(self, name, age, employee_id, salary, department):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    def display(self):
        print("Manager Details:")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Employee ID: {self.get_employee_id()}")
        print(f"Salary: ${self.get_salary()}")
        print(f"Department: {self.department}")


class Developer(Employee):
    def __init__(self, name, age, employee_id, salary, programming_language):
        super().__init__(name, age, employee_id, salary)
        self.programming_language = programming_language

    def display(self):
        print("Developer Details:")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Employee ID: {self.get_employee_id()}")
        print(f"Salary: ${self.get_salary()}")
        print(f"Programming Language: {self.programming_language}")


def show_menu():
    print("\nChoose an operation:")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Exit")


def main():
    print("--- Python OOP Project: Employee Management System ---")

    person = None
    employee = None
    manager = None
    developer = None

    first_run = True

    while True:
        if not first_run:
            print("\n--- Choose another operation ---")

        first_run = False
        show_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            name = input("\nEnter Name: ").strip()
            age = int(input("Enter Age: ").strip())

            person = Person(name, age)

            print(f"\nPerson created with name: {person.name} and age: {person.age}.")

        elif choice == "2":
            name = input("\nEnter Name: ").strip()
            age = int(input("Enter Age: ").strip())
            emp_id = input("Enter Employee ID: ").strip()
            salary = float(input("Enter Salary: ").strip())

            employee = Employee(name, age, emp_id, salary)

            print(
                f"\nEmployee created with name: {employee.name}, age: {employee.age}, "
                f"ID: {employee.get_employee_id()}, and salary: ${employee.get_salary()}."
            )

        elif choice == "3":
            name = input("\nEnter Name: ").strip()
            age = int(input("Enter Age: ").strip())
            emp_id = input("Enter Employee ID: ").strip()
            salary = float(input("Enter Salary: ").strip())
            department = input("Enter Department: ").strip()

            manager = Manager(name, age, emp_id, salary, department)

            print(
                f"\nManager created with name: {manager.name}, age: {manager.age}, "
                f"ID: {manager.get_employee_id()}, salary: ${manager.get_salary()}, "
                f"and department: {manager.department}."
            )

        elif choice == "4":
            print("\nChoose details to show:")
            print("1. Person")
            print("2. Employee")
            print("3. Manager")

            sub_choice = input("Enter your choice: ").strip()

            print()

            if sub_choice == "1":
                if person:
                    person.display()
                else:
                    print("No Person created yet.")

            elif sub_choice == "2":
                if employee:
                    employee.display()
                else:
                    print("No Employee created yet.")

            elif sub_choice == "3":
                if manager:
                    manager.display()
                else:
                    print("No Manager created yet.")

            else:
                print("Invalid choice.")

        elif choice == "5":
            _is_mgr_emp = issubclass(Manager, Employee)
            _is_dev_emp = issubclass(Developer, Employee)

            del person, employee, manager, developer

            print("\nExiting the system. All resources have been freed.\n")
            print("Goodbye!")

            break

        else:
            print("\nInvalid choice. Please enter 1-5.")


if __name__ == "__main__":
    main()



class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Employee(Person):

    def __init__(self, name, age, emp_id, salary):
        super().__init__(name, age)

        self.__emp_id = emp_id
        self.__salary = float(salary)

    def get_id(self):
        return self.__emp_id

    def get_salary(self):
        return self.__salary

    def set_id(self, emp_id):
        self.__emp_id = emp_id

    def set_salary(self, salary):
        self.__salary = float(salary)

    def display(self):
        super().display()

        print("Employee ID:", self.__emp_id)
        print("Salary:", self.__salary)


class Manager(Employee):

    def __init__(self, name, age, emp_id, salary, department):
        super().__init__(name, age, emp_id, salary)

        self.department = department

    def display(self):
        super().display()
        print("Department:", self.department)


class Developer(Employee):

    def __init__(self, name, age, emp_id, salary, language):
        super().__init__(name, age, emp_id, salary)

        self.language = language

    def display(self):
        super().display()
        print("Programming Language:", self.language)


def main():

    person = None
    employee = None
    manager = None

    while True:

        print("\nEmployee Management System")
        print("1. Create Person")
        print("2. Create Employee")
        print("3. Create Manager")
        print("4. Show Details")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))

            person = Person(name, age)

            print("Person created successfully")

        elif choice == "2":

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            emp_id = input("Enter Employee ID: ")
            salary = float(input("Enter Salary: "))

            employee = Employee(name, age, emp_id, salary)

            print("Employee created successfully")

        elif choice == "3":

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            emp_id = input("Enter Employee ID: ")
            salary = float(input("Enter Salary: "))
            department = input("Enter Department: ")

            manager = Manager(name, age, emp_id, salary, department)

            print("Manager created successfully")

        elif choice == "4":

            print("\n1. Person")
            print("2. Employee")
            print("3. Manager")

            sub_choice = input("Enter your choice: ")

            if sub_choice == "1":

                if person:
                    person.display()
                else:
                    print("Person not created yet")

            elif sub_choice == "2":

                if employee:
                    employee.display()
                else:
                    print("Employee not created yet")

            elif sub_choice == "3":

                if manager:
                    manager.display()
                else:
                    print("Manager not created yet")

            else:
                print("Invalid choice")

        elif choice == "5":

            print("Exiting program")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()



class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Employee(Person):

    def __init__(self, name, age, emp_id, salary):
        super().__init__(name, age)

        self.__emp_id = emp_id
        self.__salary = float(salary)

    def get_id(self):
        return self.__emp_id

    def get_salary(self):
        return self.__salary

    def set_id(self, emp_id):
        self.__emp_id = emp_id

    def set_salary(self, salary):
        self.__salary = float(salary)

    def display(self):
        super().display()
        print("Employee ID:", self.__emp_id)
        print("Salary:", self.__salary)


class Manager(Employee):

    def __init__(self, name, age, emp_id, salary, department):
        super().__init__(name, age, emp_id, salary)
        self.department = department

    def display(self):
        super().display()
        print("Department:", self.department)


class Developer(Employee):

    def __init__(self, name, age, emp_id, salary, language):
        super().__init__(name, age, emp_id, salary)
        self.language = language

    def display(self):
        super().display()
        print("Programming Language:", self.language)


def main():

    person = None
    employee = None
    manager = None

    while True:

        print("\nEmployee Management System")
        print("1. Create Person")
        print("2. Create Employee")
        print("3. Create Manager")
        print("4. Show Details")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))

            person = Person(name, age)

            print("Person created")

        elif choice == "2":

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            emp_id = input("Enter Employee ID: ")
            salary = float(input("Enter Salary: "))

            employee = Employee(name, age, emp_id, salary)

            print("Employee created")

        elif choice == "3":

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            emp_id = input("Enter Employee ID: ")
            salary = float(input("Enter Salary: "))
            department = input("Enter Department: ")

            manager = Manager(name, age, emp_id, salary, department)

            print("Manager created")

        elif choice == "4":

            print("1. Person")
            print("2. Employee")
            print("3. Manager")

            choice = input("Enter choice: ")

            if choice == "1":

                if person:
                    person.display()
                else:
                    print("No Person found")

            elif choice == "2":

                if employee:
                    employee.display()
                else:
                    print("No Employee found")

            elif choice == "3":

                if manager:
                    manager.display()
                else:
                    print("No Manager found")

            else:
                print("Wrong choice")

        elif choice == "5":

            print("Exit")
            break

        else:
            print("Wrong choice")


main()
