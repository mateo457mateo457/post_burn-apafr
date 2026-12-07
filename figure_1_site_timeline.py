"""Figure 1: burns and visits at each site, 2017-2023."""
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/processed/postburn.csv", parse_dates=["Date", "BurnDate"])
df = df.dropna(subset=["Sitecode"])

visits = df[["Sitecode", "Date"]].drop_duplicates()
burns = df[["Sitecode", "BurnDate"]].drop_duplicates()
sites = sorted(df["Sitecode"].unique(), reverse=True)
y = {s: i for i, s in enumerate(sites)}

fig, ax = plt.subplots(figsize=(10, 5))
ax.scatter(visits["Date"], visits["Sitecode"].map(y), marker="|", color="grey", s=60, label="Visit")
ax.scatter(burns["BurnDate"], burns["Sitecode"].map(y), marker="^", color="red", s=50, label="Burn")
ax.set_yticks(range(len(sites)), sites)
ax.set_xlabel("Date")
ax.legend(loc="upper left")
fig.tight_layout()
fig.savefig("figures/Figure_1_site_timeline.png", dpi=200)
plt.show()