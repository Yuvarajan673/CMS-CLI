from helpers.input_helper import *

class AttendanceManager:
    def __init__(self, database):
        self.database = database
    
    
    def add_attendance(self):
        student_id = self.database.is_exist(prompt="Enter Student ID", table_name="students", required=True)
        if student_id is None:
            return
        date = input_str(prompt="Enter Date (DD-MM-YYYY)",required=True)
        if date is None:
            return
        att_status = input_status(prompt="Enter Attendance Status (Present/Absent)", status_list=['present', 'absent'])
        if att_status is None:
            return
        status = input_status(prompt="Enter Status (Active/Inactive/Deprecated)", status_list=['active', 'inactive', 'deprecated'])
        if status is None:
            return
        attendance = {
            "student_id": student_id,
            "date": date,
            "att_status": att_status,
            "status": status
        }
        self.database.add("attendances", attendance)

    
    def view_attendances(self):
        self.database.get_all("attendances")
    
    
    def edit_attendance(self):
        id = self.database.is_exist(prompt="Enter Attendance ID", table_name="attendances", required=True)
        
        if id is None:
            return
        
        key, value = get_key_and_value(self.database, "attendances")
        if key and value:      
            self.database.edit("attendances", id, key, value)

    
    def delete_attendance(self):
        try:
            id = int(input("Enter Attendance ID: "))
            self.database.delete("attendances", id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def view_attendance_by_id(self):
        try:
            id = int(input("Enter Attendance ID: "))
            self.database.get_by_id("attendances", id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def menu(self):
        while True:
            print(f"""\n\033[36m{" Attendance Management ":=^40}\033[0m\n1. Add Attendance\n2. View Attendance\n3. Edit Attendance\n4. Delete Attendance\n5. View Attendance By Id\n6. Search Attendance\n7. Back""")
            try:
                ch = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid Input")
                continue
            match ch:
                case 1:
                    self.add_attendance()
                case 2:
                    self.view_attendances()
                case 3:
                    self.edit_attendance()
                case 4:
                    self.delete_attendance()
                case 5:
                    self.view_attendance_by_id()
                case 6:
                    self.search_attendance()
                case 7:
                    break
                case _:
                    print("Invalid Choice")