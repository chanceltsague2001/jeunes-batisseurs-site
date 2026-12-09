import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from partials import *
OUT = os.path.join(os.path.dirname(__file__), '..')

SERVICES = [
 ('consult','Consultation','Conseils et accompagnement pour définir votre projet, vos besoins et les solutions adaptées.'),
 ('plans','Conception des plans','Conception et préparation des plans pour vous aider à visualiser et organiser votre projet.'),
 ('btp','Travaux BTP','Réalisation de travaux de construction et d’ouvrages dans le bâtiment et les travaux publics.'),
 ('plumb','Plomberie & installation sanitaire','Installation et travaux de plomberie, équipements sanitaires et réseaux d’eau.'),
 ('elec','Électricité bâtiment & transport électrique','Installations électriques pour bâtiments et solutions liées au transport électrique.'),
 ('cctv','Caméras de surveillance','Installation de systèmes de vidéosurveillance pour renforcer la sécurité de vos espaces.'),
 ('solar','Énergie solaire','Panneaux solaires, onduleurs et batteries : une électricité autonome et économique pour la maison ou l’entreprise.'),
]
TRUST = [('clip','Étude & conseil','Un projet bien défini dès le départ'),('layers','Travaux multi-services','Gros œuvre, réseaux, sécurité'),
         ('route','Suivi du projet','Des fondations aux finitions'),('puzzle','Solutions adaptées','Selon votre besoin et votre budget')]
STEPS = [('p15','01','Fondations','Implantation, fouilles et semelles en béton armé : la base durable de l’ouvrage.'),
         ('p22','02','Élévation des murs','Poteaux, chaînages et maçonnerie en parpaings, à l’aplomb et au niveau.'),
         ('p11','03','Dalle & plancher','Coffrage, poutrelles et hourdis pour des planchers solides.'),
         ('p19','04','Charpente & toiture','Charpente bois et couverture posées par nos équipes.'),
         ('p26','05','Finitions','Carrelage, enduits, peinture et installations techniques.')]
GALLERY = [('p07','feat','livre','Maison à étage — R+1','Gros œuvre achevé'),
           ('p10','','livre','Villa de plain-pied','Toiture posée'),
           ('p12','tall','livre','Villa à arcades','Réalisation'),
           ('p05','','charpente','Charpente sur grande villa','Charpente & toiture'),
           ('p11','wide','gros','Plancher poutrelles-hourdis','Gros œuvre'),
           ('p16','','finitions','Finitions intérieures','Finitions'),
           ('p03','','livre','Villa à colonnes','Réalisation'),
           ('p26','','finitions','Pose de carrelage','Finitions'),
           ('p09','','charpente','Charpente — vue d’ensemble','Charpente & toiture'),
           ('p21','','gros','Poteaux en béton armé','Gros œuvre'),
           ('solar-1','','solaire','Panneaux solaires sur toiture','Énergie solaire')]

# Compteurs animés — VALEURS PROVISOIRES à confirmer par l'entreprise (sauf « corps de métier » = nombre de services)
STATS = [(120,'+','Clients satisfaits'),(85,'+','Chantiers réalisés'),(12,'','Partenaires'),(len(SERVICES),'','Corps de métier')]

def stats_html():
    items = ''.join(f'''<li data-reveal><b><span class="count" data-count="{n}">{n}</span>{suf}</b><small>{lbl}</small></li>''' for n,suf,lbl in STATS)
    return f'''
<section class="stats" aria-label="Quelques chiffres"><div class="container"><ul data-stagger="90">{items}</ul></div></section>'''

def services_html():
    cards = ''.join(f'''
      <article class="card" data-reveal>
        <span class="num">0{i+1}</span>
        <div class="ic">{icon(ic)}</div>
        <h3>{t}</h3><p>{d}</p>
        <a class="link-arrow" href="contact.html">Demander un devis {icon('arrow')}</a>
      </article>''' for i,(ic,t,d) in enumerate(SERVICES))
    return f'''
<section class="section services" id="services">
  <div class="container">
    <div class="sec-head">
      <div><span class="eyebrow" data-reveal>Nos services</span>
      <h2 class="h2" data-reveal style="--delay:80ms">Sept métiers, un seul interlocuteur pour votre projet.</h2></div>
      <p class="lead" data-reveal style="--delay:160ms">Du premier conseil à la mise en service, nous coordonnons les études, le gros œuvre et les installations techniques.</p>
    </div>
    <div class="grid-3" data-stagger="90">{cards}</div>
  </div>
</section>'''

def gallery_html(items=None, filters=True):
    """Galerie en carrousel rond 3D (adaptation vanilla JS du composant RoundCarousel d'OriginKit, preset « base »)."""
    items = GALLERY if items is None else items
    cards = ''.join(f'''
        <button type="button" class="rc__card" data-cat="{cat}" data-title="{t}" data-tag="{tag}" aria-label="Agrandir : {t}">
          <span class="rc__face rc__face--front"><img src="assets/img/{p}.{'svg' if p.startswith('solar') else 'jpg'}" alt="{t} — chantier ETS Les Jeunes Bâtisseurs" loading="lazy" draggable="false"></span>
          <span class="rc__face rc__face--back" aria-hidden="true"><img src="assets/img/{p}.{'svg' if p.startswith('solar') else 'jpg'}" alt="" loading="lazy" draggable="false"></span>
        </button>''' for p,cls,cat,t,tag in items)
    chips = '''<div class="filters" role="tablist" data-reveal>
        <button class="chip active" data-filter="all">Tous</button><button class="chip" data-filter="livre">Réalisations</button>
        <button class="chip" data-filter="gros">Gros œuvre</button><button class="chip" data-filter="charpente">Charpente</button>
        <button class="chip" data-filter="finitions">Finitions</button><button class="chip" data-filter="solaire">Énergie solaire</button></div>''' if filters else ''
    # Réglages = valeurs du preset « base » d'OriginKit (taille 300×300, espacement 3, vitesse 7, sens droite,
    # inclinaison -7°, rayon 22, assombrissement intérieur 3.5, perspective 3000, glisser actif, sensibilité 5)
    ring = f'''<div class="rc" data-rc data-width="300" data-height="300" data-spacing="3" data-speed="7" data-direction="right"
      data-tilt="-7" data-radius="22" data-inner-dim="3.5" data-perspective="3000" data-drag="true" data-sensitivity="5" data-reveal="fade">
      <div class="rc__stage" aria-roledescription="carrousel" aria-label="Galerie de nos chantiers"><div class="rc__ring">{cards}
      </div></div>
      <div class="rc__bar">
        <div class="rc__cap" aria-live="polite"><small></small><b></b></div>
        <div class="rc__nav"><span class="rc__count"></span>
          <button type="button" class="rc__btn rc__prev" aria-label="Photo précédente">{icon('chev-l')}</button>
          <button type="button" class="rc__btn rc__next" aria-label="Photo suivante">{icon('chev-r')}</button></div>
      </div>
      <p class="rc__hint">{icon('chev-l')} Glissez pour tourner · cliquez pour agrandir {icon('chev-r')}</p>
    </div>'''
    return ring, chips

LIGHTBOX = f'''<div class="lightbox" role="dialog" aria-label="Visionneuse"><div><img src="" alt=""><p class="lb-cap"></p></div>
<button class="lb-close" aria-label="Fermer">{icon('close')}</button><button class="lb-prev" aria-label="Précédent">{icon('chev-l')}</button><button class="lb-next" aria-label="Suivant">{icon('chev-r')}</button></div>'''

def cta_html():
    return f'''
<section class="section cta" id="contact">
  <div class="cta__bg"><img src="assets/img/p20.jpg" alt="" data-parallax="30"></div>
  <div class="container">
    <div>
      <span class="eyebrow" data-reveal>Contact</span>
      <h2 data-reveal style="--delay:80ms">Un projet en tête ?<br><em>Parlons-en.</em></h2>
      <p class="lead" data-reveal style="--delay:160ms">Décrivez-nous votre besoin : nous vous rappelons pour en discuter et préparer un devis adapté.</p>
      <div class="hero__ctas" data-reveal style="--delay:240ms">{neon('Demander un devis')}</div>
    </div>
    <div class="contact-box" data-reveal="fade" style="--delay:200ms">
      <div class="row"><span class="ic">{icon('phone')}</span><div><small>Téléphone</small><b>{PHONE1}</b></div></div>
      <div class="row"><span class="ic">{icon('phone')}</span><div><small>Téléphone</small><b>{PHONE2}</b></div></div>
      <div class="btns"><a class="btn btn--ghost-light" href="{TEL1}">{icon('phone','arrow')} Appeler</a><a class="btn btn--wa" href="{WA}">{icon('wa','arrow')} WhatsApp</a></div>
    </div>
  </div>
</section>'''

home = f'''
<section class="hero">
  <div class="hero__media"><img src="assets/img/p10.jpg" alt="Villa réalisée par ETS Les Jeunes Bâtisseurs" fetchpriority="high"></div>
  <div class="container hero__content">
    <span class="eyebrow">Conceptions &amp; Réalisations</span>
    <h1><span class="line"><span>Nous concevons.</span></span><span class="line"><span>Nous bâtissons.</span></span><span class="line"><span><em>Durablement.</em></span></span></h1>
    <p class="lead">Études, plans, travaux BTP, plomberie, électricité, vidéosurveillance et énergie solaire : votre projet suivi de la première idée jusqu’aux finitions.</p>
    <div class="hero__ctas">
      {neon('Demander un devis')}
      <a class="btn btn--ghost-light" href="#services">Découvrir nos services</a>
    </div>
  </div>
  <div class="hero__meta"><b>Yaoundé · Cameroun</b><span>Construction &amp; services techniques</span></div>
  <a class="scroll-cue" href="#services" aria-label="Défiler vers la suite"><i></i>Défiler</a>
</section>

<section class="trust" aria-label="Nos engagements"><div class="container"><ul data-stagger="80">
{''.join(f'<li data-reveal><span class="ic">{icon(i)}</span><span><b>{t}</b><small>{s}</small></span></li>' for i,t,s in TRUST)}
</ul></div></section>

{services_html()}

<section class="section about" id="apropos">
  <div class="container split">
    <div>
      <span class="eyebrow" data-reveal>À propos</span>
      <h2 class="h2" data-reveal style="--delay:80ms">Une équipe de jeunes bâtisseurs, sur le terrain.</h2>
      <p data-reveal style="--delay:140ms">ETS Les Jeunes Bâtisseurs accompagne particuliers et entreprises dans la conception et la réalisation de leurs projets de construction et d’installations techniques.</p>
      <p class="mission" data-reveal style="--delay:200ms">« Construire des ouvrages solides et des installations fiables, avec rigueur, écoute et transparence. »</p>
      <ul class="checks" data-stagger="70">
        {''.join(f'<li data-reveal>{icon("check-c")} {x}</li>' for x in ['Équipe présente sur chaque chantier','Conseil avant les travaux','Suivi de l’étude aux finitions','Tenue de sécurité sur site'])}
      </ul>
      <div class="about__btns" data-reveal><a class="btn btn--ghost-dark" href="#methode">Découvrir notre méthode {icon('arrow','arrow')}</a><a class="link-arrow" href="equipe.html">Rencontrer l’équipe {icon('arrow')}</a></div>
    </div>
    <div class="media-stack" data-reveal="fade">
      <div class="main" data-reveal="mask"><img src="assets/img/p32.jpg" alt="L’équipe ETS Les Jeunes Bâtisseurs sur un chantier" data-parallax="24"></div>
      <div class="inset"><img src="assets/img/p29.jpg" alt="Membres de l’équipe en tenue de chantier"></div>
      <div class="tag"><b>Sur le terrain</b>Nos équipes en tenue<br>de sécurité</div>
    </div>
  </div>
</section>

{stats_html()}

<section class="process" id="methode">
  <div class="process__pin">
    <div class="container process__head">
      <div><span class="eyebrow">Notre méthode</span><h2 class="h2" style="margin-top:18px">De la fondation à la finition.</h2></div>
      <p class="lead">Chaque chantier suit des étapes claires, documentées en photos et partagées avec vous.</p>
    </div>
    <div class="process__track">
      {''.join(f'<article class="step"><figure><img src="assets/img/{p}.jpg" alt="{t}" loading="lazy"><figcaption>ÉTAPE {n}</figcaption></figure><h3>{t}</h3><p>{d}</p></article>' for p,n,t,d in STEPS)}
    </div>
    <div class="container"><div class="process__bar"><i></i></div></div>
  </div>
</section>

<section class="section projects dark" id="realisations">
  <div class="container">
    <div class="sec-head">
      <div><span class="eyebrow" data-reveal>Réalisations</span><h2 class="h2" data-reveal style="--delay:80ms">Nos chantiers, en vraies images.</h2></div>
      <div style="display:flex;flex-direction:column;gap:20px;align-items:flex-start">{gallery_html()[1]}</div>
    </div>
    {gallery_html()[0]}
    <div style="margin-top:48px;text-align:center" data-reveal><a class="btn btn--ghost-light" href="realisations.html">Voir toutes les réalisations {icon('arrow','arrow')}</a></div>
  </div>
</section>
{cta_html()}
{LIGHTBOX}'''

# ---------- Réalisations
ALL = [('p07','feat','livre','Maison à étage — R+1','Gros œuvre achevé'),('p10','','livre','Villa de plain-pied','Toiture posée'),
       ('p12','tall','livre','Villa à arcades','Réalisation'),('p03','','livre','Villa à colonnes','Réalisation'),
       ('p09','wide','charpente','Charpente — vue d’ensemble','Charpente & toiture'),('p05','','charpente','Fermes de charpente','Charpente & toiture'),
       ('p18','','charpente','Couverture en tôle','Charpente & toiture'),('p23','wide','charpente','Charpente en cours','Charpente & toiture'),
       ('p11','wide','gros','Plancher poutrelles-hourdis','Gros œuvre'),('p17','','gros','Hourdis en place','Gros œuvre'),
       ('p02','tall','gros','Coffrage de dalle','Gros œuvre'),('p01','','gros','Élévation et coffrages','Gros œuvre'),
       ('p06','wide','gros','Chantier R+1','Gros œuvre'),('p15','','gros','Semelles de fondation','Fondations'),('p13','','gros','Terrassement en pente','Fondations'),
       ('p21','wide','gros','Poteaux en béton armé','Gros œuvre'),('p04','','gros','Ferraillage en hauteur','Gros œuvre'),('p24','','gros','Poteaux et chaînages','Gros œuvre'),
       ('p27','','gros','Arcades en construction','Gros œuvre'),('p22','','gros','Élévation des poteaux','Gros œuvre'),
       ('p16','','finitions','Finitions intérieures','Finitions'),('p26','','finitions','Pose de carrelage','Finitions'),
       ('p08','','finitions','Carrelage marbré','Finitions'),('p25','','finitions','Plan de travail maçonné','Finitions'),
       # Énergie solaire : illustrations provisoires, à remplacer par les photos de chantier (assets/img/solar-*.svg)
       ('solar-1','','solaire','Panneaux solaires sur toiture','Énergie solaire'),('solar-2','','solaire','Onduleur & batteries','Énergie solaire'),
       ('solar-3','','solaire','Éclairage solaire autonome','Énergie solaire')]
real = f'''
<section class="page-hero"><div class="bg"><img src="assets/img/p31.jpg" alt=""></div><div class="container">
  <p class="crumbs"><a href="index.html">Accueil</a> / Réalisations</p>
  <h1>Nos réalisations</h1><p class="lead">Une sélection de chantiers en cours et d’ouvrages réalisés par nos équipes.</p></div></section>
<section class="section projects dark"><div class="container">
  <div style="margin-bottom:40px">{gallery_html(ALL)[1]}</div>
  {gallery_html(ALL)[0]}</div></section>
{cta_html()}{LIGHTBOX}'''

# ---------- Équipe / personnel
# Noms et photos individuelles À COMPLÉTER : remplacer None par le fichier photo (ex. 'chef-macon.jpg') et 'Nom à confirmer' par le nom
TEAM = [('btp','Chef maçon','Gros œuvre & maçonnerie','Fondations, élévation, dalles : il dirige les équipes de maçons sur chaque chantier.'),
        ('elec','Chef électricien','Électricité bâtiment','Installations électriques, tableaux et mises en conformité des bâtiments.'),
        ('route','Chef réseau','Réseaux & vidéosurveillance','Câblage, réseaux et caméras de surveillance, de l’étude à la mise en service.'),
        ('paint','Chef peinture','Peinture & finitions','Enduits, peinture et finitions intérieures et extérieures.'),
        ('solar','Chef solaire','Énergie solaire','Dimensionnement et pose de panneaux solaires, onduleurs et batteries.'),
        ('plumb','Chef plombier','Plomberie & sanitaire','Réseaux d’eau, évacuations et équipements sanitaires.'),
        ('roof','Chef charpentier','Charpente & toiture','Charpentes bois et couvertures posées dans les règles de l’art.')]
def team_card(ic, role, metier, desc):
    return f'''<article class="member" data-reveal>
      <div class="member__photo"><span class="member__ph">{icon('user')}<small>Photo à venir</small></span><span class="member__ic">{icon(ic)}</span></div>
      <div class="member__body"><span class="member__tag">{metier}</span><h3>{role}</h3><p class="member__name">Nom à confirmer</p><p>{desc}</p></div>
    </article>'''
team = f'''
<section class="page-hero"><div class="bg"><img src="assets/img/p32.jpg" alt=""></div><div class="container">
  <p class="crumbs"><a href="index.html">Accueil</a> / Équipe</p>
  <h1>Notre équipe</h1><p class="lead">Des chefs d’équipe qualifiés pour chaque corps de métier, présents sur le terrain du premier coup de pioche aux finitions.</p></div></section>
<section class="section team"><div class="container">
  <div class="sec-head">
    <div><span class="eyebrow" data-reveal>Le personnel</span><h2 class="h2" data-reveal style="--delay:80ms">Un responsable pour chaque métier.</h2></div>
    <p class="lead" data-reveal style="--delay:160ms">Chaque chantier est piloté par le chef d’équipe du métier concerné, en lien direct avec vous.</p>
  </div>
  <div class="team-grid" data-stagger="80">{''.join(team_card(*m) for m in TEAM)}</div>
</div></section>
{stats_html()}
<section class="section team-field dark"><div class="container">
  <div class="sec-head"><div><span class="eyebrow" data-reveal>Sur le terrain</span><h2 class="h2" data-reveal style="--delay:80ms">Une équipe soudée, en tenue de sécurité.</h2></div>
  <p class="lead" data-reveal style="--delay:160ms">Gilets, casques et bottes : la sécurité fait partie de notre façon de travailler.</p></div>
  <div class="field-grid" data-stagger="90">
    <figure data-reveal><img src="assets/img/p32.jpg" alt="L’équipe ETS Les Jeunes Bâtisseurs sur une dalle en construction" loading="lazy"></figure>
    <figure data-reveal><img src="assets/img/p29.jpg" alt="Trois membres de l’équipe en tenue de chantier" loading="lazy"></figure>
    <figure data-reveal><img src="assets/img/p31.jpg" alt="L’équipe en inspection de chantier" loading="lazy"></figure>
  </div>
</div></section>
{cta_html()}'''

# ---------- Contact / devis
opts = ''.join(f'<option>{s[1]}</option>' for s in SERVICES)
contact = f'''
<section class="page-hero"><div class="bg"><img src="assets/img/p28.jpg" alt=""></div><div class="container">
  <p class="crumbs"><a href="index.html">Accueil</a> / Contact</p>
  <h1>Demander un devis</h1><p class="lead">Quelques informations suffisent : nous vous recontactons rapidement pour échanger sur votre projet.</p></div></section>
<section class="section" style="background:var(--warm)"><div class="container quote">
  <aside class="info-card" data-reveal>
    <span class="eyebrow">Contact direct</span>
    <h2 style="font-size:28px;margin:16px 0 8px">Préférez-vous appeler ?</h2>
    <p style="color:rgba(255,255,255,.7);margin-bottom:16px">Nos équipes répondent par téléphone et sur WhatsApp.</p>
    <div class="row">{icon('phone','')}<div><small style="opacity:.6">Téléphone</small><br><b style="font:700 20px var(--f-head)">{PHONE1}</b></div></div>
    <div class="row">{icon('phone','')}<div><small style="opacity:.6">Téléphone</small><br><b style="font:700 20px var(--f-head)">{PHONE2}</b></div></div>
    <div class="row">{icon('pin','')}<div><small style="opacity:.6">Zone d’intervention</small><br><b style="font:600 16px var(--f-head)">Yaoundé et environs</b></div></div>
    <div style="display:grid;gap:12px;margin-top:20px"><a class="btn btn--wa" href="{WA}" style="justify-content:center">{icon('wa','arrow')} Écrire sur WhatsApp</a></div>
  </aside>
  <form class="form" data-reveal style="--delay:120ms" novalidate>
    <h3>Votre projet</h3><p class="sub">Les champs marqués * sont obligatoires.</p>
    <div class="fgrid">
      <div class="field"><label for="nom">Nom complet *</label><input id="nom" required autocomplete="name" placeholder="Ex. Jean Mbarga"></div>
      <div class="field"><label for="tel">Téléphone *</label><input id="tel" type="tel" required autocomplete="tel" placeholder="6XX XXX XXX"></div>
      <div class="field"><label for="mail">E-mail <i>(facultatif)</i></label><input id="mail" type="email" autocomplete="email" placeholder="vous@exemple.com"></div>
      <div class="field"><label for="srv">Service souhaité *</label><select id="srv" required><option value="">Choisir un service</option>{opts}</select></div>
      <div class="field full"><label for="lieu">Lieu du projet *</label><input id="lieu" required placeholder="Quartier, ville"></div>
      <div class="field full"><label for="desc">Décrivez votre projet *</label><textarea id="desc" required placeholder="Type de travaux, surface, délais souhaités…"></textarea></div>
      <div class="field full"><label>Comment préférez-vous être contacté ?</label>
        <div class="radio-row"><label class="on"><input type="radio" name="pref" checked> Appel</label><label><input type="radio" name="pref"> WhatsApp</label><label><input type="radio" name="pref"> E-mail</label></div></div>
    </div>
    <div class="submit"><small>Vos informations servent uniquement à répondre à votre demande.</small>{neon('Envoyer ma demande', tag='button', attrs='type="submit"')}</div>
    <div class="success" hidden><span class="chk">{icon('check')}</span>Merci ! Votre demande a bien été envoyée. Nous vous recontactons très vite.</div>
  </form>
</div></section>'''

pages = {
 'index.html': page('ETS Les Jeunes Bâtisseurs — Conceptions & Réalisations', 'Construction, travaux BTP, plans, plomberie, électricité et vidéosurveillance. Demandez votre devis.', home, 'Accueil'),
 'realisations.html': page('Réalisations — ETS Les Jeunes Bâtisseurs', 'Nos chantiers et ouvrages réalisés en photos.', real, 'Réalisations'),
 'equipe.html': page('Notre équipe — ETS Les Jeunes Bâtisseurs', 'Les chefs d’équipe d’ETS Les Jeunes Bâtisseurs : maçonnerie, électricité, réseaux, peinture, énergie solaire, plomberie et charpente.', team, 'Équipe'),
 'contact.html': page('Demander un devis — ETS Les Jeunes Bâtisseurs', 'Contactez-nous par téléphone, WhatsApp ou formulaire pour votre projet.', contact, 'Contact'),
}
for n, html in pages.items():
    open(os.path.join(OUT, n), 'w').write(html)
print('ok')
