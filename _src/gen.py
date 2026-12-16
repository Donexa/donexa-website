"""Builds donexa.org in French (default) and English from the page bodies in main/.
Usage: python -I gen.py <main_dir> <site_repo>"""
import os, re, sys

MAIN, SITE = sys.argv[1], sys.argv[2]
V = '5'  # asset version (bump when site.css / site.js change)

EN_PATH = {
    '/': '/en/',
    '/opencarenet/': '/en/opencarenet/',
    '/opencarenet/manuel-formateur/': '/en/opencarenet/trainer-manual/',
    '/opencarenet/test/': '/en/opencarenet/test/',
    '/spt-niger/': '/en/spt-niger/',
    '/spt-niger/confidentialite/': '/en/spt-niger/privacy/',
}

def en_links(html):
    def sub(m):
        path, frag = m.group(1), m.group(2) or ''
        return f'href="{EN_PATH.get(path, path)}{frag}"'
    return re.sub(r'href="(/[^"#]*)(#[^"]*)?"', sub, html)

def read(name):
    return open(os.path.join(MAIN, name), encoding='utf8').read().rstrip('\n')

T = {
    'fr': dict(skip='Aller au contenu', home='Donexa, accueil', main='Principal', menu='Menu',
               langs='Langue', other='English', rights='© Donexa. Tous droits réservés.',
               tagline='Des applications mobiles hors ligne pour les agents de santé et les programmes de santé.',
               products='Produits', guides='Guides OpenCareNet', manual='Manuel du formateur', test='Guide de test',
               privacy='Confidentialité', follow='Suivez-nous :'),
    'en': dict(skip='Skip to content', home='Donexa, home', main='Main', menu='Menu',
               langs='Language', other='Français', rights='© Donexa. All rights reserved.',
               tagline='Offline-first mobile apps for health workers and health programmes.',
               products='Products', guides='OpenCareNet guides', manual='Trainer manual', test='Test guide',
               privacy='Privacy', follow='Follow us:'),
}

PAGES = [
    dict(key='home', fr='/', sub={'fr': 'Pour un monde organisé', 'en': 'For an organized world'},
         title={'fr': 'Donexa | Des outils numériques pour les agents de santé', 'en': 'Donexa | Digital tools for health workers'},
         desc={'fr': "Donexa conçoit des applications mobiles hors ligne qui guident les agents de santé dans les soins et transforment leur travail en données fiables : OpenCarenet au Burundi et SPT au Niger.",
               'en': 'Donexa builds offline-first mobile apps that guide health workers through care and turn their work into reliable data: OpenCarenet in Burundi and SPT in Niger.'},
         nav={'fr': [('#about', 'Ce que nous faisons'), ('#work', 'Nos domaines'), ('#products', 'Produits'), ('#services', 'Services'), ('#partners', 'Partenaires'), ('btn:#contact', 'Nous contacter')],
              'en': [('#about', 'What we do'), ('#work', 'Our focus'), ('#products', 'Products'), ('#services', 'Services'), ('#partners', 'Partners'), ('btn:#contact', 'Contact us')]},
         home=True),
    dict(key='ocn', fr='/opencarenet/', sub={'fr': 'OpenCarenet CHE', 'en': 'OpenCarenet CHE'},
         title={'fr': 'OpenCarenet CHE | Présentation et règles de confidentialité | Donexa', 'en': 'OpenCarenet CHE | App details and privacy policy | Donexa'},
         desc={'fr': "OpenCarenet CHE : une application hors ligne pour les agents de santé communautaire. Présentation, guides et règles de confidentialité.",
               'en': 'OpenCarenet CHE: an offline-first app for community health workers. App details, guides and privacy policy.'},
         nav={'fr': [('#features', 'Fonctions'), ('#guides', 'Guides'), ('#details', 'Détails'), ('#privacy-policy', 'Confidentialité'), ('btn:https://play.google.com/store/apps/details?id=org.donexa.opencarenet&amp;hl=fr', 'Google Play')],
              'en': [('#features', 'Features'), ('#guides', 'Guides'), ('#details', 'App details'), ('#privacy-policy', 'Privacy policy'), ('btn:https://play.google.com/store/apps/details?id=org.donexa.opencarenet&amp;hl=en-US', 'Google Play')]}),
    dict(key='manual', fr='/opencarenet/manuel-formateur/', sub={'fr': 'OpenCarenet CHE', 'en': 'OpenCarenet CHE'},
         title={'fr': 'Manuel du formateur : Malariya Pi dans OpenCareNet | Donexa', 'en': 'Trainer manual: Malariya Pi in OpenCareNet | Donexa'},
         desc={'fr': "Manuel du formateur : le test de paludisme assisté par l'IA (Malariya Pi) dans OpenCareNet, pas à pas, les résultats, les tableaux de bord, la synchronisation et le dépannage.",
               'en': "Trainer manual: the AI-assisted malaria test (Malariya Pi) in OpenCareNet, step by step, results, dashboards, synchronisation and troubleshooting."},
         nav={'fr': [('/opencarenet/', "L'application"), ('cur:/opencarenet/manuel-formateur/', 'Manuel du formateur'), ('/opencarenet/test/', 'Guide de test')],
              'en': [('/opencarenet/', 'The app'), ('cur:/opencarenet/manuel-formateur/', 'Trainer manual'), ('/opencarenet/test/', 'Test guide')]}),
    dict(key='test', fr='/opencarenet/test/', sub={'fr': 'OpenCarenet CHE', 'en': 'OpenCarenet CHE'},
         title={'fr': 'Guide de test : OpenCareNet et Malariya Pi | Donexa', 'en': 'Test guide: OpenCareNet and Malariya Pi | Donexa'},
         desc={'fr': "Comment installer la version de test d'OpenCareNet sur Google Play, tester le test de paludisme assisté par l'IA (Malariya Pi) et envoyer vos retours.",
               'en': "How to install the OpenCareNet test version from Google Play, test the AI-assisted malaria test (Malariya Pi) and send feedback."},
         nav={'fr': [('/opencarenet/', "L'application"), ('/opencarenet/manuel-formateur/', 'Manuel du formateur'), ('cur:/opencarenet/test/', 'Guide de test')],
              'en': [('/opencarenet/', 'The app'), ('/opencarenet/manuel-formateur/', 'Trainer manual'), ('cur:/opencarenet/test/', 'Test guide')]}),
    dict(key='spt', fr='/spt-niger/', sub={'fr': 'SPT Niger', 'en': 'SPT Niger'},
         title={'fr': 'SPT Niger | Stratégies plainte-traitement | Donexa', 'en': 'SPT Niger | Complaint-to-treatment strategies | Donexa'},
         desc={'fr': "SPT Niger guide les agents de santé de la plainte du patient jusqu'au traitement, une question à la fois, entièrement hors ligne.",
               'en': "SPT Niger guides health workers from the patient's complaint to the treatment, one question at a time, fully offline."},
         nav={'fr': [('#fonctionnement', 'Fonctionnement'), ('#donnees', 'Données'), ('/spt-niger/confidentialite/', 'Confidentialité'), ('btn:/#contact', 'Contact')],
              'en': [('#how', 'How it works'), ('#data', 'Data'), ('/spt-niger/confidentialite/', 'Privacy'), ('btn:/#contact', 'Contact')]}),
    dict(key='sptpriv', fr='/spt-niger/confidentialite/', sub={'fr': 'SPT Niger', 'en': 'SPT Niger'},
         title={'fr': 'SPT Niger | Règles de confidentialité | Donexa', 'en': 'SPT Niger | Privacy policy | Donexa'},
         desc={'fr': "Règles de confidentialité de l'application SPT Niger (org.donexa.spt.niger) : aucune donnée collectée, envoyée ou partagée.",
               'en': 'Privacy policy of the SPT Niger app (org.donexa.spt.niger): no data collected, sent or shared.'},
         nav={'fr': [('/spt-niger/', "L'application"), ('cur:/spt-niger/confidentialite/', 'Confidentialité'), ('btn:/#contact', 'Contact')],
              'en': [('/spt-niger/', 'The app'), ('cur:/spt-niger/confidentialite/', 'Privacy'), ('btn:/#contact', 'Contact')]}),
]

GA = """  <script async src="https://www.googletagmanager.com/gtag/js?id=G-W8K0M84YX3"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag() { dataLayer.push(arguments); }
    gtag('js', new Date());
    gtag('config', 'G-W8K0M84YX3');
  </script>
"""

def nav_html(items, lang):
    out = []
    for href, label in items:
        cls, cur = '', ''
        if href.startswith('btn:'):
            href, cls = href[4:], ' class="btn"'
        if href.startswith('cur:'):
            href, cur = href[4:], ' aria-current="page"'
        ext = ' target="_blank" rel="noopener"' if href.startswith('http') else ''
        out.append(f'        <a{cls} href="{href}"{cur}{ext}>{label}</a>')
    return '\n'.join(out)

def footer(lang):
    t = T[lang]
    return f"""  <footer class="footer">
    <div class="wrap">
      <div class="footer-grid">
        <div>
          <img src="/assets/images/web/logo-white.png" alt="Donexa" width="600" height="286">
          <p>{t['tagline']}</p>
          <p class="social">{t['follow']} <a href="https://facebook.com/donexa" target="_blank" rel="noopener">Facebook</a> · <a href="https://twitter.com/donexa" target="_blank" rel="noopener">X</a> · <a href="https://instagram.com/donexa" target="_blank" rel="noopener">Instagram</a> · <a href="https://youtube.com/donexa" target="_blank" rel="noopener">YouTube</a></p>
        </div>
        <div><h4>{t['products']}</h4><ul><li><a href="/opencarenet/">OpenCarenet CHE</a></li><li><a href="/spt-niger/">SPT Niger</a></li></ul></div>
        <div><h4>{t['guides']}</h4><ul><li><a href="/opencarenet/manuel-formateur/">{t['manual']}</a></li><li><a href="/opencarenet/test/">{t['test']}</a></li></ul></div>
        <div><h4>{t['privacy']}</h4><ul><li><a href="/opencarenet/#privacy-policy">OpenCarenet CHE</a></li><li><a href="/spt-niger/confidentialite/">SPT Niger</a></li></ul></div>
      </div>
      <div class="legal"><span>{t['rights']}</span><a href="mailto:info.donexa@gmail.com">info.donexa@gmail.com</a></div>
    </div>
  </footer>"""

def page(p, lang):
    t = T[lang]
    fr, en = p['fr'], EN_PATH[p['fr']]
    path = fr if lang == 'fr' else en
    other_lang = 'en' if lang == 'fr' else 'fr'
    other_path = en if lang == 'fr' else fr
    body = read(f"{p['key']}.{lang}.html")
    head_extra = ''
    if p.get('home'):
        og_t = p['title'][lang]
        head_extra = (f'  <meta property="og:title" content="{og_t}">\n'
                      f'  <meta property="og:description" content="{p["desc"][lang]}">\n'
                      '  <meta property="og:image" content="https://donexa.org/assets/images/web/lab-1920.jpg">\n'
                      f'  <meta property="og:url" content="https://donexa.org{path}">\n')
    topbar = ''
    if p.get('home'):
        tb = 'Des outils numériques pour les agents de santé' if lang == 'fr' else 'Digital tools for health workers'
        topbar = f"""
  <div class="topbar">
    <div class="wrap">
      <span>{tb}</span>
      <a href="mailto:info.donexa@gmail.com">info.donexa@gmail.com</a>
    </div>
  </div>
"""
    html = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{p['title'][lang]}</title>
  <meta name="description" content="{p['desc'][lang]}">
{head_extra}  <link rel="canonical" href="https://donexa.org{path}">
  <link rel="alternate" hreflang="fr" href="https://donexa.org{fr}">
  <link rel="alternate" hreflang="en" href="https://donexa.org{en}">
  <link rel="alternate" hreflang="x-default" href="https://donexa.org{fr}">
  <link rel="apple-touch-icon" sizes="180x180" href="/assets/favicons/apple-touch-icon.png">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/favicons/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="/assets/favicons/favicon-16x16.png">
  <link rel="manifest" href="/assets/favicons/site.webmanifest">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="/assets/css/site.css?v={V}">
{GA if p.get('home') else ''}</head>
<body>
  <a class="skip" href="#main">{t['skip']}</a>
{topbar}
  <header class="header">
    <div class="wrap">
      <a class="brand" href="/" aria-label="{t['home']}">
        <img src="/assets/images/web/logo.png" alt="Donexa" width="600" height="286">
        <span class="sub">{p['sub'][lang]}</span>
      </a>
      <nav class="nav" id="nav" aria-label="{t['main']}">
{nav_html(p['nav'][lang], lang)}
      </nav>
      <div class="lang" role="group" aria-label="{t['langs']}">
        <span aria-current="true">{lang.upper()}</span>
        <a href="LANGSWITCH" hreflang="{other_lang}" lang="{other_lang}" title="{t['other']}">{other_lang.upper()}</a>
      </div>
      <button class="menu-btn" aria-expanded="false" aria-controls="nav">{t['menu']}</button>
    </div>
  </header>

  <main id="main">
{body}
  </main>

{footer(lang)}
  <script src="/assets/js/site.js?v={V}" defer></script>
</body>
</html>
"""
    if lang == 'en':
        html = en_links(html)
    # after en_links, so the switch keeps pointing at the other language
    html = html.replace('href="LANGSWITCH"', f'href="{other_path}"')
    out = os.path.join(SITE, path.strip('/'), 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf8', newline='\n').write(html)
    return out

for p in PAGES:
    for lang in ('fr', 'en'):
        print(page(p, lang))
