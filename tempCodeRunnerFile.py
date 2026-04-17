'''
This program reads health_data.csv,
adds BMI and Health_Status columns.
'''

import pandas as pd
import numpy as np

try:
    df = pd.read_csv("health_data.csv")
except FileNotFoundError:
    print("Error: health_data.csv not found. Please check the file path.")
    exit()


df['BMI'] = df['weight'] / (df['height'] ** 2).replace(0, np.nan)


bins = [0, 18.5, 25, 30, 35, float('inf')]
labels = ["Underweight", "Healthy", "Overweight", "High Risk", "Critical"]

df['Health_Status'] = pd.cut(df['BMI'], bins=bins, labels=labels, right=False)


print("Updated Data Preview:")
print(df.head())


df.to_csv("updated_health_data.csv", index=False)
print("\nSuccess: 'updated_health_data.csv' has been created.")