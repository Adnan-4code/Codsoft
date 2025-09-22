import tkinter as tk
from tkinter import simpledialog, messagebox

class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")

        self.listbox = tk.Listbox(root, height=15, width=50)
        self.listbox.pack(pady=10)

        frame = tk.Frame(root)
        frame.pack()

        btn_add = tk.Button(frame, text="Add Task", width=12, command=self.add_task)
        btn_add.pack(side=tk.LEFT, padx=5)

        btn_update = tk.Button(frame, text="Update Task", width=12, command=self.update_task)
        btn_update.pack(side=tk.LEFT, padx=5)

        btn_delete = tk.Button(frame, text="Delete Task", width=12, command=self.delete_task)
        btn_delete.pack(side=tk.LEFT, padx=5)

        btn_save = tk.Button(frame, text="Save Tasks", width=12, command=self.save_tasks)
        btn_save.pack(side=tk.LEFT, padx=5)

        btn_load = tk.Button(frame, text="Load Tasks", width=12, command=self.load_tasks)
        btn_load.pack(side=tk.LEFT, padx=5)

    def add_task(self):
        task = simpledialog.askstring("Add Task", "Enter a new task:")
        if task:
            self.listbox.insert(tk.END, task)

    def update_task(self):
        try:
            selected_index = self.listbox.curselection()[0]
            current_task = self.listbox.get(selected_index)
            new_task = simpledialog.askstring("Update Task", "Edit the task:", initialvalue=current_task)
            if new_task:
                self.listbox.delete(selected_index)
                self.listbox.insert(selected_index, new_task)
        except IndexError:
            messagebox.showwarning("Update Task", "Please select a task to update.")

    def delete_task(self):
        try:
            selected_index = self.listbox.curselection()[0]
            self.listbox.delete(selected_index)
        except IndexError:
            messagebox.showwarning("Delete Task", "Please select a task to delete.")

    def save_tasks(self):
        tasks = self.listbox.get(0, tk.END)
        with open("tasks.txt", "w") as f:
            for task in tasks:
                f.write(task + "\n")
        messagebox.showinfo("Save Tasks", "Tasks saved successfully!")

    def load_tasks(self):
        try:
            with open("tasks.txt", "r") as f:
                tasks = f.readlines()
            self.listbox.delete(0, tk.END)
            for task in tasks:
                self.listbox.insert(tk.END, task.strip())
            messagebox.showinfo("Load Tasks", "Tasks loaded successfully!")
        except FileNotFoundError:
            messagebox.showwarning("Load Tasks", "No saved tasks found.")

if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()
