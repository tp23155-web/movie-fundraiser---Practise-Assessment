import tkinter as tk
from tkinter import ttk, messagebox
# Program constants:



def check_age(age):
    CHILD_PRICE = 7.50
    ADULT_PRICE = 10.50
    SENIOR_PRICE = 6.50
    '''
    checks if user has inputted valid data, cannot be less than 12 or greater than 114, and must be an integer
   
    '''
    if isinstance(age, float):
        return -1
    try:
        new_age = int(age)
    except ValueError:
        messagebox.showerror("Error", "Please enter an integer (ie: a number which does not have a decimal part).")
        return -1
    if new_age < 12:
        messagebox.showerror("Error", "This customer is too young.")
        return -1
    elif new_age > 114:
        messagebox.showerror("Error", "This customer is too old.")
        return -1
    elif new_age < 16:
        return CHILD_PRICE
    elif new_age < 65:
        return ADULT_PRICE
    else:
        return SENIOR_PRICE