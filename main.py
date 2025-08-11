import tkinter as tk
import pyodbc
from tkinter import messagebox,ttk

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

win = tk.Tk()
win.geometry("1350x700+0+0")    
win.title("Student Management System")
win.configure(bg="#e0f7fa")
# Corrected title_label
title_label = tk.Label(win, text="Student Management System",font=("arial", 30, "bold"), border=12,bg="#96F899",relief=tk.GROOVE, fg="black")
title_label.pack(side=tk.TOP, fill=tk.X)

# Corrected details_frame
details_frame = tk.LabelFrame(win, text="Enter details", font=("Arial", 20), bd=12, relief=tk.GROOVE,  bg="#e0f7fa",fg="black")
details_frame.place(x=20, y=100, width=420, height=575)

# Corrected data_frame
data_frame = tk.Frame(win, bd=12, bg="lightgrey", relief=tk.GROOVE)
data_frame.place(x=470, y=100, width=810, height=575)

# ====================variables=================
Rollno = tk.StringVar()
Name = tk.StringVar()
FatherName = tk.StringVar()
Section = tk.StringVar()
Contant = tk.StringVar()
Address = tk.StringVar()
Gender= tk.StringVar()
BOD = tk.StringVar()

search_by = tk.StringVar()

# ==========Enter==========

rollno_lbl = tk.Label(details_frame, text="Roll no", font=("Arial", 15),bg="#e0f7fa")
rollno_lbl.grid(row=0,column=0,padx=2,pady=2)

rollno_lbl = tk.Entry(details_frame,bd=7,font=("Arial",15),textvariable=Rollno)
rollno_lbl.grid(row=0,column=1,padx=2,pady=2)

name_lbl = tk.Label(details_frame, text=" Name", font=("Arial", 15), bg="#e0f7fa")
name_lbl.grid(row=1,column=0,padx=2,pady=2)

name_lbl = tk.Entry(details_frame,bd=7,font=("Arial",15),textvariable=Name)
name_lbl.grid(row=1,column=1,padx=2,pady=2)

FatherName_lbl = tk.Label(details_frame, text="Fathers Name", font=("Arial", 15),bg="#e0f7fa")
FatherName_lbl.grid(row=2,column=0,padx=2,pady=2)

FatherName_lbl = tk.Entry(details_frame,bd=7,font=("Arial",15),textvariable=FatherName)
FatherName_lbl.grid(row=2,column=1,padx=2,pady=2)

Class_lbl = tk.Label(details_frame, text="Section", font=("Arial", 15),bg="#e0f7fa")
Class_lbl.grid(row=3,column=0,padx=2,pady=2)

Class_lbl = tk.Entry(details_frame,bd=7,font=("Arial",15),textvariable=Section)
Class_lbl.grid(row=3,column=1,padx=2,pady=2)

Contant_lbl = tk.Label(details_frame, text="Contant", font=("Arial", 15),bg="#e0f7fa")
Contant_lbl.grid(row=4,column=0,padx=2,pady=2)

Contant_lbl = tk.Entry(details_frame,bd=7,font=("Arial",15),textvariable=Contant)
Contant_lbl.grid(row=4,column=1,padx=2,pady=2) 

Address_lbl = tk.Label(details_frame, text="Address", font=("Arial", 15), bg="#e0f7fa")
Address_lbl.grid(row=5,column=0,padx=2,pady=2)

Address_lbl = tk.Entry(details_frame,bd=7,font=("Arial",15),textvariable=Address)
Address_lbl.grid(row=5,column=1,padx=2,pady=2) 

Gender_lbl = tk.Label(details_frame, text="Gender", font=("Arial", 15), bg="#e0f7fa")
Gender_lbl.grid(row=6,column=0,padx=2,pady=2)

Gender_lbl = ttk.Combobox(details_frame, font=("Arial", 14), state="readonly",textvariable=Gender)
Gender_lbl['values'] = ("Male", "Female", "Other")
Gender_lbl.grid(row=6, column=1, padx=2, pady=2)
Gender_lbl.set("Option 1")

BOD_lbl = tk.Label(details_frame, text="B.O.D", font=("Arial", 15),  bg="#e0f7fa")
BOD_lbl.grid(row=7,column=0,padx=2,pady=2)

BOD_lbl = tk.Entry(details_frame,bd=7,font=("Arial",15),textvariable=BOD)
BOD_lbl.grid(row=7,column=1,padx=2,pady=2)


# ===DATABASE CONNECTION===
def connect_db():
    try:
        conn = pyodbc.connect(
            'DRIVER={SQL Server};'
            'SERVER=DESKTOP-44EIAQK;'
            'DATABASE=sql;'
            'Trusted_Connection=yes;'
        )
        return conn
    except Exception as e:
        messagebox.showerror("Database Error", f"Error: {e}")
        return None

# ===UTILITY FUNCTIONS===
def clean_text(value):
    return str(value).strip(" ,'()")

def clean_rollno(value):
    try:
        return int(str(value).strip(" ,'()"))
    except:
        return 0

# ===CRUD FUNCTIONS===
def show_all():
    conn = connect_db()
    if conn is None:
        return
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()
        student_table.delete(*student_table.get_children())
        for row in rows:
            student_table.insert('', tk.END, values=row)
    except Exception as e:
        messagebox.showerror("Error", str(e))
    finally:
        conn.close()
def add_fun():
    if not all([Rollno.get(), Name.get(), FatherName.get(), Section.get(), Gender.get(), Contant.get(), Address.get(), BOD.get()]):
        messagebox.showerror("Error", "All fields are required")
        return

    conn = connect_db()
    cursor = conn.cursor()
    try:
        query = """
            INSERT INTO students (Rollno, Name, FatherName, Section, Gender, Contact, Address, BOD)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """
        values = (
            Rollno.get(),
            Name.get(),
            FatherName.get(),
            Section.get(),
            Gender.get(),
            Contant.get(),   # Fixed typo here
            Address.get(),
            BOD.get()
        )
        cursor.execute(query, values)
        conn.commit()
        messagebox.showinfo("Success", "Record inserted successfully")
        fetch_data()
        clear_fun()
    except Exception as e:
        messagebox.showerror("Error", str(e))
    finally:
        conn.close()


def update_fun():
    conn = connect_db()
    cursor = conn.cursor()
    try:
        query = """
            UPDATE students
            SET Name = ?, FatherName = ?, Section = ?, Gender = ?, Contact = ?, Address = ?, BOD = ?
            WHERE Rollno = ?
        """
        values = (
            Name.get(),
            FatherName.get(),
            Section.get(),
            Gender.get(),
            Contant.get(),   # Fixed typo here
            Address.get(),
            BOD.get(),
            Rollno.get()
        )
        cursor.execute(query, values)
        conn.commit()
        messagebox.showinfo("Success", "Record updated successfully")
        fetch_data()
        clear_fun()
    except Exception as e:
        messagebox.showerror("Error", str(e))
    finally:
        conn.close()


def fetch_data():
    conn = connect_db()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()
        student_table.delete(*student_table.get_children())
        for row in rows:
            student_table.insert('', tk.END, values=row)
    except Exception as e:
        messagebox.showerror("Error", str(e))
    finally:
        conn.close()


def delete_fun():
    conn = connect_db()
    cursor = conn.cursor()
    try:
        query = "DELETE FROM students WHERE Rollno = ?"
        value = (Rollno.get(),)
        cursor.execute(query, value)
        conn.commit()
        messagebox.showinfo("Success", "Record deleted successfully")
        fetch_data()
        clear_fun()
    except Exception as e:
        messagebox.showerror("Error", str(e))
    finally:
        conn.close()

def get_cursor(event):
    try:
        cursor_row = student_table.focus()
        contents = student_table.item(cursor_row)
        values = contents['values']
        if not values:
            return
        Rollno.set(clean_rollno(values[0]))
        Name.set(clean_text(values[1]))
        FatherName.set(clean_text(values[2]))
        Section.set(clean_text(values[3]))
        Gender.set(clean_text(values[4]))
        Contant.set(clean_text(values[5]))
        Address.set(clean_text(values[6]))
        BOD.set(clean_text(values[7]))
    except Exception as e:
        messagebox.showerror("Error", str(e))

def clear_fun():
    Rollno.set("")
    Name.set("")
    FatherName.set("")
    Section.set("")
    Gender.set("")
    Contant.set("")
    Address.set("")
    BOD.set("")


# ===SEARCH FUNCTION===
def search_fun():
    selected_column = search_in.get()
    search_value = search_txt.get()

    if selected_column == "" or search_value == "":
        messagebox.showerror("Error", "Please select a search field and enter a value.")
        return
    # Mapping UI column names to database field names
    column_map = {
        "Roll no": "Rollno",
        "Name": "Name",
        "Fathers Name": "FatherName",
        "Section": "Section",
        "D.O.B": "BOD"
    }
    db_column = column_map.get(selected_column)

    if db_column is None:
        messagebox.showerror("Error", "Invalid search field.")
        return
    
    conn = connect_db()
    cursor = conn.cursor()
    try:
        query = f"SELECT * FROM students WHERE {db_column} LIKE ?"
        cursor.execute(query, ('%' + search_value + '%',))
        rows = cursor.fetchall()
        student_table.delete(*student_table.get_children())
        for row in rows:
            student_table.insert('', tk.END, values=row)
    except Exception as e:
        messagebox.showerror("Error", str(e))
    finally:
        conn.close()
        
        
# =============Buttons=================
btn_frame = tk.Frame(details_frame, bd=12, bg="lightblue", relief=tk.GROOVE)
btn_frame.place(x=20, y=360, width=330, height=125)

add_dtn=tk.Button(btn_frame, text="Add", font=("Arial",15),bg="lightgrey",width=12,command=add_fun)
add_dtn.grid(row=0,column=0,padx=5,pady=5)

update_dtn=tk.Button(btn_frame, text="Update", font=("Arial",15),bg="lightgrey",width=12,command=update_fun)
update_dtn.grid(row=0,column=1,padx=5,pady=5)

delete_dtn=tk.Button(btn_frame, text="delete", font=("Arial",15),bg="lightgrey",width=12,command=delete_fun)
delete_dtn.grid(row=1,column=0,padx=5,pady=5)

Clear_dtn=tk.Button(btn_frame, text="Clear", font=("Arial",15),bg="lightgrey",width=12,command=clear_fun)
Clear_dtn.grid(row=1,column=1,padx=5,pady=5)

# ====================search==================

search_frame = tk.Frame(data_frame, bg="lightgrey", bd=10, relief=tk.GROOVE)
search_frame.pack(side=tk.TOP, fill=tk.X)

showall_btn = tk.Button(search_frame, text="Show All", font=("Arial", 13), bd=3, width=14, bg="lightgrey", command=show_all)
showall_btn.grid(row=0, column=0, padx=10, pady=5)
# Combobox: Search Criteria
search_by = tk.StringVar()  # Make sure this exists
search_in = ttk.Combobox(search_frame, textvariable=search_by, font=("Arial", 14), state="readonly", width=15)
search_in['values'] = ("Roll no", "Name", "Fathers Name", "Section", "D.O.B")
search_in.grid(row=0, column=1, padx=10, pady=5)
search_in.set("Select")

# Entry: Search Text
search_txt = tk.Entry(search_frame, font=("Arial", 14), width=20)
search_txt.grid(row=0, column=2, padx=10, pady=5)

# Button: Search
search_btn = tk.Button(search_frame, text="Search", font=("Arial", 13), bd=3, width=14, bg="lightgrey", command=search_fun)
search_btn.grid(row=0, column=3, padx=10, pady=5)


# ==================Table=========================
Table_frame = tk.Frame(data_frame,bd=10,bg="lightgrey",relief=tk.GROOVE)
Table_frame.pack(fill=tk.BOTH,expand=True)

y_scroll = tk.Scrollbar(Table_frame,orient=tk.VERTICAL)
x_scroll = tk.Scrollbar(Table_frame,orient=tk.HORIZONTAL)

student_table = ttk.Treeview(Table_frame,columns=("rollno","name","Fathers Name","Section","Gender","Contant","Address","B.O,D" ),yscrollcommand=y_scroll.set,xscrollcommand=x_scroll.set)

y_scroll.config(command=student_table.yview)
x_scroll.config(command=student_table.xview)

y_scroll.pack(side=tk.RIGHT, fill=tk.Y)
x_scroll.pack(side=tk.BOTTOM, fill=tk.X)

student_table.heading("rollno",text="rollno")
student_table.heading("name",text="name")
student_table.heading("Fathers Name",text="Fathers Name")
student_table.heading("Section",text="Section")
student_table.heading("Gender",text="Gender")
student_table.heading("Contant",text="Contant")
student_table.heading("Address",text="Address")
student_table.heading("B.O,D",text="B.O,D")

student_table['show'] = 'headings'

student_table.column("rollno",width=100)
student_table.column("name",width=100)
student_table.column("Fathers Name",width=100)
student_table.column("Section",width=100)
student_table.column("Gender",width=100)
student_table.column("Contant",width=100)
student_table.column("Address",width=100)
student_table.column("B.O,D",width=100)

student_table.pack(fill=tk.BOTH,expand=True)

connect_db()
student_table.bind("<ButtonRelease-1>", get_cursor)
win.mainloop()