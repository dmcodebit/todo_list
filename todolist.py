import tkinter as tk
from tkinter import messagebox, ttk  
import os

print("Look At the seperate window opened for the ToDo List")

TASK_FILE = 'tasks.txt'

def add_task():
    task = task_entry.get().strip()
    priority = priority_var.get()
    if task:
        task_with_priority = f"[{priority}] {task}"
        task_listbox.insert(tk.END, task_with_priority)
        update_task_color(tk.END)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning('Warning', 'Task cannot be empty, please enter a task.')

def delete_task():
    try:
        selected_task = task_listbox.curselection()[0]
        task_listbox.delete(selected_task)
    except IndexError:
        messagebox.showwarning('Warning', 'Please select a task to delete.')

def clear_tasks():
    task_listbox.delete(0, tk.END)

def save_tasks():
    tasks = task_listbox.get(0, tk.END)
    with open(TASK_FILE, 'w') as file:
        for task in tasks:
            file.write(task + '\n')
    messagebox.showinfo('Information', 'Tasks saved successfully!')

def load_tasks():
    if os.path.exists(TASK_FILE):
        try:
            with open(TASK_FILE, 'r') as file:
                tasks = file.readlines()
                for task in tasks:
                    task = task.strip()
                    task_listbox.insert(tk.END, task)
                    update_task_color(tk.END)
        except FileNotFoundError:
            pass

def mark_completed():
    try:
        selected_task = task_listbox.curselection()[0]
        current_task = task_listbox.get(selected_task)
        if "[Completed]" not in current_task:
            task_listbox.delete(selected_task)
            task_listbox.insert(selected_task, current_task + " [Completed]")
            update_task_color(selected_task)
        else:
            task_listbox.delete(selected_task)
            task_listbox.insert(selected_task, current_task.replace(' [Completed]', ''))
            update_task_color(selected_task)

    except IndexError:
        messagebox.showwarning('Warning', 'Please select a task to mark as completed/uncompleted.')

def update_task_color(index):
    task = task_listbox.get(index)
    if "[Completed]" in task:
        task_listbox.itemconfig(index, fg='green')
    elif "[High]" in task:
        task_listbox.itemconfig(index, fg='red')
    elif "[Medium]" in task:
        task_listbox.itemconfig(index, fg='orange')
    elif "[Low]" in task:
        task_listbox.itemconfig(index, fg='yellow')
    else:
        task_listbox.itemconfig(index, fg='black', )

def move_task_up():
    try:
        selected_task = task_listbox.curselection()[0]
        if selected_task > 0:
            task = task_listbox.get(selected_task)
            task_listbox.delete(selected_task)
            task_listbox.insert(selected_task - 1, task)
            task_listbox.selection_clear(0, tk.END)
            task_listbox.selection_set(selected_task - 1)
            update_task_color(selected_task - 1)
            update_task_color(selected_task)
    except IndexError:
        messagebox.showwarning('Warning', 'Please select a task to move.')

def move_task_down():
    try:
        selected_task = task_listbox.curselection()[0]
        if selected_task < task_listbox.size() - 1:
            task = task_listbox.get(selected_task)
            task_listbox.delete(selected_task)
            task_listbox.insert(selected_task + 1, task)
            task_listbox.selection_clear(0, tk.END)
            task_listbox.selection_set(selected_task + 1)
            update_task_color(selected_task + 1)
            update_task_color(selected_task)
    except IndexError:
        messagebox.showwarning('Warning', 'Please select a task to move.')



def create_themed_button(master, text, command, fg, bg):
    style = ttk.Style()
    style.configure(f"{text}.TButton", foreground=fg, background=bg, font=('Arial', 15, 'bold'), padding=(10, 5))
    button = ttk.Button(master, text=text, command=command, style=f"{text}.TButton")
    return button

root = tk.Tk()
root.title('My To-Do List')
root.geometry('450x600')
root.configure(bg='black')

task_entry = tk.Entry(root, width=40, font=('Arial', 18), borderwidth=2)
task_entry.pack(pady=15, padx=15, fill=tk.X)

priority_frame = tk.Frame(root, bg='black')
priority_frame.pack(pady=5)

priority_label = tk.Label(priority_frame, text="Priority:", font=('Arial', 15), bg='black', fg='white')
priority_label.pack(side=tk.LEFT, padx=5)

priority_var = tk.StringVar(root)
priority_var.set("Medium")
priority_dropdown = tk.OptionMenu(priority_frame, priority_var, "High", "Medium", "Low")
priority_dropdown.config(font=('Arial', 15))
priority_dropdown.pack(side=tk.LEFT, padx=5)

button_frame = tk.Frame(root, bg='white')
button_frame.pack(pady=5)

add_button = create_themed_button(button_frame, 'Add Task', add_task, 'lime', 'black')
add_button.grid(row=0, column=0, padx=5)

delete_button = create_themed_button(button_frame, 'Delete Task', delete_task, 'gold', 'black')
delete_button.grid(row=0, column=1, padx=5)

clear_button = create_themed_button(button_frame, 'Clear Tasks', clear_tasks, 'red', 'red')
clear_button.grid(row=1, column=0, padx=5, pady=5)

save_button = create_themed_button(button_frame, 'Save Tasks', save_tasks, 'navy', 'black')
save_button.grid(row=1, column=1, padx=5, pady=5)

complete_button = create_themed_button(button_frame, 'Complete/Uncomplete', mark_completed, 'lavender', 'slategrey')
complete_button.grid(row=2, column=0, columnspan=2, pady=5)

move_up_button = create_themed_button(button_frame, 'Move Up', move_task_up, 'olivedrab', 'black')
move_up_button.grid(row=3, column=0, pady=5)

move_down_button = create_themed_button(button_frame, 'Move Down', move_task_down, 'peru', 'black')
move_down_button.grid(row=3, column=1, pady=5)

task_listbox = tk.Listbox(root, width=40, height=15, font=('Arial', 22), borderwidth=2)
task_listbox.pack(pady=15, padx=15, fill=tk.BOTH, expand=True)

load_tasks()

root.mainloop()