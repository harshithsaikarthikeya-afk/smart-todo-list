
import tkinter as tk
from tkinter import messagebox

tasks = []

def add_task():
    task = entry.get().strip()
    if task:
        tasks.append(task)
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)

def delete_task():
    sel = listbox.curselection()
    if sel:
        listbox.delete(sel[0])
        tasks.pop(sel[0])

def clear_tasks():
    if messagebox.askyesno("Confirm", "Clear all tasks?"):
        listbox.delete(0, tk.END)
        tasks.clear()

root = tk.Tk()
root.title("Smart To-Do List")
root.geometry("400x400")

entry = tk.Entry(root, width=30)
entry.pack(pady=10)

tk.Button(root, text="Add Task", command=add_task).pack()
tk.Button(root, text="Delete Selected", command=delete_task).pack()
tk.Button(root, text="Clear All", command=clear_tasks).pack(pady=5)

listbox = tk.Listbox(root, width=45, height=15)
listbox.pack(pady=10)

root.mainloop()
