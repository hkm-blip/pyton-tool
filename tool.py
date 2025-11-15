import datetime

def generate_file(title: str, content: str, filename: str = None):
    if filename is None:
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{title.replace(' ', '_')}_{timestamp}.txt"
    
    file_content = f"=== {title} ===\n\n{content}\n\n--- Généré automatiquement ---"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(file_content)

    print(f"📁 Fichier généré : {filename}")

# Exemple d’utilisation
generate_file(
    title="Mon texte automatique",
    content="Ceci est un texte généré automatiquement par ton tool Python !"
)

input("Appuie sur Entrée pour fermer...")
