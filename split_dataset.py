import splitfolders

splitfolders.ratio("archive/PlantVillage",
                   output="plantVillage_split",
                   seed=42,
                   ratio=(0.7, 0.2, 0.1),
                   group_prefix=None)

print("Dataset split complete!")