import tkinter as tk
from tkinter import messagebox, filedialog

root = tk.Tk()
root.title("Notes Manager")
root.geometry("600x400")

text_area = tk.Text(root, font=("Arial", 12))
text_area.pack(expand=True, fill="both", padx=10, pady=10)

def save_note():
    content = text_area.get("1.0", tk.END)

    if content.strip() == "":
        messagebox.showwarning("Warning", "Note is empty")
        return
    
    file = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt")])
    if file:
        with open(file, "w") as f:
            f.write(content)
        messagebox.showinfo("Success", "Note saved successfully.")

def load_note():
    file = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    if file:
        with open(file, "r") as f:
            content = f.read()
        text_area.delete("1.0", tk.END)
        text_area.insert(tk.END, content)
 
def clear_note(): 
    text_area.delete("1.0", tk.END) 

button_frame = tk.Frame(root)
button_frame.pack(pady=5)

tk.Button(button_frame, 
          text="Save", 
          command=save_note).pack(side="left", padx=5) 
  
tk.Button(button_frame, 
          text="Load", 
          command=load_note).pack(side="left", padx=5) 
  
tk.Button(button_frame, 
          text="Clear", 
          command=clear_note).pack(side="left", padx=5) 

root.mainloop()