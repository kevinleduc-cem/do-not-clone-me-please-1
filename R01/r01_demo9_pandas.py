import pandas as pd

donnees = {
    "Symbole": ["H", "He", "Li", "Be", "B", "C", "N", "O"],
    "Nom": ["Hydrogène", "Hélium", "Lithium", "Béryllium", "Bore", "Carbone", "Azote", "Oxygène"],
    "Masse_Atomique": [1.008, 4.0026, 6.94, 9.0122, 10.81, 12.011, 14.007, 15.999],
    "Type": ["Non-métal", "Gaz noble", "Métal alcalin", "Métal alcalino-terreux", "Métalloïde", "Non-métal", "Non-métal", "Non-métal"]
}
df = pd.DataFrame(donnees)
print("Tableau des éléments :")
print(df)

# Filtrer et trier : les non-métaux de plus de 9 u, triés par nom
non_metaux = df[df["Type"] == "Non-métal"]
non_metaux = non_metaux[non_metaux["Masse_Atomique"] > 9]
non_metaux = non_metaux.sort_values(by="Nom")
print("\nNon-métaux de plus de 9 u, triés par nom :")
print(non_metaux)

# Statistiques par type
stats = df.groupby("Type")["Masse_Atomique"].agg(["min", "max", "count"])
print("\nStatistiques de la masse atomique par type :")
print(stats)
