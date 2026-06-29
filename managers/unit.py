from helpers.input_helper import *

class UnitManager:
    def __init__(self, database):
        self.database = database
    
    
    def add_unit(self):
        name = input_str(prompt="Enter Unit Name", required=True)
        if name is None:
            return
        syllabus_id = self.database.is_exist(prompt="Enter Syllabus ID", table_name="syllabuses", required=True)
        if syllabus_id is None:
            return
        status = input_status(prompt="Enter Status (Active/Inactive/Deprecated)", status_list=['active', 'inactive', 'deprecated'])
        if status is None:
            return
        unit = {
            "name": name,
            "syllabus_id": syllabus_id,
            "status": status
        }
        self.database.add("units", unit)
    
    
    def view_units(self):
        self.database.get_all("units")
    
    
    def edit_unit(self):
        id = self.database.is_exist(prompt="Enter Unit ID", table_name="units", required=True)

        if id is None:
            return
        
        key, value = get_key_and_value(self.database, "units")
        if key and value:   
            self.database.edit("units", id, key, value)
                
    
    
    def delete_unit(self):
        try:
            id = int(input("Enter Unit ID: "))
            self.database.delete('units', id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def view_unit_by_id(self):
        try:
            id = int(input("Enter Unit ID: "))
            self.database.get_by_id('units', id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def search_unit(self):
        try:
            name = input("Enter Unit Name: ")
            self.database.search('units', name)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    def menu(self):
        while True:
            print(f"""\n\033[36m{" Unit Management ":=^40}\033[0m\n1. Add Unit\n2. View Units\n3. Edit Unit\n4. Delete Unit\n5. View Unit By Id\n6. Search Unit\n7. Back""")
            try:
                ch = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid Input")
                continue
            match ch:
                case 1:
                    self.add_unit()
                case 2:
                    self.view_units()
                case 3:
                    self.edit_unit()
                case 4:
                    self.delete_unit()
                case 5:
                    self.view_unit_by_id()
                case 6:
                    self.search_unit()
                case 7:
                    break
                case _:
                    print("Invalid Choice")