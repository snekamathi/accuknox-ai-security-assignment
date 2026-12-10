import matplotlib.pyplot as plt
import pandas as pd
import requests

url = "https://6b18f823024dcaf4a4c1a38f.mockapi.io/api/v1/students"
data = requests.get(url).json()

df = pd.DataFrame(data)[["Name", "Marks"]]
df["Name"] = df["Name"].str.strip()

print(df)
print("Average Marks:", df["Marks"].mean())

# Bar chart
plt.figure(figsize=(14, 5))
plt.bar(df["Name"], df["Marks"])
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.title("Student Test Scores")
plt.xticks(rotation=90)
plt.show()
