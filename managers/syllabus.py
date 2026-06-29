from helpers.input_helper import *

class SyllabusManager:
    def __init__(self, database):
        self.database = database
    
    
    def add_syllabus(self):
            name = input("\033[31m*\033[0mEnter Syllabus Name: ").strip()
            if name is None:
                return
            subject_id = self.database.is_exist(prompt="Enter Subject ID", table_name="subjects", required=True)
            if subject_id is None:
                return
            status = input_status(prompt="Enter Status (Active/Inactive/Deprecated)", status_list=['active', 'inactive', 'deprecated'])
            if status is None:
                return
            syllabuses = {
                "name": name,
                "subject_id": subject_id,
                "status": status
            }
            self.database.add('syllabuses', syllabuses)
    
    
    def view_syllabuses(self):
        self.database.get_all('syllabuses')
    
    
    def edit_syllabus(self):
        id = self.database.exist(prompt="Enter Syllabus ID", table_name="syllabuses", required=True)

        if id is None:
            return

        key, value = get_key_and_value(self.database, "syllabuses")
        if key and value:      
            self.database.edit("syllabuses", id, key, value)

    
    
    def delete_syllabus(self):
        try:
            id = int(input("Enter Syllabus ID: "))
            self.database.delete('syllabuses', id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def view_syllabus_by_id(self):
        try:
            id = int(input("Enter Syllabus ID: "))
            self.database.get_by_id('syllabuses', id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def search_syllabus(self):
        try:
            name = input("Enter Syllabus Name: ")
            self.database.search('syllabuses', name)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def menu(self):
        while True:
            print(f"""\n\033[36m{" Syllabus Management ":=^40}\033[0m\n1. Add Syllabus\n2. View Syllabuses\n3. Edit Syllabus\n4. Delete Syllabus\n5. View Syllabus By Id\n6. Search Syllabus\n7. Back""")
            try:
                ch = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid Input")
                continue
            match ch:
                case 1:
                    self.add_syllabus()
                case 2:
                    self.view_syllabuses()
                case 3:
                    self.edit_syllabus()
                case 4:
                    self.delete_syllabus()
                case 5:
                    self.view_syllabus_by_id()
                case 6:
                    self.search_syllabus()
                case 7:
                    break
                case _:
                    print("Invalid Choice")