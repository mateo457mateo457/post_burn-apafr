"""Figure 4: top 30 species by number of measurements."""
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/processed/postburn.csv")

top = (df.groupby("Species")
         .agg(measurements=("OBSERVATION_ID", "size"),
              sites=("Sitecode", "nunique"))
         .sort_values("measurements", ascending=False)
         .head(30))
top.to_csv("tables/top30_species.csv")

fig, ax = plt.subplots(figsize=(8, 9))
ax.barh(top.index[::-1], top["measurements"][::-1], color="seagreen")
for i, (n, s) in enumerate(zip(top["measurements"][::-1], top["sites"][::-1])):
    ax.text(n, i, f" {s}", va="center", fontsize=8)
ax.set_xlabel("Number of measurements (number of sites at bar end)")
fig.tight_layout()
fig.savefig("figures/Figure_4_top_species.png", dpi=200)
plt.show()