"""Figure 7: days post burn when in flower, top X species, earliest first."""
import matplotlib.pyplot as plt
import pandas as pd

X = 30

df = pd.read_csv("data/processed/postburn.csv", parse_dates=["Date", "BurnDate"])
df["DPB_calc"] = (df["Date"] - df["BurnDate"]).dt.days
fl = df[df["Phenology"].between(5, 7) & (df["DPB_calc"] >= 0)]

top = fl["Species"].value_counts().head(X).index
fl = fl[fl["Species"].isin(top)]
order = fl.groupby("Species")["DPB_calc"].median().sort_values().index
data = [fl.loc[fl["Species"] == s, "DPB_calc"] for s in order]

fig, ax = plt.subplots(figsize=(9, 0.3 * X + 1.5))
ax.boxplot(data, orientation="horizontal", tick_labels=order, showfliers=False,
           medianprops=dict(color="black", lw=2),
           boxprops=dict(color="darkorange"))
ax.invert_yaxis()
ax.set_xlabel("Days post burn when in flower")
ax.tick_params(axis="y", labelsize=8)
fig.tight_layout()
fig.savefig("figures/Figure_7_flowering_by_species.png", dpi=200)
plt.show()