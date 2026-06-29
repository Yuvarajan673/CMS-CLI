from helpers.input_helper import *

class BatchManager:
    def __init__(self, database):
        self.database = database


    def add_batch(self):
        name = input_str(prompt="Enter Batch Name", required=True)
        if name is None:
            return
        course_id = self.database.is_exist(prompt="Enter Course ID", table_name="courses", required=True)
        if course_id is None:
            return
        st_year = input_int(prompt="Enter Start Year")
        if st_year is None:
            return
        ed_year = input_int(prompt="Enter End Year")
        if ed_year is None:
            return
        status = input_status(prompt="Enter Status (Active/Inactive/Deprecated)", status_list=['active', 'inactive', 'deprecated'])
        if status is None:
            return
        batch = {
            "name": name,
            "course_id": course_id,
            "st_year": st_year,
            "ed_year": ed_year,
            "status": status
        }
        self.database.add("batches", batch)
            

    def view_batches(self):
        self.database.get_all("batches")


    def edit_batch(self):
        id = self.database.is_exist(prompt="Enter Batch ID", table_name="batches", required=True)

        if id is None:
            return

        key, value = get_key_and_value(self.database, "batches")
        if key and value:         
            self.database.edit("batches", id, key, value)


    def delete_batch(self):
        try:
            id = int(input("Enter batch id: "))
            self.database.delete('batches', id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
            

    def view_batch_by_id(self):
        try:
            id = int(input("Enter batch id: "))
            self.database.get_by_id('batches', id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
        

    def search_batch(self):
        try:
            name = input("Enter batch name: ")
            self.database.search('batches', name)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")


    def menu(self):
        while True:
            print(f"""\n\033[36m{" Batch Management ":=^40}\033[0m\n1. Add Batch\n2. View Batches\n3. Edit Batch\n4. Delete Batch\n5. View Batch By Id\n6. Search Batch\n7. Back""")
            try:
                ch = int(input("\nEnter your choice: "))
            except ValueError:
                print("\nInvalid Input")
                continue
            match ch:
                case 1:
                    self.add_batch()
                case 2:
                    self.view_batches()
                case 3:
                    self.edit_batch()
                case 4:
                    self.delete_batch()
                case 5:
                    self.view_batch_by_id()
                case 6:
                    self.search_batch()
                case 7:
                    break
                case _:
                    print("\nInvalid Choice")
        