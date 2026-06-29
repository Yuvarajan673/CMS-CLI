from helpers.input_helper import *

class MarkManager:
    def __init__(self, database):
        self.database = database
    
    
    def add_mark(self):
        student_id = self.database.is_exist(prompt="Enter Student ID", table_name="students",required=True)
        if student_id is None:
            return
        exam_id = self.database.is_exist(prompt="Enter Exam ID", table_name="exams", required=True)
        if exam_id is None:
            return
        score = input_int(prompt="Enter Score", required=True)
        if score is None:
            return
        status = input_status(prompt="Enter Status (Active/Inactive/Deprecated)", status_list=['active', 'inactive', 'deprecated'])
        if status is None:
            return
        mark_data = {
            "student_id": student_id,
            "exam_id": exam_id,
            "score": score,
            "status": status
        }
        self.database.add("marks", mark_data)
    
    
    def view_marks(self):
        self.database.get_all("marks")
    
    
    def edit_mark(self):
        id = self.database.is_exist(prompt="Enter Mark ID", table_name="marks", required=True)
        if id is None:
            return
        key, value = get_key_and_value(self.database, "marks")
        if key and value:      
            self.database.edit("marks", id, key, value)
    
    
    def delete_mark(self):
        try:
            id = int(input("Enter Mark ID: "))
            self.database.delete("marks", id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def view_mark_by_id(self):
        try:
            id = int(input("Enter Mark ID: "))
            self.database.get_by_id("marks", id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    


    def menu(self):
        while True:
            print(f"""\n\033[36m{" Mark Management ":=^40}\033[0m\n1. Add Mark\n2. View Marks\n3. Edit Mark\n4. Delete Mark\n5. View Mark By Id\n6. Search Mark\n7. Back""")
            try:
                ch = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid Input")
                continue
            match ch:
                case 1:
                    self.add_mark()
                case 2:
                    self.view_marks()
                case 3:
                    self.edit_mark()
                case 4:
                    self.delete_mark()
                case 5:
                    self.view_mark_by_id()
                case 6:
                    self.search_mark()
                case 7:
                    break
                case _:
                    print("Invalid Choice")