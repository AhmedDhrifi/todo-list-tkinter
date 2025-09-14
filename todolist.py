#todo list app with GUI

import tkinter as tk
import json, os


"""Step 2 add save,delete,edite function"""
def done_task():
    selected_index = task_list.curselection()
    selected_task = task_list.get(selected_index)
    clean_text = selected_task.split(":")[0].strip()
    tasks= load_js()
    for task in tasks:
        if task['text'] == clean_text:
            if task['done'] == False:
                task['done'] = True
                break
            else:
                task['done'] = False
    #save to json file
    with open('tasks.json','w') as file:
        json.dump(tasks,file)
    load_js()
    
 # load from js file
def load_js():

    # if file doesn't exist, create it with empty list
    if not os.path.exists("tasks.json"):
        with open("tasks.json", "w") as file:
            json.dump([], file, indent=4)

    with open("tasks.json", "r") as file:
        try:
            tasks = json.load(file)  # should be a list
        except json.JSONDecodeError:
            tasks = []  # reset to empty if file is broken

    
    # clear the listbox before inserting
    task_list.delete(0, tk.END)
    for task in tasks:
        task_list.insert(tk.END, f'{task["text"]}:{task["done"]}')
    return tasks
def saveBTN():
    task = task_entry.get()
    if not task.strip(): # ignore  empty input
        return
    #show on listbox
    task_list.insert(tk.END,task)
    tasks = load_js()
    if  not tasks:
        tasks =[]
    tasks.append({'text': task, 'done': False})
    #save to json file
    with open('tasks.json','w') as file:
        json.dump(tasks,file)
    task_entry.delete(0,tk.END)
    load_js()
"""edit delete """
def delet():
    selected_index = task_list.curselection()#get the index of selected task
    task_list.delete(selected_index)
def edit():
    selected_index = task_list.curselection()
    if selected_index:
        save.forget()
        save_edit.pack(pady=10)
        current_task = task_list.get(selected_index)
        # keep only the text before ":" if exists
        clean_text = current_task.split(":")[0].strip()
        task_entry.delete(0, tk.END)
        task_entry.insert(0,clean_text)
        save_edit.pack(pady=10)
def saveEdit():
    new_text = task_entry.get()  # new task text from entry
    selected_index = task_list.curselection()

    if not selected_index:  # safety check
        return

    current_task = task_list.get(selected_index)
    # keep only the text before ":" if exists
    clean_text = current_task.split(":")[0].strip()

    # Extract only text part before ":"
    old_text = current_task.split(" : ")[0]

    # Load existing tasks from JSON
    tasks = load_js()

    # Update the correct task in the list
    for t in tasks:
        if t['text'] == clean_text:
            t['text'] = new_text  # update text only
            done_status = t['done']
            break

    # Save updated list back to JSON
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)

    # Update Listbox UI (keep "done" part visible)
    task_list.delete(selected_index)
    task_list.insert(selected_index, f"{new_text} : {done_status}")

    task_entry.delete(0, tk.END)
    save_edit.forget()
    save.pack(pady=10)

"""step 1 main interface"""
root = tk.Tk()
root.title("TO DO LIST")
root.geometry('500x500')
#entry to add task
task_entry = tk.Entry(root, font=('arial',10),width=100)
task_entry.pack(pady=20)

save = tk.Button(root,text='save',width=10,border=8, command=saveBTN)
save.pack(pady=10)
save_edit = tk.Button(root,text='save edit',width=10,border=8, command=saveEdit)

task_list = tk.Listbox(root,width=25,height=10,font=("Arial",15))
task_list.pack()

# frrame to hold button , placed in the middle
button_frame = tk.Frame()
button_frame.pack(pady=20)

delet_task = tk.Button(button_frame, text='delete', font=("arial", 10), command=delet)
delet_task.pack(side='left', padx=5)

edit_task = tk.Button(button_frame, text='edit', font=("arial", 10),command=edit)
edit_task.pack(side='left', padx=5)
done_btn = tk.Button(button_frame, text='done', font=("arial", 10),command=done_task)
done_btn.pack(side='left', padx=5)
load_js()
root.mainloop()