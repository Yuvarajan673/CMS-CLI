from helpers.input_helper import *

class ClassroomManager:
    def __init__(self, database):
        self.database = database
    
    
    def add_classroom(self):
        name = input_str(prompt="Enter Classroom Name", required=True)
        if name is None:
            return
        room_no = input_int(prompt="Enter Room Number", required=True)
        if room_no is None:
            return
        capacity = input_int(prompt="Enter Capacity")
        if capacity is None:
            return
        floor = input_int(prompt="Enter Floor Number")
        if floor is None:
            return      
        block = input_str(prompt="Enter Block")
        if block is None:
            return  
        status = input_status("Enter Status (Active/Inactive/Deprecated)", status_list=['active', 'inactive', 'deprecated'])
        if status is None:
            return
        classroom = {
            "name": name,
            "room_no": room_no,
            "capacity": capacity,
            "floor": floor,
            "block": block,
            "status": status
        }
        self.database.add("classrooms", classroom)
    
    
    def view_classrooms(self):
        self.database.get_all("classrooms") 
    
    
    def edit_classroom(self):
        id = self.database.is_exist(prompt="Enter Classroom ID", table_name="classrooms", required=True)
        if id is None:
            return
        key, value = get_key_and_value(self.database, "classrooms")
        if key and value:
            self.database.edit("classrooms", id, key, value)


    def delete_classroom(self):
        try:
            id = int(input("Enter Classroom ID: "))
            self.database.delete("classrooms", id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def view_classroom_by_id(self):
        try:
            id = int(input("Enter Classroom ID: "))
            self.database.get_by_id("classrooms", id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def search_classroom(self):
        try:
            name = input("Enter Classroom Name: ")
            self.database.search("classrooms", name)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")


    def menu(self):
        while True:
            print(f"""\n\033[36m{" Classroom Management ":=^40}\033[0m\n1. Add Classroom\n2. View Classrooms\n3. Edit Classroom\n4. Delete Classroom\n5. View Classroom By Id\n6. Search Classroom\n7. Back""")
            try:
                ch = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid Input")
                continue
            match ch:
                case 1:
                    self.add_classroom()
                case 2:
                    self.view_classrooms()
                case 3:
                    self.edit_classroom()
                case 4:
                    self.delete_classroom()
                case 5:
                    self.view_classroom_by_id()
                case 6:
                    self.search_classroom()
                case 7:
                    break
                case _:
                    print("Invalid Choice")