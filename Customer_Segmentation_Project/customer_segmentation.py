# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# Step 1: Load the dataset
data = pd.read_csv("Mall_Customers.csv")

# Step 2: Show dataset information
print("First 5 Rows of Dataset:")
print(data.head())

print("\nDataset Information:")
print(data.info())

print("\nStatistical Summary:")
print(data.describe())

# Step 3: Check missing values
print("\nMissing Values:")
print(data.isnull().sum())

# Step 4: Data Preprocessing (remove missing values)
data = data.dropna()

