from mysql import connector
class EmployeeManager:
    def __init__(self):
        self.connection=connector.connect(
            host="localhost",
            user="root",
            password="Qwert@12345",
            database="emp_db"
        )
        self.cursor=self.connection.cursor()

    # Insert Employee
    def add_employee(self,**kwargs):
        try:
            name=input("Enter name:")
            age=int(input("Enter age:"))
            department=input("Enter department:")
            salary=int(input("Enter salary:"))
            query="insert into employees(name,age,department,salary)values(%s,%s,%s,%s)"
            values=[name,age,department,salary]
            self.cursor.execute(query,values)
            self.connection.commit()
            print("Employee added successfully..!")
        except Exception as e:
            print(e)
    # Display all employees
    def display_employees(self):
        try:
            query="select * from employees"
            self.cursor.execute(query)
            records=self.cursor.fetchall()
            if records:
                for i in records:
                    print(i)
            else:
                print("No employee added")
        except Exception as e:
            print(e)
    # Search for an employee
    def search_employee(self):
        try:
            employee_id=int(input("Enter employee ID:"))
            query="select * from employees where employee_id=%s"
            self.cursor.execute(query, (employee_id,))
            record=self.cursor.fetchone()
            if record:
                print(record)
            else:
                print("Employee not found..!")
        except Exception as e:
            print(e)
    #Update Salary
    def update_salary(self):
        try:
            employee_id=int(input("Enter employee id:"))
            salary=int(input("Enter new salary:"))
            query="update employees set salary=%s where employee_id=%s"
            values=(salary,employee_id)
            self.cursor.execute(query,values)
            self.connection.commit()
            print("Data updated successfully..!")
        except Exception as e:
            print(e)
    #Delete employee
    def delete_employee(self,id=None):
        try:
            if id!=None:
                query = "delete from employees where employee_id=%s"
                self.cursor.execute(query, (id,))
                self.connection.commit()
                print("Data deleted successfully..!")
            else:
                print("Employee not found..!")
        except Exception as e:
            print(e)
    #Display employees whose salary is greater than 50000
    def high_salary(self):
        try:
            query="select * from employees where salary>50000"
            self.cursor.execute(query)
            records=self.cursor.fetchall()
            for i in records:
                print(i)
        except Exception as e:
            print(e)
    #Count the number of employees in each department using GROUP BY and count()
    def dept_count(self):
        try:
            query="select department,count(*) from employees GROUP BY department"
            self.cursor.execute(query)
            records=self.cursor.fetchall()
            for i in records:
                print(i)
        except Exception as e:
            print(e)
    #display the employee with the second-highest distinct salary
    def second_highest_salary(self):
        try:
            query="""select * from employees where salary = (select max(salary) from employees
                    where salary < (select max(salary) from employees))"""
            self.cursor.execute(query)
            records=self.cursor.fetchall()
            if records:
                for i in records:
                    print(i)
            else:
                print("Second highest salary does not exist")

        except Exception as e:
            print(e)

obj=EmployeeManager()
while True:
        print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
        print("1. Add Employee")
        print("2. Display All Employees")
        print("3. Search Employee")
        print("4. Update Salary")
        print("5. Delete Employee")
        print("6. Salary Greater Than 50000")
        print("7. Department-wise Employee Count")
        print("8. Second Highest Salary")
        print("9. Exit")
        choice = int(input("Enter your choice: "))
        if choice==1:
            obj.add_employee()
        elif choice==2:
            obj.display_employees()
        elif choice==3:
            obj.search_employee()
        elif choice==4:
            obj.update_salary()
        elif choice==5:
            obj.delete_employee()
        elif choice==6:
            obj.high_salary()
        elif choice==7:
            obj.dept_count()
        elif choice==8:
            obj.second_highest_salary()
        elif choice==9:
            print("Exit")
            break
        else:
            print("Invalid choice")
obj.connection.close()


            
            



           