"""Figure 2: number of burns by calendar month."""
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/processed/postburn.csv", parse_dates=["BurnDate"])
burns = df[["Sitecode", "BurnDate"]].dropna().drop_duplicates()

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
counts = burns["BurnDate"].dt.month.value_counts().reindex(range(1, 13), fill_value=0)

fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(months, counts.values, color="firebrick")
ax.set_ylabel("Number of burns")
ax.set_xlabel("Month burned")
fig.tight_layout()
fig.savefig("figures/Figure_2_burns_by_month.png", dpi=200)
plt.show()