"""Figure 3: days post burn at each visit."""
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/processed/postburn.csv")
visits = df[["Sitecode", "BurnDate", "Date", "DPB"]].dropna().drop_duplicates()

fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(visits["DPB"], bins=range(0, int(visits["DPB"].max()) + 20, 20), color="steelblue")
ax.axvline(70, color="black", linestyle="--", label="Planned limit (70 days)")
ax.set_xlabel("Days post burn")
ax.set_ylabel("Number of visits")
ax.legend()
fig.tight_layout()
fig.savefig("figures/Figure_3_days_post_burn.png", dpi=200)
plt.show()