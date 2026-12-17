"""Export every species in the Post Burn data to one Excel column."""
import pandas as pd

df = pd.read_csv("data/processed/postburn.csv")

species = pd.DataFrame({"Species": sorted(df["Species"].dropna().unique())})
species.to_excel("tables/species_list.xlsx", index=False)
print(f"{len(species)} species -> tables/species_list.xlsx")