import pandas as pd
import numpy as np
from faker import Faker

# Initialize Faker for generating fake names and cities
fake = Faker()

# Generate data
num_rows = 200
data = {
    'client': [fake.name() for _ in range(num_rows)],
    'city': [fake.city() for _ in range(num_rows)],
    'goods_sold': np.random.randint(1, 100, size=num_rows),
    'sell_date': pd.to_datetime(np.random.choice(pd.date_range('2023-01-01', '2025-12-31'), size=num_rows))
}

# Create DataFrame
df = pd.DataFrame(data)
print("Mean:", df["goods_sold"].mean())
print("Median:", df["goods_sold"].median())
print("Min:", df["goods_sold"].min())
print("Max:", df["goods_sold"].max())
import matplotlib.pyplot as plt

# Histogram erstellen
plt.hist(df["goods_sold"], bins=10, color="skyblue", edgecolor="black")

# Achsen und Titel
plt.title("Distribution of Goods Sold")
plt.xlabel("Goods Sold")
plt.ylabel("Frequency")

# Diagram anzeigen
plt.show()
