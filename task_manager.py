import os

print("Welcome to the Task Manager")

# Create a file for the tasks
file_name = "task_manager.txt" 
if not os.path.exists(file_name) :
    with open(file_name, "x") as file:
        file.write("==== Tasks === :" + "\n")
else :
    print("File already exists! Please change its name to be able to use the programm")

#Create a function to show avaible options and take user's option
def show_options() :
    option = input("""=== Please Enter what you want to do ===
Add new task > 1
Show all tasks > 2
Remove a task > 3
Exit > 4
Enter your choice : """)
    return option

# Create a function to add a task
def add_task(task) :
    with open(file_name, 'a') as file :
        file.write(task + "\n")

# Create a fucntion to show all tasks
def show_tasks() :
    with open(file_name, 'r') as file :
        return file.read()

# Create a function to remove tasks
def remove_tasks(task) :
    # Put all the lines on a variable as a list to reach them one by one
    with open(file_name, 'r') as file :
        lines = file.readlines()
        
    with open(file_name, 'w') as file :
        # For each line in lines check if task not in lines we'll add it to the file we've just emptied
        for line in lines :
            if line.strip() != task :
                file.write(line)

choice = show_options()

while choice != '4' :
    valide_choices = ['1','2','3']
    # Checking if he entred a valide choice
    if choice in valide_choices :
        
        if choice == '1' :
            user_task = input("What's the task you wanna add? : ")
            add_task(task=user_task)
            print("Task added successfully ✅")

        elif choice == '2' :
            print(show_tasks())

        else :
            task_to_remove = input("What's the task you wanna remove? : ")
            remove_tasks(task_to_remove)
            print("Task removed successfully ✅")
        
    # if he typed a unvalide choice
    else :
        print(f"Please enter a valide choice (1,2,3 or 4) {choice} is not a valide one")

    choice = show_options()

print("Thnx for using my programm ⚜️")