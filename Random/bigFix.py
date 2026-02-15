list = ["I have a task", "Second task"]

def deleteTask(list: list):
    task = input("Which task do you want to delete: ")
    for t in list:
        if t.lower() == task.lower():
            list.remove(t)
            print(f"{t} was removed successfully!")


def addTask(list: list):
    task = input("Which task do you want to add: ")
    list.append(task)
    print(f"{task} added!")

addTask(list)
deleteTask(list)