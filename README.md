<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>OCR Text Extraction with EasyOCR</title>
</head>
<body>

<h1 align="center">📄 OCR Text Extraction using EasyOCR</h1>

<p align="center">
    <strong>Extraction automatique de texte depuis une image et sauvegarde dans un fichier texte</strong>
</p>

<hr>

<h2>📌 Description du projet</h2>
<p>
Ce projet est une application simple et efficace de <strong>reconnaissance optique de caractères (OCR)</strong>
utilisant la bibliothèque <strong>EasyOCR</strong>.
Il permet d’extraire automatiquement le texte présent dans une image et de le sauvegarder
dans un fichier <code>.txt</code>.
</p>

<hr>

<h2>✨ Fonctionnalités</h2>
<ul>
    <li>🖼️ Lecture d’une image depuis un chemin local</li>
    <li>🔍 Détection et reconnaissance du texte</li>
    <li>🌍 Support des langues <strong>Français</strong> et <strong>Anglais</strong></li>
    <li>📝 Affichage du texte extrait dans le terminal</li>
    <li>💾 Sauvegarde automatique dans un fichier texte</li>
</ul>

<hr>

<h2>🛠️ Technologies utilisées</h2>
<ul>
    <li>Python 3</li>
    <li>EasyOCR</li>
    <li>PyTorch (backend EasyOCR)</li>
</ul>

<hr>

<h2>📂 Structure du projet</h2>
<pre>
ocr-easyocr/
│
├── image.png
├── main.py
├── texte_extrait.txt
└── README.html
</pre>

<hr>

<h2>⚙️ Installation</h2>
<ol>
    <li>Cloner le dépôt :
        <pre>git clone https://github.com/lynda/ocr-easyocr.git</pre>
    </li>
    <li>Accéder au dossier :
        <pre>cd ocr-easyocr</pre>
    </li>
    <li>Installer EasyOCR :
        <pre>pip install easyocr</pre>
    </li>
</ol>

<hr>

<h2>▶️ Utilisation</h2>
<p>Modifier le chemin de l’image dans le script :</p>

<pre>
image_path = 'C:/Users/Cli/Downloads/e.png'
</pre>

<p>Lancer le programme :</p>

<pre>
python main.py
</pre>

<p>Résultat :</p>
<ul>
    <li>Le texte extrait s’affiche dans le terminal</li>
    <li>Le fichier <code>texte_extrait.txt</code> est généré automatiquement</li>
</ul>

<hr>

<h2>📈 Améliorations futures</h2>
<ul>
    <li>Support d’autres langues (arabe, espagnol, etc.)</li>
    <li>Détection de zones avec bounding boxes</li>
    <li>Interface graphique</li>
    <li>OCR en temps réel via caméra</li>
</ul>

<hr>

<h2>👩‍💻 Auteur</h2>
<p>
<strong>Lynda Nacef</strong><br>
Passionnée de Vision par Ordinateur & Intelligence Artificielle
</p>

<hr>

<h2>📜 Licence</h2>
<p>
Ce projet est sous licence MIT – libre d’utilisation et de modification.
</p>

</body>
</html>
