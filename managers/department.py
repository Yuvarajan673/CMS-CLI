from helpers.input_helper import *

class DepartmentManager:
    def __init__(self, database):
        self.database = database

    
    def add_department(self): 
        name = input_str(prompt="Enter Department Name", required=True)
        if name is None:
            return
        hod = input_str(prompt="Enter HOD Name", required=True)
        if hod is None:
            return
        status = input_status(prompt="Enter Status (Active/Inactive/Deprecated)", status_list=['active', 'inactive', 'deprecated'])
        if status is None:
            return
 

        department = {
            "name": name,
            "hod": hod,
            "status": status
        }
        self.database.add("departments", department)


    def view_departments(self):
        self.database.get_all("departments")


    def edit_department(self):
        id = self.database.is_exist(prompt="Enter Department ID", table_name="departments",required=True) 

        if id is None:
            return

        key, value = get_key_and_value(self.database, "departments")
        if key and value:
            self.database.edit("departments", id, key, value)
    
                
    def delete_department(self):
        id = self.database.is_exist(prompt="Enter Department ID", table_name="departments", required=True)

        if id is None:
            return

        self.database.delete("departments", id)



    def view_department_by_id(self):
        try:
            id = int(input("Enter Department Id: "))
            self.database.get_by_id("departments", id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")


    def search_department(self):
        try:
            name = input("Enter department name: ")
            self.database.search("departments", name)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")


    def menu(self):
        while True:
            print(f"""\n\033[36m{" Department Management ":=^40}\033[0m\n1. Add Department\n2. View Departments\n3. Edit Department\n4. Delete Department\n5. View Department By Id\n6. Search Department\n7. Back""")
            try:
                ch = int(input("\nEnter your choice: "))
            except ValueError:
                print("\n\033[31mInvalid Input.\033[0m")
                continue
            match ch:
                case 1:
                    self.add_department()
                case 2:
                    self.view_departments()
                case 3:
                    self.edit_department()
                case 4:
                    self.delete_department()
                case 5:
                    self.view_department_by_id()
                case 6:
                    self.search_department()
                case 7:
                    break
                case _:
                    print("\n\033[31mInvalid Choice.\033[0m")