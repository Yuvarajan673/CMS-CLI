from helpers.input_helper import *

class ExamManager:
    def __init__(self, database):
        self.database = database
    
    
    def add_exam(self):
        name = input_str(prompt="Enter Exam Name", required=True)
        if name is None:
            return
        subject_id = self.database.is_exist(prompt="Enter Subject ID", table_name="subjects", required=True)
        if subject_id is None:
            return
        date = input_str(prompt="Enter Exam Date (DD-MM-YYYY)", required=True)
        if date is None:
            return
        tot_marks = input_int(prompt="Enter Total Marks")
        if tot_marks is None:
            return
        duration = input_int(prompt="Enter Exam Duration")
        if duration is None:
            return
        status = input_status(prompt="Enter Status (Active/Inactive/Deprecated)", status_list=['active', 'inactive', 'deprecated'])
        if status is None:
            return
        exam = {
            "name": name,
            "subject_id": subject_id,
            "tot_marks": tot_marks,
            "duration": duration,
            "date": date,
            "status": status
        }
        self.database.add("exams", exam)    
            
    
    
    def view_exams(self):
        self.database.get_all("exams")
    
    
    def edit_exam(self):
        id = self.database.is_exist(prompt="Enter Exam ID", table_name="exams", required=True)
        
        if id is None:
            return

        key, value = get_key_and_value(self.database, "exams")
        if key and value:      
            self.database.edit("exams", id, key, value)


    
    
    def delete_exam(self):        
        try:
            id = int(input("Enter Exam ID: "))
            self.database.delete("exams", id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def view_exam_by_id(self):
        try:
            id = int(input("Enter Exam ID: "))
            self.database.get_by_id("exams", id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def search_exam(self):
        try:
            name = input("Enter Exam Name: ")
            self.database.search("exams", name)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def menu(self):
        while True:
            print(f"""\n\033[36m{" Exam Management ":=^40}\033[0m\n1. Add Exam\n2. View Exams\n3. Edit Exam\n4. Delete Exam\n5. View Exam By Id\n6. Search Exam\n7. Back""")
            try:
                ch = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid Input")
                continue
            match ch:
                case 1:
                    self.add_exam()
                case 2:
                    self.view_exams()
                case 3:
                    self.edit_exam()
                case 4:
                    self.delete_exam()
                case 5:
                    self.view_exam_by_id()
                case 6:
                    self.search_exam()
                case 7:
                    break
                case _:
                    print("Invalid Choice")