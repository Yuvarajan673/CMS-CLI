from helpers.input_helper import *

class StudentManager:
    def __init__(self, database):
        self.database = database
    
    
    def add_student(self):
        name = input_str(prompt="Enter Student Name", required=True)
        if name is None:
            return
        age = input_int(prompt="Enter Age")
        if age is None:
            return
        gender = input_str(prompt="Enter Gender")
        if gender is None:
            return
        email = input_str(prompt="Enter Email")
        if email is None:
            return
        batch_id = self.database.is_exist(prompt="Enter Batch ID", table_name="batches", required=True)
        if batch_id is None:
            return
        status = input_status(prompt="Enter Status (Active/Inactive/Deprecated", status_list=['active', 'inactive', 'deprecated'])
        if status is None:
            return
        student = {
            "name": name,
            "age": age,
            "gender": gender,
            "email": email,
            "batch_id": batch_id,
            "status": status
        }
        self.database.add("students", student)

    
    
    def view_students(self):
        self.database.get_all("students")
    
    
    def edit_student(self):
        id = self.database.is_exist(prompt="Enter Student ID", table_name="students", required=True)  
        
        if id is None:
            return
        
        key, value = get_key_and_value(self.database, "students")
        if key and value:   
            self.database.edit("students", id, key, value)
                
    
    
    def delete_student(self):
        try:
            id = int(input("Enter Student ID: "))
            self.database.delete("students", id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def view_student_by_id(self):
        try:
            id = int(input("Enter Student Id: "))
            self.database.get_by_id("students", id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")


    def search_student(self):
        try:
            name = input("Enter student name: ")
            self.database.search("students", name)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")

    
    def menu(self):
        while True:
            print(f"""\n\033[36m{" Student Management ":=^40}\033[0m\n1. Add Student\n2. View Students\n3. Edit Student\n4. Delete Student\n5. View Student By Id\n6. Search Student\n7. Back""")
            try:
                ch = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid Input")
                continue
            match ch:
                case 1:
                    self.add_student()
                case 2:
                    self.view_students()
                case 3:
                    self.edit_student()
                case 4:
                    self.delete_student()
                case 5:
                    self.view_student_by_id()
                case 6:
                    self.search_student()
                case 7:
                    break
                case _:
                    print("Invalid Choice")