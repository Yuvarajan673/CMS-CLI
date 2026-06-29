def input_int(prompt: str, required: bool = False):
    if required:
        while True:
            int_val_input = input(f"\033[31m*\033[0m{prompt}: ")

            if not int_val_input:
                print("\033[33mThis Field Is Required.\033[0m")
                continue

            if int_val_input == "exit":
                return

            try:
                int_input = int(int_val_input)
            except ValueError:
                print("\033[31mInvalid Input.\033[0m")
                continue
            return int_input
    else:
        while True:
            int_val_input = input(f"{prompt}: ")

            if int_val_input == "exit":
                return

            try:
                int_val = int(int_val_input) if int_val_input else False
            except ValueError:
                print("\033[31mInvalid Input.\033[0m")
                continue
            return int_val

        


def input_str(prompt: str, required: bool = False):
    if required:
        while True:
            str_val = input(f"\033[31m*\033[0m{prompt}: ").strip().lower()

            if not str_val:
                print(f"\033[33mThis Field Is Required.\033[0m")
                continue
                
            if str_val == "exit":
                return

            return str_val
    else:
        str_val = input(f"{prompt}: ").strip().lower()

        if str_val == "exit":
            return

        if str_val:
            return str_val

        return False


def input_status(prompt: str, status_list: list):
    while True:
        status_val = input(f"\033[31m*\033[0m{prompt}: ").strip().lower()
        if not status_val:
            print(f"\033[33mThis Field Is Required.\033[0m")
            continue
            
        if status_val == "exit":
            return

        if status_val not in status_list:
            print(f"\033[31mInvalid Option.\033[0m")
            continue
        return status_val 


def get_key_and_value(database, table_name):
    while True:
        key = database.get_field(table_name)
        if key and "id" in key:
            value = database.is_exist(prompt=f"Enter New {key.capitalize()}", table_name=f"{key[:len(key)-3]}s", required=True)

            if value is None:
                continue

            return key, value
        elif key:
            value = input_str(prompt=f"Enter New {key.capitalize()}", required=True)

            if value is None:
                continue

            return key, value
        else:
            return None, None