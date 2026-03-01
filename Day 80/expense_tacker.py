import tkinter as tk
import logging
import os
import json
from tkinter import messagebox
from dataclasses import dataclass, asdict

logging.basicConfig( 
    level=logging.DEBUG, 
    format='%(asctime)s - %(levelname)s - %(message)s', 
    handlers=[ 
        logging.FileHandler('expense_tracker.log'), 
        logging.StreamHandler() 
    ] 
) 

logger = logging.getLogger(__name__)

@dataclass
class Expense:
    title: str
    amount: float

root = tk.Tk() 
root.title('Expense Tracker Pro') 
root.geometry('500x550') 
root.resizable(False, False) 

expenses: list[Expense] = []
DATA_FILE: str = 'expenses.json' 

input_frame = tk.Frame(root) 
input_frame.pack(pady=10) 
  
list_frame = tk.Frame(root) 
list_frame.pack() 
  
button_frame = tk.Frame(root) 
button_frame.pack(pady=10) 

tk.Label(input_frame, text="Title").grid(row=0, column=0, padx=5)
title_entry = tk.Entry(input_frame)
title_entry.grid(row=0, column=1, padx=5)
  
tk.Label(input_frame, text='Amount').grid(row=1, column=0, padx=5) 
amount_entry = tk.Entry(input_frame) 
amount_entry.grid(row=1, column=1, padx=5) 

expense_list = tk.Listbox(list_frame, width=50, height=15) 
expense_list.pack() 
 
total_label = tk.Label(root, text='Total: Rs.0', font=('Arial', 12)) 
total_label.pack(pady=5) 

def update_total() -> None: 
    total: float = sum(exp.amount for exp in expenses) 
    total_label.config(text=f'Total: Rs.{total:.2f}') 
    logger.debug(f'Total updated: {total:.2f}') 

 
def save_data() -> None: 
    with open(DATA_FILE, 'w') as f: 
        json.dump([asdict(exp) for exp in expenses], f, indent=2) 
    logger.debug(f'Data saved to {DATA_FILE}') 

def load_data() -> None: 
    global expenses 
    if os.path.exists(DATA_FILE): 
        with open(DATA_FILE, 'r') as f: 
            raw: list[dict] = json.load(f)
        expenses = [Expense(**item) for item in raw] 
        for exp in expenses: 
            expense_list.insert(tk.END, f'{exp.title} - Rs.{exp.amount}') 
        update_total() 
        logger.info(f'Loaded {len(expenses)} expenses from file') 
    else: 
        logger.warning(f'{DATA_FILE} not found, starting fresh') 

 
def add_expense() -> None: 
    title: str  = title_entry.get().strip() 
    amount_str: str = amount_entry.get().strip() 
  
    if not title or not amount_str: 
        logger.warning('Add attempted with empty fields') 
        messagebox.showerror('Error', 'All fields required') 
        return 
  
    try: 
        amount: float = float(amount_str) 
    except ValueError: 
        logger.error(f'Invalid amount entered: {amount_str}') 
        messagebox.showerror('Error', 'Amount must be numeric') 
        return 
  
    expense = Expense(title=title, amount=amount) 
    expenses.append(expense) 
  
    expense_list.insert(tk.END, f'{title} - Rs.{amount}') 
    update_total() 
    save_data() 
  
    title_entry.delete(0, tk.END) 
    amount_entry.delete(0, tk.END) 
    logger.info(f'Expense added: {title} - Rs.{amount}') 
 
def delete_expense() -> None: 
    selected = expense_list.curselection() 
    if not selected: 
        messagebox.showwarning('Warning', 'Select an expense') 
        return 
  
    index: int = selected[0] 
    deleted = expenses.pop(index) 
    expense_list.delete(index) 
    update_total() 
    save_data() 
    logger.info(f'Expense deleted: {deleted.title} - Rs.{deleted.amount}') 

tk.Button(button_frame, text='Add Expense', 
          command=add_expense).pack(side='left', padx=5) 
  
tk.Button(button_frame, text='Delete Selected', 
          command=delete_expense).pack(side='left', padx=5) 

logger.info('Expense Tracker Pro started') 
load_data() 

root.mainloop()