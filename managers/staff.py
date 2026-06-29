from helpers.input_helper import *

class StaffManager:
    def __init__(self, database):
        self.database = database
    
    
    def add_staff(self):
        name = input_str(prompt="Enter Staff Name", required=True)
        if name is None:
            return
        department_id = self.database.is_exist(prompt="Enter Department ID", table_name="departments", required=True)
        if department_id is None:
            return
        designation = input_str(prompt="Enter Designation")
        if designation is None:
            return
        salary = input_int(prompt="Enter Salary")
        if salary is None:
            return
        status = input_status(prompt="Enter Status (Active/Inactive/Deprecated", status_list=['active', 'inactive', 'deprecated'])
        if status is None:
            return
        staff = {
            "name": name,
            "department_id": department_id,
            "designation": designation,
            "salary": salary,
            "status": status
        }
        self.database.add("staffs", staff)


    def view_staffs(self): 
        self.database.get_all("staffs")


    def edit_staff(self):
        id = self.database.is_exist(prompt="Enter Staff ID", table_name="staffs", required=True)  
        
        if id is None:
            return

        key, value = get_key_and_value(self.database, "staffs")
        if key and value:   
            self.database.edit("staffs", id, key, value)



    def delete_staff(self):
        try:
            id = int(input("Enter Staff ID: "))
            self.database.delete("staffs", id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")


    def view_staff_by_id(self):
        try:
            id = int(input("Enter Staff Id: "))
            self.database.get_by_id("staffs", id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")


    def search_staff(self):
        try:
            name = input("Enter staff name: ")
            self.database.search("staffs", name)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")


    def menu(self):
        while True:
            print(f"""\n\033[36m{" Staff Management ":=^40}\033[0m\n1. Add Staff\n2. View Staffs\n3. Edit Staff\n4. Delete Staff\n5. View Staff By Id\n6. Search Staff\n7. Back""")
            try:
                ch = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid Input")
                continue
            match ch:
                case 1:
                    self.add_staff()
                case 2:
                    self.view_staffs()
                case 3:
                    self.edit_staff()
                case 4:
                    self.delete_staff()
                case 5:
                    self.view_staff_by_id()
                case 6:
                    self.search_staff()
                case 7:
                    break
                case _:
                    print("Invalid Choice")