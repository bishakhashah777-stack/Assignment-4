import os
import pandas as pd
import matplotlib.pyplot as plt

path = "health_data.csv"

# 1. Check if file exists AND is not empty
if os.path.exists(path):
    if os.stat(path).st_size > 0:
        print("File found and contains data. Loading...")
        df = pd.read_csv(path)
        
        # 2. Basic processing (only if columns exist)
        if not df.empty:
            print("Columns found:", df.columns.tolist())
            
            if 'gender' in df.columns:
                df['gender_num'] = df['gender'].str.upper().map({'M': 1, 'F': 0})

            # 3. Plotting Weight vs Height
            plt.figure(figsize=(8, 5))
            plt.scatter(df['weight'], df['height'], color='blue')
            plt.title("Weight vs Height")
            plt.xlabel("Weight")
            # Using the degree symbol or standard text is fine for labels
            plt.ylabel("Height") 
            plt.grid(True)
            plt.show()
    else:
        print(f"Error: The file '{path}' is empty. Please add your data to it and save.")
else:
    print(f"Error: Could not find '{path}'.")