from database.database import Database
from managers.department import DepartmentManager
from managers.course import CourseManager
from managers.batch import BatchManager
from managers.semester import SemesterManager
from managers.subject import SubjectManager
from managers.syllabus import SyllabusManager
from managers.unit import UnitManager
from managers.topic import TopicManager
from managers.staff import StaffManager
from managers.student import StudentManager
from managers.attendance import AttendanceManager
from managers.exam import ExamManager
from managers.mark import MarkManager
from managers.classroom import ClassroomManager

class CMS:
    def __init__(self):
        self.database = Database()
        self.department_manager = DepartmentManager(self.database)
        self.course_manager = CourseManager(self.database)
        self.batch_manager = BatchManager(self.database)
        self.semester_manager = SemesterManager(self.database)
        self.subject_manager = SubjectManager(self.database)
        self.syllabus_manager = SyllabusManager(self.database)
        self.units_manager = UnitManager(self.database)
        self.topic_manager = TopicManager(self.database)
        self.staff_manager = StaffManager(self.database)
        self.student_manager = StudentManager(self.database)
        self.attendance_manager = AttendanceManager(self.database)
        self.exam_manager = ExamManager(self.database)
        self.mark_manager = MarkManager(self.database)
        self.classroom_manager = ClassroomManager(self.database)
    
    def run(self):
        while True:    
            print(f"""\n\033[36m{" Collage Management System ":=^40}\033[0m\n1. Department Management\n2. Course Management\n3. Batch Management\n4. Semester Management\n5. Subject Management\n6. Syllabus Management\n7. Unit Management\n8. Topic Management\n9. Staff Management\n10. Student Management\n11. Attendance Management\n12. Exam Management\n13. Mark Management\n14. Classroom Management\n15. Exit""")
            try:
                ch = int(input("\nEnter your choice: "))
            except ValueError:
                print("\n\033[31mInvalid Input.\033[0m")
                continue
            
            match ch:
                case 1:
                    self.department_manager.menu()
                case 2:
                    self.course_manager.menu()
                case 3:
                    self.batch_manager.menu()
                case 4:
                    self.semester_manager.menu()
                case 5:
                    self.subject_manager.menu()
                case 6:
                    self.syllabus_manager.menu()
                case 7:
                    self.units_manager.menu()
                case 8:
                    self.topic_manager.menu()
                case 9:
                    self.staff_manager.menu()
                case 10:
                    self.student_manager.menu()
                case 11:
                    self.attendance_manager.menu()  
                case 12:
                    self.exam_manager.menu()
                case 13:
                    self.mark_manager.menu()
                case 14:
                    self.classroom_manager.menu()
                case 15:
                    break
                case _:
                    print("\n\033[31mInvalid Choice.\033[0m")



app = CMS()
app.run()