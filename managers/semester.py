from helpers.input_helper import *

class SemesterManager:
    def __init__(self, database):
        self.database = database


    def add_semester(self):
        name = input_str(prompt="Enter Semester Name", required=True)
        if name is None:
            return
        batch_id = self.database.is_exist(prompt="Enter Batch ID", table_name="batches", required=True)
        if batch_id is None:
            return
        st_date = input_str(prompt="Enter Start Date (DD/MM/YYYY)")
        if st_date is None:
            return
        ed_date = input_str(prompt="Enter End Date (DD/MM/YYYY)")
        if ed_date is None:
            return
        status = input_status(prompt="Enter Status (Active/Inactive/Deprecated)", status_list=['active', 'inactive', 'deprecated'])
        if status is None:
            return
        semester = {
            "name": name,
            "batch_id": batch_id,
            "st_date": st_date,
            "ed_date": ed_date,
            "status": status
        }
        self.database.add('semesters', semester)
    
    
    def view_semesters(self):
        self.database.get_all("semesters")
    
    
    def edit_semester(self):
        id = self.database.is_exist(prompt="Enter Semester ID", table_name="semesters", required=True)

        if id is None:
            return
        
        key, value = get_key_and_value(self.database, "semesters")
        if key and value:      
            self.database.edit("semesters", id, key, value)
        
    
    def delete_semester(self):
        try:
            id = int(input("Enter Semester ID: "))
            self.database.delete('semesters', id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def view_semester_by_id(self):
        try:
            id = int(input("Enter Semester ID: "))
            self.database.get_by_id('semesters', id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def search_semester(self):
        try:
            name = input("Enter Semester Name: ")
            self.database.search('semesters', name)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def menu(self): 
        while True:
            print(f"""\n\033[36m{" Semester Management ":=^40}\033[0m\n1. Add Semester\n2. View Semesters\n3. Edit Semester\n4. Delete Semester\n5. View Semester By Id\n6. Search Semester\n7. Back""")
            try:
                ch = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid Input")
                continue
            match ch:
                case 1:
                    self.add_semester()
                case 2:
                    self.view_semesters()
                case 3:
                    self.edit_semester()
                case 4:
                    self.delete_semester()
                case 5:
                    self.view_semester_by_id()
                case 6:
                    self.search_semester()
                case 7:
                    break
                case _:
                    print("Invalid Choice")