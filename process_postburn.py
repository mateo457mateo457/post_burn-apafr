import matplotlib.pyplot as plt

cells = pct.astype(str).replace("0", "")
cells["n"] = pct["n"].map("{:,}".format)

fig, ax = plt.subplots(figsize=(11, 10))
ax.axis("off")
t = ax.table(cellText=cells.values,
             rowLabels=cells.index,
             colLabels=["n"] + [f"Code {c}" for c in pct.columns[1:]],
             loc="center", cellLoc="center")
t.auto_set_font_size(False)
t.set_fontsize(8)
t.scale(1, 1.3)
for (r, c), cell in t.get_celld().items():
    if r == 0:
        cell.set_facecolor("#dddddd")
fig.tight_layout()
fig.savefig("figures/Table_phenology_by_species.png", dpi=200)
plt.show()