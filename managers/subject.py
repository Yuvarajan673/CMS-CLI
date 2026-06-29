from helpers.input_helper import *

class SubjectManager:
    def __init__(self, database):
        self.database = database
    
    
    def add_subject(self):
        name = input_str(prompt="Enter Subject Name", required=True)
        if name is None:
            return
        semester_id = self.database.is_exist(prompt="Enter Semester ID", table_name="semesters", required=True)
        if semester_id is None:
            return
        staff_id = self.database.is_exist(prompt="Enter Staff ID", table_name="staffs")
        if staff_id is None:
            return
        credits = input_int(prompt="Enter Credits")
        if credits is None:
            return
        status = input_status(prompt="Enter Status (Active/Inactive/Deprecated)", status_list=['active', 'inactive', 'deprecated'])
        if status is None:
            return
        subject = {
            "name": name,
            "semester_id": semester_id,
            "staff_id": staff_id,
            "credits": credits,
            "status": status
        }
        self.database.add("subjects", subject)
    
    
    def view_subjects(self):
        self.database.get_all("subjects")
    
    
    def edit_subject(self):
        id = self.database.is_exist(prompt="Enter Subject ID", table_name="subjects", required=True)

        if id is None:
            return

        key, value = get_key_and_value(self.database, "subjects")
        if key and value:      
            self.database.edit("subjects", id, key, value)


    def delete_subject(self):
        try:
            id = int(input("Enter Subject ID: "))
            self.database.delete('subjects', id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def view_subject_by_id(self):
        try:
            id = int(input("Enter Subject ID: "))
            self.database.get_by_id('subjects', id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def search_subject(self):
        try:
            name = input("Enter Subject Name: ")
            self.database.search('subjects', name)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def menu(self):
        while True:
            print(f"""\n\033[36m{" Subject Management ":=^40}\033[0m\n1. Add Subject\n2. View Subjects\n3. Edit Subject\n4. Delete Subject\n5. View Subject By Id\n6. Search Subject\n7. Back""")
            try:
                ch = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid Input")
                continue
            match ch:
                case 1:
                    self.add_subject()
                case 2:
                    self.view_subjects()
                case 3:
                    self.edit_subject()
                case 4:
                    self.delete_subject()
                case 5:
                    self.view_subject_by_id()
                case 6:
                    self.search_subject()
                case 7:
                    break
                case _:
                    print("Invalid Choice")