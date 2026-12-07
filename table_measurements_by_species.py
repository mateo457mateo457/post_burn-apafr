"""Table: number of stem, leaf and culm measurements, top 30 species."""
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/processed/postburn.csv")
top = df["Species"].value_counts().head(30).index

t = (df[df["Species"].isin(top)]
       .groupby("Species")[["StemLength", "LeafLength", "Culms"]].count()
       .reindex(top))
t.insert(0, "Plants", df["Species"].value_counts().reindex(top))
t.columns = ["Plants", "Stem", "Leaf", "Culms"]
t.to_csv("tables/measurements_by_species.csv")

cells = t.map("{:,}".format).replace("0", "")
fig, ax = plt.subplots(figsize=(8, 10))
ax.axis("off")
tb = ax.table(cellText=cells.values, rowLabels=cells.index,
              colLabels=cells.columns, loc="center", cellLoc="center")
tb.auto_set_font_size(False)
tb.set_fontsize(8)
tb.scale(1, 1.3)
for (r, c), cell in tb.get_celld().items():
    if r == 0:
        cell.set_facecolor("#dddddd")
fig.tight_layout()
fig.savefig("figures/Table_measurements_by_species.png", dpi=200)
plt.show()