import pandas as pd
from IPython.display import display

# Supposons que df_clean est déjà chargé.
# Si vous exécutez ce script, assurez-vous de charger vos données dans df_clean.
# Par exemple: df_clean = pd.read_csv('votre_fichier_anime.csv')

# Correction: "5+" signifie 5 ou plus, donc on utilise >= 5
animes_5_plus = df_clean[df_clean['Ecart_Note'] >= 5]
print("Animes avec un écart de note élevé (5+):")
display(animes_5_plus[['Anime', 'Note_Meilleur_Ep', 'Note_Pire_Ep', 'Ecart_Note']])

# Correction: "0-1" signifie entre 0 et 1 inclus, donc on utilise <= 1
# (en supposant que l'écart est toujours positif ou nul)
animes_0_1 = df_clean[df_clean['Ecart_Note'] <= 1]
print("\nAnimes avec un écart de note faible (0-1):")
display(animes_0_1[['Anime', 'Note_Meilleur_Ep', 'Note_Pire_Ep', 'Ecart_Note']].head(10))
