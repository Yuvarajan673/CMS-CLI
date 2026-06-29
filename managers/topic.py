from helpers.input_helper import *

class TopicManager:
    def __init__(self, database):
        self.database = database
    
    
    def add_topic(self):
        name = input_str(prompt="Enter Topic Name", required=True)
        if name is None:
            return
        unit_id = self.database.is_exist(prompt="Enter Unit ID", table_name="units", required=True)
        if unit_id is None:
            return
        status = input_status(prompt="Enter Status (Active/Inactive/Deprecated)", status_list=['active', 'inactive', 'deprecated'])
        if status is None:
            return
        topic = {
            "name": name,
            "unit_id": unit_id,
            "status": status
        }
        self.database.add("topics", topic)
    
    
    def view_topics(self):
        self.database.get_all("topics")
    
    
    def edit_topic(self):
        id = self.database.is_exist(prompt="Enter Topic ID", table_name="topics", required=True)

        if id is None:
            return

        key, value = get_key_and_value(self.database, "topics")
        if key and value:   
            self.database.edit("topics", id, key, value)
                
    
    
    def delete_topic(self):
        try:
            id = int(input("Enter Topic ID: "))
            self.database.delete('topics', id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def view_topic_by_id(self):
        try:
            id = int(input("Enter Topic ID: "))
            self.database.get_by_id('topics', id)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")   
    
    
    def search_topic(self):
        try:
            name = input("Enter Topic Name: ")
            self.database.search('topics', name)
        except ValueError:
            print(f"\n\033[31mInvalid Input.\033[0m")
    
    
    def menu(self):
        while True:
            print(f"""\n\033[36m{" Topic Management ":=^40}\033[0m\n1. Add Topic\n2. View Topics\n3. Edit Topic\n4. Delete Topic\n5. View Topic By Id\n6. Search Topic\n7. Back""")
            try:
                ch = int(input("Enter your choice: "))
            except ValueError:
                print("Invalid Input")
                continue
            match ch:
                case 1:
                    self.add_topic()
                case 2:
                    self.view_topics()
                case 3:
                    self.edit_topic()
                case 4:
                    self.delete_topic()
                case 5:
                    self.view_topic_by_id()
                case 6:
                    self.search_topic()
                case 7:
                    break
                case _:
                    print("Invalid Choice")