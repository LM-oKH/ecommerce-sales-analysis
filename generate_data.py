import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
n = 9000

products = {
    "Electronics": ["Headphones", "Smart watch", "Tablet", "Bluetooth speaker"],
    "Clothing": ["T-shirt", "Jeans", "Jacket", "Sneakers"],
    "Home": ["Desk lamp", "Office chair", "Kettle", "Bedding set"],
    "Sports": ["Yoga mat", "Dumbbell set", "Backpack", "Water bottle"],
    "Beauty": ["Face cream", "Shampoo", "Perfume", "Makeup set"],
}
category_price = {"Electronics": 420, "Clothing": 55, "Home": 110,
                  "Sports": 80, "Beauty": 32}
return_rate = {"Electronics": 0.12, "Clothing": 0.22, "Home": 0.08,
               "Sports": 0.10, "Beauty": 0.05}

category = rng.choice(list(products), n, p=[0.24, 0.30, 0.18, 0.16, 0.12])
product = [rng.choice(products[c]) for c in category]
region = rng.choice(["North", "South", "East", "West"], n,
                    p=[0.32, 0.27, 0.23, 0.18])

month_weights = np.array([0.070, 0.065, 0.075, 0.075, 0.080, 0.078,
                          0.082, 0.085, 0.088, 0.095, 0.115, 0.092])
month = rng.choice(range(1, 13), n, p=month_weights / month_weights.sum())
day = rng.integers(1, 29, n)
order_date = pd.to_datetime({"year": 2025, "month": month, "day": day})

customer_weights = 1 + (rng.random(6000) < 0.15) * 3
customer_id = rng.choice(range(1, 6001), n,
                         p=customer_weights / customer_weights.sum())

quantity = rng.choice([1, 2, 3, 4], n, p=[0.62, 0.24, 0.09, 0.05])
unit_price = np.round([rng.lognormal(np.log(category_price[c]), 0.45)
                       for c in category], 2)
discount = rng.choice([0, 0.10, 0.20, 0.30], n, p=[0.55, 0.25, 0.13, 0.07])
revenue = np.round(quantity * unit_price * (1 - discount), 2)
returned = rng.random(n) < np.array([return_rate[c] for c in category]) + discount * 0.10

df = pd.DataFrame({
    "order_id": range(1, n + 1),
    "order_date": order_date,
    "customer_id": customer_id,
    "region": region,
    "category": category,
    "product": product,
    "quantity": quantity,
    "unit_price": unit_price,
    "discount": discount,
    "revenue": revenue,
    "returned": returned,
})
df = df.sort_values("order_date").reset_index(drop=True)
df["order_id"] = range(1, n + 1)
df.to_csv("data/orders.csv", index=False)
print(df.shape)
print(df.head())
