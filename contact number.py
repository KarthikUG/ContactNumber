from tkinter import *

contacts = {}

def add_contact():
    name = e1.get()
    number = e2.get()

    if name == "" or number == "":
        status.set("Enter details!")
        return

    contacts[name] = number
    listbox.insert(END, f"{name}: {number}")
    status.set("Contact Added!")

    e1.delete(0, END)
    e2.delete(0, END)

def delete_contact():
    selected = listbox.curselection()

    if not selected:
        status.set("Select a contact!")
        return

    index = selected[0]
    item = listbox.get(index)

    name = item.split(":")[0]

    del contacts[name]
    listbox.delete(index)

    status.set("Contact Deleted!")

# GUI
root = Tk()
root.title("Contact Book (Simple)")
root.geometry("350x400")
root.configure(bg="lightgreen")

Label(root, text="Contact Book", font=("Arial", 16), bg="lightgreen").pack(pady=10)

# Inputs
Label(root, text="Name", bg="lightgreen").pack()
e1 = Entry(root)
e1.pack()

Label(root, text="Number", bg="lightgreen").pack()
e2 = Entry(root)
e2.pack()

# Buttons (ONLY 2)
Button(root, text="Add Contact", command=add_contact, bg="lightblue").pack(pady=10)
Button(root, text="Delete Selected", command=delete_contact, bg="red").pack(pady=5)

# Listbox
listbox = Listbox(root, width=40)
listbox.pack(pady=15)

# Status
status = StringVar()
Label(root, textvariable=status, bg="lightgreen", fg="blue").pack()

root.mainloop()