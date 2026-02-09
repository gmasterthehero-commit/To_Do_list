import csv
import os




class Task:

    def __init__(self, title, description, priority):
        self.title = title
        self.description = description
        self.priority = priority


    def __str__(self):
        # This defines how the task looks when printed
        return f"[{self.priority.upper()}] {self.title}: {self.description}"






class ToDoList:
   
    def __init__(self, filename="tasks.csv"):
        self.tasks = []
        self.filename = filename
        self.load_from_csv()

    def add_task(self, title, description, priority):
        new_task = Task(title, description, priority)
        self.tasks.append(new_task)
        self.save_to_csv()
        print(f"Task '{title}' added successfully!")

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            removed_task = self.tasks.pop(index)
            self.save_to_csv()
            print(f"Task '{removed_task.title}' deleted successfully!")
        else:
            print("Invalid task number.")

    def view_tasks(self):
        if not self.tasks:
            print("\nNo tasks found.")
        else:
            print("\n--- Your Tasks ---")
            for index, task in enumerate(self.tasks):
                print(f"{index + 1}. {task}")
            print("-------------------")

    def save_to_csv(self):
        try:
            with open(self.filename, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                # Write the header row
                writer.writerow(["Title", "Description", "Priority"])
                
                # Write each task
                for task in self.tasks:
                    writer.writerow([task.title, task.description, task.priority])
        except IOError as e:
            print(f"Error saving to file: {e}")

    def load_from_csv(self):
        """Loads tasks from the CSV file into the list."""
        if not os.path.exists(self.filename):
            return # File doesn't exist yet, no problem

        try:
            with open(self.filename, mode='r', newline='', encoding='utf-8') as file:
                reader = csv.reader(file)
                try:
                    next(reader)  # Skip the header row
                except StopIteration:
                    return # File is empty

                for row in reader:
                    if row: # Ensure row is not empty
                        # Recreate Task objects from CSV rows
                        title, description, priority = row
                        self.tasks.append(Task(title, description, priority))
        except IOError as e:
            print(f"Error reading from file: {e}")


# --- Main Program (User Interface) ---
def main():
    my_list = ToDoList() # Initializes and loads from CSV automatically

    while True:
        print("\nTo-Do List Menu:")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == '1':
            my_list.view_tasks()

        elif choice == '2':
            title = input("Enter task title: ").strip()
            description = input("Enter task description: ").strip()
            
            # Loop until valid priority is entered
            while True:
                priority = input("Enter priority (High, Medium, Low): ").strip().lower()
                if priority in ['high', 'medium', 'low']:
                    break
                print("Invalid priority! Please enter High, Medium, or Low.")
            
            my_list.add_task(title, description, priority)

        elif choice == '3':
            my_list.view_tasks()
            if my_list.tasks:
                try:
                    task_num = int(input("Enter the task number to delete: "))
                    my_list.delete_task(task_num - 1) # Convert to 0-based index
                except ValueError:
                    print("Please enter a valid number.")

        elif choice == '4':
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()