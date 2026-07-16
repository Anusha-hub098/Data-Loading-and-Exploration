# ==============================
# Import Required Library
# ==============================

import pandas as pd


# ==============================
# Create Dataset
# ==============================

def create_dataset():
    """
    Creates and returns the student performance dataset.
    """

    data = {
        "Student_ID": [101,102,103,104,105,106,107,108,109,110],
        "Student_Name": [
            "Akhil","Rahul","Priya","Sneha","Kiran",
            "Ravi","Anjali","Sai","Divya","Arjun"
        ],
        "Hours_Studied": [2,4,3,6,5,7,8,9,1,10],
        "Attendance(%)": [72,80,75,88,82,90,95,97,65,99],
        "Exam_Score": [40,52,48,70,65,78,85,90,35,96]
    }

    return pd.DataFrame(data)


# ==============================
# Explore Dataset
# ==============================

def explore_data(df):

    print("="*60)
    print("STUDENT PERFORMANCE DATASET")
    print("="*60)

    print("\nComplete Dataset\n")
    print(df)

    print("\n" + "="*60)
    print("First Five Records")
    print("="*60)
    print(df.head())

    print("\n" + "="*60)
    print("Last Five Records")
    print("="*60)
    print(df.tail())

    print("\n" + "="*60)
    print("Dataset Information")
    print("="*60)
    print(df.info())

    print("\n" + "="*60)
    print("Missing Values")
    print("="*60)
    print(df.isnull().sum())

    print("\n" + "="*60)
    print("Statistical Summary")
    print("="*60)
    print(df.describe())

    print("\n" + "="*60)
    print("Column Names")
    print("="*60)
    print(df.columns.tolist())

    print("\n" + "="*60)
    print("Data Types")
    print("="*60)
    print(df.dtypes)

    print("\n" + "="*60)
    print("Dataset Shape")
    print("="*60)
    print(f"Rows    : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")


# ==============================
# Main Function
# ==============================

def main():

    df = create_dataset()

    explore_data(df)


if __name__ == "__main__":
    main()