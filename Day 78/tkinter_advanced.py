# # # # # import tkinter as tk

# # # # # root = tk.Tk()
# # # # # root.geometry("400x300")
# # # # # root.title("Frame Demo")

# # # # # # frame = tk.Frame(root, bg="lightblue")
# # # # # # frame.pack(fill="both", expand=True)

# # # # # # label = tk.Label(frame, text="I am inside a frame", bg="lightgray")
# # # # # # label.pack(pady=20)

# # # # # # button = tk.Button(frame, text="Submit")
# # # # # # button.pack()

# # # # # # frame = tk.LabelFrame(root, text="Personal Details", padx=10, pady=10, bg="lightblue")
# # # # # # frame.pack(padx=15, pady=15, fill="both")

# # # # # # label = tk.Label(frame, text="Hello")
# # # # # # label.pack()

# # # # # # tk.Label(root, text="Label 1").pack() 
# # # # # # tk.Label(root, text="Label 2").pack() 
# # # # # # tk.Label(root, text="Label 3").pack(side="left") 
# # # # # # tk.Label(root, text="Label 4").pack(side="left")

# # # # # # tk.Label(root, text="Name: ").grid(row=0, column=0, padx=10, pady=5)
# # # # # # tk.Entry(root).grid(row=0, column=1, padx=10, pady=5)

# # # # # # tk.Label(root, text="Age: ").grid(row=1, column=0, padx=10, pady=5)
# # # # # # tk.Entry(root).grid(row=1, column=1, padx=10, pady=5)

# # # # # # tk.Entry(root).grid(row=2, columnspan=2, sticky="ew")

# # # # # tk.Label(root, text="I am placed here!").place(x=150, y=100)

# # # # # root.mainloop()

# # # # import tkinter as tk 
# # # # from tkinter import messagebox 
  
# # # # root = tk.Tk() 
# # # # root.title("Student Registration Form") 
# # # # root.geometry("400x320") 
# # # # root.resizable(False, False)

# # # # frame = tk.LabelFrame(root, text=" Student Details ", 
# # # #                       font=("Arial", 11, "bold"), 
# # # #                       padx=15, pady=15) 
# # # # frame.pack(padx=20, pady=20, fill="both") 

# # # # tk.Label(frame, text="Name:",  font=("Arial", 10)).grid(row=0, column=0, sticky="w", 
# # # # pady=8) 
# # # # tk.Label(frame, text="Age:",   font=("Arial", 10)).grid(row=1, column=0, sticky="w", 
# # # # pady=8) 
# # # # tk.Label(frame, text="Email:", font=("Arial", 10)).grid(row=2, column=0, sticky="w", 
# # # # pady=8) 

# # # # name_entry  = tk.Entry(frame, width=25, font=("Arial", 10)) 
# # # # age_entry   = tk.Entry(frame, width=25, font=("Arial", 10)) 
# # # # email_entry = tk.Entry(frame, width=25, font=("Arial", 10)) 
  
# # # # name_entry.grid(row=0,  column=1, pady=8) 
# # # # age_entry.grid(row=1,   column=1, pady=8) 
# # # # email_entry.grid(row=2, column=1, pady=8) 

# # # # def submit():
# # # #     name = name_entry.get().strip()
# # # #     age = age_entry.get().strip()
# # # #     email = email_entry.get().strip()

# # # #     if not name or not age or not email:
# # # #         messagebox.showwarning("Missing", "Please fill all the fields!")
# # # #     return messagebox.showinfo("Success", f"Student Registered!\n\nName: {name}\nAge: {age}\nEmail: {email}")

# # # # tk.Button(frame, text="Submit", font = ("Arial", 10, "bold"), bg="#2E75B6", fg="white", width=20, command=submit).grid(row=3, columnspan=2, pady=15)

# # # # root.mainloop()

# # # from tkinter import messagebox 
  
# # # # Info — process successful 
# # # messagebox.showinfo("Success", "Student data saved successfully!") 
  
# # # # Warning — input missing ya invalid 
# # # messagebox.showwarning("Warning", "Please fill all required fields.") 
  
# # # # Error — kuch galat hua 
# # # messagebox.showerror("Error", "Invalid age! Please enter a number.") 
  
# # # # Yes/No — decision lena hai 
# # # result = messagebox.askyesno("Confirm", "Delete this record?") 
# # # if result: 
# # #     print("Deleted!") 
# # # else: 
# # #     print("Cancelled.") 

# # # import tkinter as tk 
  
# # # root = tk.Tk() 
# # # root.title("Skills Selector") 

# # # python_var = tk.IntVar() 
# # # java_var = tk.IntVar() 
# # # js_var = tk.IntVar()

# # # tk.Checkbutton(root, text="Python", variable=python_var).pack(anchor="w")
# # # tk.Checkbutton(root, text="Java", variable=java_var).pack(anchor="w")
# # # tk.Checkbutton(root, text="JS", variable=js_var).pack(anchor="w")

# # # def show_skills():
# # #     selected = []
# # #     if python_var.get(): selected.append("Python")
# # #     if java_var.get(): selected.append("Java")
# # #     if js_var.get(): selected.append("JS")
# # #     print("Skills:", selected) 
      
# # # tk.Button(root, text="Check Skills", command=show_skills).pack() 
# # # root.mainloop()

# # import tkinter as tk 
  
# # root = tk.Tk() 
# # root.title("Gender Selection") 

# # gender_var = tk.StringVar(value="Male")

# # tk.Label(root, text="Gender:", font=("Arial", 10, "bold")).pack(anchor="w") 
 
# # tk.Radiobutton(root, text="Male", variable=gender_var, value="Male").pack(anchor="w")
# # tk.Radiobutton(root, text="Female", variable=gender_var, value="Female").pack(anchor="w")
# # tk.Radiobutton(root, text="Other", variable=gender_var, value="Other").pack(anchor="w")

# # def show_gender(): 
# #     print("Selected:", gender_var.get()) 

# # tk.Button(root, text="Submit", command=show_gender).pack()
# # root.mainloop()

# import tkinter as tk 
  
# root = tk.Tk() 
# root.title("Course Selector") 

# courses = ["Python", "Java", "Web Dev", "Data Science", "Machine Learning"] 

# selected_course = tk.StringVar(value=courses[0]) 
 
# tk.Label(root, text="Select Course:").pack() 

# dropdown = tk.OptionMenu(root, selected_course, *courses)
# dropdown.pack()

# def show_course(): 
#     print("Course:", selected_course.get()) 

# tk.Button(root, text="Enroll", command=show_course).pack()

# root.mainloop()

import tkinter as tk 
from tkinter import messagebox 

root = tk.Tk() 
root.title("Student Registration System") 
root.geometry("460x520") 
root.configure(bg="#f0f0f0") 
root.resizable(False, False) 

personal_frame = tk.LabelFrame(root, text=" Personal Details ", 
                               font=("Arial", 10, "bold"), 
                               padx=15, pady=10) 
personal_frame.pack(padx=20, pady=10, fill="x") 

tk.Label(personal_frame, text="Name:").grid(row=0, column=0, sticky="w", pady=6) 
tk.Label(personal_frame, text="Age:").grid(row=1, column=0, sticky="w", pady=6) 
tk.Label(personal_frame, text="Email:").grid(row=2, column=0, sticky="w", pady=6) 
  
name_entry  = tk.Entry(personal_frame, width=28) 
age_entry   = tk.Entry(personal_frame, width=28) 
email_entry = tk.Entry(personal_frame, width=28) 
name_entry.grid(row=0,  column=1, pady=6) 
age_entry.grid(row=1,   column=1, pady=6) 
email_entry.grid(row=2, column=1, pady=6)

tk.Label(personal_frame, text="Gender:").grid(row=3, column=0, sticky="w", pady=6) 
gender_var = tk.StringVar(value="Male") 
gender_frame = tk.Frame(personal_frame) 
gender_frame.grid(row=3, column=1, sticky="w") 
for g in ["Male", "Female", "Other"]: 
    tk.Radiobutton(gender_frame, text=g, variable=gender_var, 
value=g).pack(side="left") 

course_frame = tk.LabelFrame(root, text=" Course Selection ", 
                             font=("Arial", 10, "bold"), 
                             padx=15, pady=10) 
course_frame.pack(padx=20, pady=5, fill="x") 
  
courses = ["Python", "Java", "Web Dev", "Data Science"] 
course_var = tk.StringVar(value=courses[0]) 
tk.Label(course_frame, text="Course:").grid(row=0, column=0, sticky="w") 
tk.OptionMenu(course_frame, course_var, *courses).grid(row=0, column=1, sticky="w")

pref_frame = tk.LabelFrame(root, text=" Preferences ", 
                           font=("Arial", 10, "bold"), 
                           padx=15, pady=10) 
pref_frame.pack(padx=20, pady=5, fill="x") 
newsletter_var = tk.IntVar() 
sms_var        = tk.IntVar() 
tk.Checkbutton(pref_frame, text="Subscribe to Newsletter", 
variable=newsletter_var).pack(anchor="w") 
tk.Checkbutton(pref_frame, text="Receive SMS Updates",     
variable=sms_var).pack(anchor="w") 

def submit(): 
    name   = name_entry.get().strip() 
    age    = age_entry.get().strip() 
    email  = email_entry.get().strip() 
    gender = gender_var.get() 
    course = course_var.get() 
  
    if not name or not age or not email: 
        messagebox.showwarning("Incomplete", "Please fill all required fields!") 
        return 
  
    if not age.isdigit(): 
        messagebox.showerror("Invalid", "Age must be a number!") 
        return 
  
    msg = (f"Registration Successful!\n\n" 
           f"Name   : {name}\n" 
           f"Age    : {age}\n" 
           f"Email  : {email}\n" 
           f"Gender : {gender}\n" 
           f"Course : {course}") 
    messagebox.showinfo("Success", msg) 

def clear(): 
    name_entry.delete(0, 'end') 
    age_entry.delete(0, 'end') 
    email_entry.delete(0, 'end') 

btn_frame = tk.Frame(root, bg="#f0f0f0") 
btn_frame.pack(pady=15) 
  
tk.Button(btn_frame, text=" Submit ", font=("Arial", 10, "bold"), 
          bg="#2E75B6", fg="white", padx=10, 
          command=submit).pack(side="left", padx=10) 
  
tk.Button(btn_frame, text=" Clear  ", font=("Arial", 10), 
          bg="#E74C3C", fg="white", padx=10, 
          command=clear).pack(side="left") 
          
root.mainloop()





