from helpers.input_helper import input_int

class Database:
    def __init__(self):
        self.data = {
            "departments": {
                "id_counter": 1,
                "fields": ["id", "name", "hod", "status"],
                "records": {}
            },
            "courses": {
                "id_counter": 1,
                "fields": ["id", "name", "department_id", "duration", "tot_semester", "course_type", "status"],
                "records": {}
            },
            "batches": {
                "id_counter": 1,
                "fields": ["id", "name", "course_id", "st_year", "ed_year", "status"],
                "records": {}
            },
            "semesters": {
                "id_counter": 1,
                "fields": ["id", "name", "batch_id", "st_date", "ed_date", "status"],
                "records": {}
            },
            "subjects": {
                "id_counter": 1,        
                "fields": ["id", "name", "semester_id", "staff_id", "credits", "status"],
                "records": {}
            },
            "syllabuses": {
                "id_counter": 1,
                "fields": ["id", "name", "subject_id", "status"],
                "records": {}
            },
            "units": {
                "id_counter": 1,
                "fields": ["id", "name", "syllabus_id", "status"],
                "records": {}
            },
            "topics": {
                "id_counter": 1,
                "fields": ["id", "name", "unit_id", "status"],
                "records": {}
            },
            "staffs": {
                "id_counter": 1,
                "fields": ["id", "name", "department_id", "designation", "salary", "status"],
                "records": {}
            },
            "students": {
                "id_counter": 1,
                "fields": ["id", "name", "age", "gender", "email", "batch_id", "status"],
                "records": {}
            },
            "attendances": {
                "id_counter": 1,
                "fields": ["id", "student_id", "date", "att_status", "status"],
                "records": {}
            },
            "exams": {
                "id_counter": 1,
                "fields": ["id", "name", "subject_id", "duration", "date", "status"],
                "records": {}
            },
            "marks": {
                "id_counter": 1,
                "fields": ["id", "student_id", "exam_id", "score", "status"],
                "records": {}
            },
            "classrooms": {
                "id_counter": 1,
                "fields": ["id", "name", "room_no", "capacity", "floor", "block", "status"],
                "records": {}
            }
        }


    # Add data to the table
    def add(self, table, value):
        if table in self.data:
            if value['status'] in ["active", "inactive", "deprecated"]:
                id = self.data[table]["id_counter"]
                self.data[table]["records"][id] = value
                self.data[table]["id_counter"] += 1
                print(f"\n\033[32mRecord Added to {table.capitalize()} Table.\033[0m")
            else:
                print(f"\n\033[31mInvalid Status {value['status']}.\033[0m")
        else:
            print(f"\n\033[33m{table.capitalize()} table not found.\033[0m")
    

    #Get all records from the table
    def get_all(self, table):
        if table in self.data:
            if self.data[table]["records"]:
                for f in self.data[table]["fields"]:
                    print(f"{f.capitalize():<20}", end="")
                print("\n" + "-" * 20 * len(self.data[table]["fields"]))
                for k in self.data[table]['records'].keys():
                    print(f"{k:<20}", end="")
                    for v in self.data[table]['records'][k].values():
                            if not v:
                                v = "-"
                            print(f"{v:<20}", end="")
                    print()
            else:
                print(f"\n\033[33mNo {table} found.\033[0m")
        else:
            print(f"\n\033[33m{table.capitalize()} table not found.\033[0m")


    # Edit a record in the table
    def edit(self, table, id, key, value):
        if table in self.data:
            if id in self.data[table]['records']:
                self.data[table]['records'][id][key] = value
                print(f"\n\033[32m{table[:len(table)-1].capitalize()} {key.capitalize()} updated.\033[0m")
            else:
                print(f"\n\033[33m{table[:len(table)-1].capitalize()} with id {id} not found.\033[0m")
        else:
            print(f"\n\033[33m{table.capitalize()} table not found.\033[0m")


    # Delete a record from the table
    def delete(self, table, id):
        if table in self.data:
            if id in self.data[table]['records']:
                self.data[table]['records'][id]['status'] = "deprecated" 
                print(f"\n\033[32m{table[:len(table)-1].capitalize()} with id {id} deleted.\033[0m")
            else:
                print(f"\n\033[33m{table[:len(table)-1].capitalize()} with id {id} not found.\033[0m")
        else:
            print(f"\n\033[33m{table.capitalize()} table not found.\033[0m")


    # Get a record by id
    def get_by_id(self, table, id):
        if table in self.data:
            if id in self.data[table]['records']:
                record = self.data[table]['records'][id]
                name = table[:len(table)-1].capitalize()
                print(f"\n'{table[:len(table)-1]}")
                for k,v in record.items():
                    print(f"{name} {k}: {v}")
            else:
                print(f"\n\033[33m{table[:len(table)].capitalize()} with {id} not found.\033[0m")
        else:
            print(f"\n\033[33m{table.capitalize()} table not found.\033[0m")

    
    #Search record from table
    def search(self, table, name):
        if table in self.data:
            table_name = table[:len(table)-1]
            for k,v in self.data[table]['records'].items():
                if v['name'] == name:
                    print(f"\n{" Department Details ":=^40}")
                    for k1, v1 in self.data[table]['records'][k].items():
                        print(f"{table_name} {k1}: {v1}")
                    break
            else:
                print(f"\n\033[33mNo {table} found.\033[0m")
        else:
            print(f"\n\033[0m{table.capitalize()} table not found.\033[0m")


    #Get field of tables
    def get_field(self, table):
        if table in self.data:
            while True:
                print(f"{' ' + table.capitalize() + ' Fields ':=^40}")
                for i, f in enumerate(self.data[table]['fields'], start=0):
                    if i == 0:
                        continue
                    else:
                        print(f"{i}. {f.capitalize()}")
                print(f"{len(self.data[table]['fields'])}. Back")
                try:
                    ch = int(input("Enter your choice: "))
                except ValueError:
                    print("\n\033[31mInvalid Input\033[0m")
                    continue  
                if ch == len(self.data[table]['fields']):
                    break
                for i in range(len(self.data[table]['fields'])):
                    if i+1 == ch:
                        return self.data[table]['fields'][ch]
                else:
                    print("\n\033[31mInvalid Choice\033[0m")
        else:
            print(f"\n\033[33m{table.capitalize()} table not found.\033[0m")



    def is_exist(self, prompt: str, table_name: str, required: bool = False):
        while True:
            id = input_int(prompt=prompt, required=required)

            if id is None:
                return
            
            if id is False:
                return False
            
            if id not in self.data[table_name]['records']:
                print(f"\033[31m{table_name[:len(table_name)-1].capitalize()} Not Created With ID {id}.\033[0m")
                continue
            
            return id