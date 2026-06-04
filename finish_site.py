import re
import os
import glob

# Nettoyage des anciens fichiers
junk_files = ['téléchargement.html', 'téléchargement.svg', 'earth_thumb.png', 'logo_48.png', 'marker-icon.png']
for jf in junk_files:
    if os.path.exists(jf):
        os.remove(jf)

# Texte des pages légales
pages = {
    'mentions-legales': {
        'filename': 'mentions-legales.html',
        'title': "Mentions légales — Maître Laurence Rouzeau",
        'h1': "Mentions légales",
        'num': '',
        'lead': "Informations légales concernant l'éditeur du site et les conditions d'utilisation.",
        'content': """
        <div class="prose reveal">
            <h2>Éditeur du site</h2>
            <p>Maître Laurence Rouzeau, Avocat au Barreau de l'Essonne.<br>
            Cabinet situé au 124 Grande Rue, 91290 Arpajon.<br>
            SIRET : [À compléter]<br>
            TVA Intracommunautaire : [À compléter]</p>

            <h2>Directeur de la publication</h2>
            <p>Maître Laurence Rouzeau.</p>

            <h2>Hébergement</h2>
            <p>Ce site est hébergé par [Nom de l'hébergeur], [Adresse de l'hébergeur].</p>

            <h2>Propriété intellectuelle</h2>
            <p>L'ensemble de ce site relève de la législation française et internationale sur le droit d'auteur et la propriété intellectuelle. Tous les droits de reproduction sont réservés.</p>
            
            <h2>Règlement des litiges</h2>
            <p>Conformément aux dispositions des articles L.612-1 et suivants du Code de la consommation, vous avez la possibilité, en cas de litige, de recourir gratuitement au Médiateur de la consommation de la profession d’avocat :<br>
            Médiateur de la consommation de la profession d’avocat<br>
            180 boulevard Haussmann, 75008 Paris<br>
            E-mail : mediateur-conso@mediateur-consommation-avocat.fr</p>
        </div>
        """
    },
    'confidentialite': {
        'filename': 'confidentialite.html',
        'title': "Politique de confidentialité — Maître Laurence Rouzeau",
        'h1': "Politique de<br>confidentialité",
        'num': '',
        'lead': "Informations concernant la gestion de vos données personnelles (RGPD).",
        'content': """
        <div class="prose reveal">
            <h2>Collecte des données</h2>
            <p>Dans le cadre de l'utilisation de ce site et de ses formulaires de contact, des données personnelles peuvent être collectées. Ces données sont destinées exclusivement au Cabinet de Maître Laurence Rouzeau pour le traitement de votre demande.</p>

            <h2>Finalité du traitement</h2>
            <p>Les informations recueillies font l'objet d'un traitement informatique destiné à répondre à vos messages et demandes de rendez-vous. Le destinataire des données est Maître Laurence Rouzeau et son secrétariat.</p>

            <h2>Vos droits (RGPD)</h2>
            <p>Conformément à la loi "informatique et libertés" du 6 janvier 1978 modifiée et au Règlement Général sur la Protection des Données (RGPD), vous bénéficiez d'un droit d'accès, de rectification, de portabilité et d'effacement de vos données, ou encore de limitation du traitement.<br>
            Vous pouvez également, pour des motifs légitimes, vous opposer au traitement des données vous concernant.<br>
            Pour exercer vos droits, merci de contacter le cabinet à l'adresse : avocate@laurencerouzeau.fr.</p>

            <h2>Cookies</h2>
            <p>Ce site n'utilise pas de cookies de ciblage publicitaire. Seuls des cookies techniques strictement nécessaires au bon fonctionnement du site peuvent être déposés sur votre navigateur.</p>
        </div>
        """
    }
}

# Utiliser divorce-separation comme base
with open('divorce-separation.html', 'r', encoding='utf-8') as f:
    template = f.read()

for key, data in pages.items():
    content = template
    
    # Nettoyer les éléments non nécessaires (bannière image, etc.)
    content = re.sub(r'<div class="page-banner reveal">.*?</div>', '', content, flags=re.DOTALL)
    content = re.sub(r'<!-- Autres domaines -->.*?(?=<footer>)', '', content, flags=re.DOTALL)
    
    # Remplacer titre, h1, lead
    content = re.sub(r'<title>.*?</title>', f'<title>{data["title"]}</title>', content)
    content = re.sub(r'<span class="bignum reveal">01</span>', '', content)
    content = re.sub(r'<h1 class="reveal" data-d="1">Divorce<br>& séparation</h1>', f'<h1 class="reveal" data-d="1">{data["h1"]}</h1>', content)
    content = re.sub(r'<p class="lead reveal" data-d="2">.*?</p>', f'<p class="lead reveal" data-d="2">{data["lead"]}</p>', content)
    content = re.sub(r'<span>Divorce & séparation</span>', f'<span>{data["h1"].replace("<br>", " ")}</span>', content)
    
    # Remplacer le contenu principal
    content = re.sub(r'<div class="article-grid">.*?(?=<section class="sec"|</section>)', f'<div class="article-grid" style="grid-template-columns:1fr;">{data["content"]}</div>\n</div>', content, flags=re.DOTALL)
    
    with open(data["filename"], 'w', encoding='utf-8') as f:
        f.write(content)

# Mettre à jour les liens dans tous les fichiers HTML
all_html = glob.glob('*.html')
for file in all_html:
    with open(file, 'r', encoding='utf-8') as f:
        html = f.read()
    
    html = html.replace('<a href="#">Mentions légales</a>', '<a href="mentions-legales.html">Mentions légales</a>')
    html = html.replace('<a href="#">Confidentialité</a>', '<a href="confidentialite.html">Confidentialité</a>')
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(html)

print("Pages légales créées, liens réparés et anciens fichiers supprimés.")
