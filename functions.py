FILEPATH = "todos.txt"

def get_todos(filepath = FILEPATH):
    """Reads text file and returns the list of tasks"""
    with open(filepath, "r") as todos_file:
        todos_local = todos_file.readlines()
    return todos_local


def write_todos(todos_arg, filepath = FILEPATH):
    """writes the list of tasks to the file"""
    with open(filepath, "w") as todos_file:
        todos_file.writelines(todos_arg)


if __name__ == "__main__":
    print("Hello")
    print(get_todos())
