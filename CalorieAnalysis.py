import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("calories.csv")

# Basic cleaning
df = df.dropna()

# Duration vs Calories
plt.scatter(df["Duration"], df["Calories"])
plt.title("Duration vs Calories Burned")
plt.xlabel("Duration (minutes)")
plt.ylabel("Calories")
plt.show()

# Heart Rate vs Calories
plt.scatter(df["Heart_Rate"], df["Calories"])
plt.title("Heart Rate vs Calories Burned")
plt.xlabel("Heart Rate (bpm)")
plt.ylabel("Calories")
plt.savefig("heartrate_vs_calories.png")  # saves image
plt.show()

