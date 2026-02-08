import easyocr
reader = easyocr.Reader(['fr', 'en']) 
image_path = 'C:/Users/Cli/Downloads/e.png'
results = reader.readtext(image_path)
texte_brut = '\n'.join([result[1] for result in results])
print(texte_brut)
with open("texte_extrait.txt", "w", encoding='utf-8') as f:
    f.write(texte_brut)

print("\nLe texte a été sauvegardé dans 'texte_extrait.txt'")