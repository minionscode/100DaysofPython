# import tkinter as tk

# root = tk.Tk()
# root.title("My First GUI")
# root.geometry("400x300")
# label = tk.Label(root, text="Hello World", font=("Arial", 16))

# label.pack()

# def say_hello():
#     print("Hello!")

# button = tk.Button(root, text="Click me", command=say_hello)
# button.pack()

# entry = tk.Entry(root)
# entry.pack()

# # text = entry.get() # jab humne program run kia to problem ye hui usne run krte hi function ko call lagadi to abhi humare text me koi bhi value ni hai
# # print(text)

# def get_text():
#     text = entry.get()
#     print(text)

# button1 = tk.Button(root, text="Print input text", command=get_text)
# button1.pack()

# root.mainloop()

import tkinter as tk

def show_name():
    name = entry.get()
    label.config(text = f"Hello {name}")

root = tk.Tk()
root.geometry("400x300")

entry = tk.Entry(root)
entry.pack()

button = tk.Button(root, text="Greet", command=show_name)
button.pack()

label = tk.Label(root, text="")
label.pack()

root.mainloop()