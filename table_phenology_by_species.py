"""Figure 5: share of each phenology code for the top 30 species."""
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/processed/postburn.csv")
top = df["Species"].value_counts().head(30).index

share = (pd.crosstab(df["Species"], df["Phenology"], normalize="index")
           .reindex(top))

fig, ax = plt.subplots(figsize=(9, 9))
im = ax.imshow(share, cmap="Greens", aspect="auto", vmin=0, vmax=1)
ax.set_xticks(range(share.shape[1]), share.columns)
ax.set_yticks(range(share.shape[0]), share.index)
ax.set_xlabel("Phenology code")
fig.colorbar(im, ax=ax, label="Share of measurements")
fig.tight_layout()
fig.savefig("figures/Figure_5_phenology_by_species.png", dpi=200)
plt.show()