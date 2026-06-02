import os
import pandas as pd
import numpy as np


def verify_user(ic_number, password):
    """Verify if IC number is valid and the password matches last 4 digits"""
    if len(ic_number) == 12 and ic_number.isdigit():
        expected_password = ic_number[-4:]
        if password == expected_password:
            return True
    return False


def calculate_tax(income, tax_relief):
    """Calculate tax payable based on tax rates"""
    taxable_income = np.maximum(0, income - tax_relief)
    if taxable_income <= 0:
        return 0.0

    if taxable_income <= 5000:
        tax = 0
    elif taxable_income <= 20000:
        tax = (taxable_income - 5000) * 0.01
    elif taxable_income <= 35000:
        tax = 150 + (taxable_income - 20000) * 0.03
    elif taxable_income <= 50000:
        tax = 600 + (taxable_income - 35000) * 0.08
    elif taxable_income <= 70000:
        tax = 1800 + (taxable_income - 50000) * 0.13
    elif taxable_income <= 100000:
        tax = 4400 + (taxable_income - 70000) * 0.21
    else:
        tax = 10700 + (taxable_income - 100000) * 0.24

    return round(tax, 2)


def save_to_csv(data, filename):
    """Save user data to CSV file """
    df_new = pd.DataFrame([data])


def read_from_csv(filename):
    """Read data from CSV file"""
    if os.path.exists(filename):
        return pd.read_csv(filename)
    return None