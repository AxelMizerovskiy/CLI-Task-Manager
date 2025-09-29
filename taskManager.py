"""Task Manager using the CLI

by Axel Mizerovskiy 09/25/2025
"""
#add, edit, delete tasks
#mark tasks as completed
#search tasks by name or due dates
#export and import using a JSON file

import datetime, json
from os import system, name

def clear():
    if name == 'nt':
       _ = system('cls')
    else:
       _ = system('clear')

class Task:
    def __init__(self, title = "", description = "", date = (), completed = False):
        """Initializes task"""
        self.title = title              # title in string
        self.description = description  #short description
        self.date = date                #date tuple in (month, day, year) format, all ints
        if(len(date) == 0):
            date = (datetime.datetime.now().month, datetime.datetime.now().day, datetime.datetime.now().year)
        self.completed = False
    
    def display_task(self):
        """Prints text formated task"""
        print(f"\nTitle: {self.title} \nDescription: {self.description} \nDate: {self.date[0]}, {self.date[1]}, {self.date[2]}")
        print(f"Status: {self.completed}")
    
    def task_to_dict(self):
        """Converts task to dictionary for json export"""
        if isinstance(self, Task):
            return {"title": self.title, "description": self.description, "date": self.date, "completed": self.completed}
        raise TypeError(f'Object of type {self.__class__.__name__} is not JSON serializable')
        

class Manager:
    def __init__(self, tasks = None):
        """Initializes task managers"""
        if tasks == None:
            tasks = []
        self.tasks = tasks

    def add_task(self):
        """Adds a task to the tasks list"""
        task = Task(input("Input task title: "), input("Enter short task description: "))
        dueDate = input("Enter due date in month/day/year (ex 03/12/2015) format: ").split('/')
        task.date = (dueDate[0], dueDate[1], dueDate[2])
        self.tasks.append(task)

    def edit_task(self, i):
        """Lets you edit a specific part of a task"""
        selection = input("\nType (1) to edit name.\nType (2) to edit description.\nType (3) to edit date.")
        match selection:
            case '1':
                self.tasks[i].title = input("\nEnter new title: ")
            case '2':
                self.tasks[i].description = input("\nEnter new description: ")
            case '3':
                month = input("\nEnter month: ")
                day = input("\nEnter day: ")
                year = input("\nEnter year: ")
                self.tasks[i].date = (month,day, year)
            case _:
                print("Incorrect input please try again later.")
    
    def copmlete_task(self, i):
        """Sets task complete status to true"""
        self.tasks[i].completed = True

    def delete_task(self, i):
        """Removes task from tasks list and returns it"""
        return self.tasks.pop(i)

    def search_task(self, query, display): 
        """Searches for a task with a given title """
        for t in self.tasks:
            if((t.title == query) and display): 
                t.display_task()
                input("Press anything to continue...")
                return t
            elif((t.title == query) and not display):
                input("Press anything to continue...")
                return t
        else:
            print(f"\nTask not found.")
            input("Press anything to continue...")

    def search_by_date(self,query):
        """Searches for a task only by due date"""
        dueDate = query.split('/')
        dateDue = (dueDate[0], dueDate[1], dueDate[2])

        for t in self.tasks:
            if((t.date[0] == dateDue[0]) and (t.date[1] == dateDue[1]) and (t.date[2] == dateDue[2])):
                t.display_task()
                input("Press anything to continue...")
                return t
        else:
            print(f"\nTask not found.")
            input("Press anything to continue...")

    def export_tasks(self):
        """Exports tasks list as a JSON file"""
        tasks_as_dict = []
        for t in self.tasks:
            tasks_as_dict.append(t.task_to_dict())
        
        with open('taskList.json', 'w') as f:
            json.dump(tasks_as_dict, f, indent=4)

    def display_task_list(self):
        """Display all current tasks"""
        print("All curent tasks: ")
        for t in self.tasks:
            t.display_task()

    def import_tasks(self, fileName):
        """Imports tasks list from a JSON file"""
        with open(fileName, 'r') as file:
            data = json.load(file)
        for t in data:
            date = (t['date'][0], t['date'][1], t['date'][2])
            task = Task(t["title"], t["description"], date,t["completed"])
            self.tasks.append(task)
        input("Inport succesful, press anything to continue...")

    def print_menu(self):
        """Prints main menu"""
        print("Main Menu: ")
        print("Press (1) to add a new task. \nPress (2) to edit an existing task.\nPress (3) to complete task.\n"
        "Press (4) to delete task.\nPress (5) to search tasks by title or due date. \nPress (6) to import/export tasks."
        "\nPress (7) to display all current tasks. \nPress (`) to exit program.")



def main():
    """main method to run the CLI Task Manager"""
    print("CLI Task Manager")
    man = Manager()
    running = True
    while(running):
        man.print_menu()
        match input(): #use continue keyword to skip to next iteration
            case '1': #add new task
                clear()
                man.add_task()
            case '2': #edit task
                clear()
                man.edit_task(man.tasks.index(man.search_task(input("Enter title of the task you want to edit: "), True)))
            case '3': #mark task complete
                clear()
                man.copmlete_task(man.tasks.index(man.search_task(input("Enter the title of the completed task: "), False)))
            case '4': #delete task
                clear()
                man.delete_task(man.tasks.index(man.search_task(input("Enter the title of the completed task:" ), False)))
            case '5': #search for a task by name or date
                clear()
                dOrT = input("Search by date or title\nEnter (D or d) for date and (T or t) for title: ").lower()
                if(dOrT == 'd'):
                    man.search_by_date(input("Enter the due date of task in month/day/year (ex 03/12/2015) format: "))
                elif(dOrT == 't'):
                    man.search_task(input("Enter the title of task: "), True)
            case '6': #import/export task list as json file for readibly
                clear()
                ioIn = input("Inport or Export Tasks \nEnter (I or i) for input and (E or e) for export: ").lower()
                if(ioIn == 'e'):
                    man.export_tasks()
                    print("\nExport succesful.")
                    input("Press anything to continue...")
                elif(ioIn == 'i'):
                    man.import_tasks(input("\nEnter file name: "))
            case '7': #display all current task
                clear()
                man.display_task_list() #need to put like a pause so that user can read this
                input("Press anything to continue...")
            case '`': #closes program on this input
                running = False
                break
            case '_': #catches all other input
                print("Incorrect input please try again later.")
                input("Press anything to continue...")
        clear()





if __name__ == "__main__":
    main()