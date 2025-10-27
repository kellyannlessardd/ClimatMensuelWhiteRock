# Code est ecrit avec l'aide de GitHub Copilot Version 1.372.0.
# Importer les bibliothèques nécessaires
import pandas as pd
import matplotlib.pyplot as plt

# Lire le fichier CSV dans un DataFrame pandas
csv_file = '/Users/kelly-annlessard/Desktop/projets/Climat/data/Climat-Mensuel-White-Rock-1977-2006.csv'
df = pd.read_csv(csv_file)
#  Ici est où que vous pouvez changer l'année pour laquelle vous voulez générer le graphique. Années possibles: (1977-2006)
year = 1999

# Imprimer les premiere 5 lignes du dataframe. Cette commande est utiliser pour vérifier que les données sont bien lues.
print("Premiere 5 lignes:")
print(df.head())

# Compare la valeur dans la colone "Année" avec the "year" choisie.
maskf = df['Année'] == year
# Vérifie si les valeurs de la colonne « Précip. tot. (mm) » d'un Pandas DataFrame (df) en valeurs numériques
df['Précip. tot. (mm)'] = pd.to_numeric(df['Précip. tot. (mm)'], errors='coerce')

# Filtre et prints les valeurs 'Précip. tot. (mm)' du df lorsque 'Année' est égale au "year" choisi.
print(df[df['Année'] == year]['Précip. tot. (mm)'])
avg_precip = df.loc[maskf, 'Précip. tot. (mm)'].mean()

# Filtrer les données pour l'année sélectionnée
df_year = df[df['Année'] == year]
 
# Plot 'Précip. tot. (mm)' vs 'Mois' pour l'année sélectionnée en utilisant matplotlib
# Creation d'un graphique pour l'annee selectionnée.
plt.figure(figsize=(10, 6))
plt.plot(df_year['Mois'], df_year['Précip. tot. (mm)'], marker='o')
plt.title(f"Précip. tot. (mm) by Month for {year}")
plt.xlabel('Mois')
plt.ylabel('Précip. tot. (mm)')
plt.grid(True)
plt.tight_layout()
output_png = f'/Users/kelly-annlessard/Desktop/projets/Climat/data/precip_by_month_{year}.png'

#  Sauvegarder le graphique dans un fichier
plt.savefig(output_png)
#plt.show()
plt.show()
