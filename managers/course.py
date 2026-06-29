from helpers.input_helper import *

class CourseManager:
    def __init__(self, database):
        self.database = database


    def add_course(self): 
        name = input_str(prompt="Enter Course Name", required=True)
        if name is None:
            return
        department_id = self.database.is_exist(prompt="Enter Department ID", table_name="departments" ,required=True)
        if department_id is None:
            return
        duration = input_int(prompt="Enter Course Duration in Years")
        if duration is None:
            return
        tot_semester = input_int(prompt="Enter Total Semester")
        if tot_semester is None:
            return
        course_type = input_status(prompt="Enter Course Type (UG/PG)", status_list=['ug', 'pg'])
        if course_type is None:
            return
        status = input_status(prompt="Enter Status (Active/Inactive/Deprecated)", status_list=['active', 'inactive', 'deprecated'])
        if status is None:
            return
        
        course = {
            "name": name,
            "department_id": department_id,
            "duration": duration,
            "tot_semester": tot_semester,
            "course_type": course_type,
            "status": status
        }
        self.database.add("courses", course)


    def view_courses(self):
        self.database.get_all("courses")


    def edit_course(self):
        id = self.database.is_exist(prompt="Enter Course ID", table_name="courses", required=True)

        if id is None:
            return

        key, value = get_key_and_value(self.database, "courses")
        if key and value:         
            self.database.edit("courses", id, key, value)


    def delete_course(self):
        try:
            id = int(input("Enter Course ID: "))
            self.database.delete("courses", id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")


    def view_course_by_id(self):
        try:
            id = int(input("Enter Course ID: "))
            self.database.get_by_id("courses", id)    
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")


    def search_course(self):
        try:
            name = input("Enter course name: ")
            self.database.search("courses", name)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")


    def menu(self):
        while True:
            print(f"""\n\033[36m{" Course Management ":=^40}\033[0m\n1. Add Course\n2. View Courses\n3. Edit Course\n4. Delete Course\n5. View Course By Id\n6. Search Course\n7. Back\n""")
            try:
                ch = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid Input")
                continue
            match ch:
                case 1:
                    self.add_course()
                case 2:
                    self.view_courses()
                case 3:
                    self.edit_course()
                case 4:
                    self.delete_course()
                case 5:
                    self.view_course_by_id()
                case 6:
                    self.search_course()
                case 7:
                    break
                case _:
                    print("Invalid Choice")