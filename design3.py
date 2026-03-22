# -*- coding: utf-8 -*-
"""
design3.py
  1. Eyebrow : style typographique élégant (ligne + texte, sans fond/bordure)
  2. Hover : uniformisation de tous les cards
  3. Navigation : refonte élégante
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

INPUT  = r"D:\Projets\Creative Apps\website\index.html"
OUTPUT = r"D:\Projets\Creative Apps\website\index.html"

with open(INPUT, encoding='utf-8') as f:
    src = f.read()

changes = []

# ══════════════════════════════════════════════════════════
# 1. EYEBROW — Style typographique : trait d'accentuation + texte
#    Supprime le style pill/étiquette, remplace par une ligne
#    d'accentuation dégradée à gauche du texte (élégant, éditorial)
# ══════════════════════════════════════════════════════════
OLD_EYEBROW = """.eyebrow {
  display: inline-flex; align-items: center; gap: .38rem;
  text-transform: uppercase; letter-spacing: .13em;
  color: var(--accent); font-size: .74rem; font-weight: 800;
  margin: 0 0 .8rem;
  background: rgba(252,188,1,.07);
  border: 1px solid rgba(252,188,1,.22);
  border-radius: 100px;
  padding: .28rem .75rem;
}
.eyebrow::before {
  content: '';
  width: 5px; height: 5px; border-radius: 50%;
  background: var(--accent);
  flex-shrink: 0; opacity: .75;
}"""

NEW_EYEBROW = """.eyebrow {
  display: inline-flex; align-items: center; gap: .55rem;
  text-transform: uppercase; letter-spacing: .18em;
  color: var(--accent); font-size: .71rem; font-weight: 800;
  margin: 0 0 .75rem;
}
.eyebrow::before {
  content: '';
  display: block;
  width: 20px; height: 2px; flex-shrink: 0;
  background: linear-gradient(90deg, transparent, var(--accent));
}"""

if OLD_EYEBROW in src:
    src = src.replace(OLD_EYEBROW, NEW_EYEBROW, 1)
    changes.append("✓ Eyebrow : pill supprimé → trait d'accentuation typographique")
else:
    print("⚠  .eyebrow : pattern non trouvé")

# ══════════════════════════════════════════════════════════
# 2. HOVER — Uniformisation
#    Cible : border accent + lift (translateY -3px) + shadow
#    Transition identique partout
# ══════════════════════════════════════════════════════════

# -- stat-card : ajouter transform au hover, et shadow + transition complète
OLD_STAT_CARD_TR = """  transition: border-color .25s;
}
.stat-card:hover { border-color: rgba(252,188,1,.2); }"""
NEW_STAT_CARD_TR = """  transition: border-color .22s, transform .22s, box-shadow .22s;
}
.stat-card:hover { border-color: rgba(252,188,1,.28); transform: translateY(-2px); box-shadow: 0 8px 24px rgba(0,0,0,.22); }"""
if OLD_STAT_CARD_TR in src:
    src = src.replace(OLD_STAT_CARD_TR, NEW_STAT_CARD_TR, 1)
    changes.append("✓ stat-card hover : lift + shadow ajoutés")
else:
    print("⚠  stat-card hover pattern non trouvé")

# -- benefit-card : uniformiser la couleur border + shadow
OLD_BENEFIT_HOVER = """.benefit-card {
  border: 1px solid var(--border);
  background: linear-gradient(170deg, rgba(46,52,59,.7), rgba(35,40,44,.9));
  border-radius: var(--r); padding: 1.4rem;
  transition: border-color .25s, transform .25s;
}
.benefit-card:hover { border-color: rgba(252,188,1,.3); transform: translateY(-2px); }"""
NEW_BENEFIT_HOVER = """.benefit-card {
  border: 1px solid var(--border);
  background: linear-gradient(170deg, rgba(46,52,59,.7), rgba(35,40,44,.9));
  border-radius: var(--r); padding: 1.4rem;
  transition: border-color .22s, transform .22s, box-shadow .22s;
}
.benefit-card:hover { border-color: rgba(252,188,1,.28); transform: translateY(-3px); box-shadow: 0 8px 24px rgba(0,0,0,.22); }"""
if OLD_BENEFIT_HOVER in src:
    src = src.replace(OLD_BENEFIT_HOVER, NEW_BENEFIT_HOVER, 1)
    changes.append("✓ benefit-card hover : uniformisé")
else:
    print("⚠  benefit-card hover non trouvé")

# -- app-card
OLD_APP_HOVER = """.app-card {
  border: 1px solid var(--border);
  background: linear-gradient(170deg, rgba(46,52,59,.7), rgba(35,40,44,.9));
  border-radius: var(--r); padding: 1.35rem;
  display: flex; flex-direction: column;
  transition: border-color .25s, transform .25s;
}
.app-card:hover { border-color: rgba(252,188,1,.3); transform: translateY(-2px); }"""
NEW_APP_HOVER = """.app-card {
  border: 1px solid var(--border);
  background: linear-gradient(170deg, rgba(46,52,59,.7), rgba(35,40,44,.9));
  border-radius: var(--r); padding: 1.35rem;
  display: flex; flex-direction: column;
  transition: border-color .22s, transform .22s, box-shadow .22s;
}
.app-card:hover { border-color: rgba(252,188,1,.28); transform: translateY(-3px); box-shadow: 0 8px 24px rgba(0,0,0,.22); }"""
if OLD_APP_HOVER in src:
    src = src.replace(OLD_APP_HOVER, NEW_APP_HOVER, 1)
    changes.append("✓ app-card hover : uniformisé")
else:
    print("⚠  app-card hover non trouvé")

# -- tech-card
OLD_TECH_HOVER = """.tech-card {
  border: 1px solid var(--border); border-radius: var(--r-sm); padding: 1.1rem;
  background: linear-gradient(170deg, rgba(35,40,44,.95), rgba(46,52,59,.8));
  transition: border-color .25s, transform .25s;
}
.tech-card:hover { border-color: rgba(252,188,1,.25); transform: translateY(-2px); }"""
NEW_TECH_HOVER = """.tech-card {
  border: 1px solid var(--border); border-radius: var(--r-sm); padding: 1.1rem;
  background: linear-gradient(170deg, rgba(35,40,44,.95), rgba(46,52,59,.8));
  transition: border-color .22s, transform .22s, box-shadow .22s;
}
.tech-card:hover { border-color: rgba(252,188,1,.28); transform: translateY(-3px); box-shadow: 0 8px 24px rgba(0,0,0,.22); }"""
if OLD_TECH_HOVER in src:
    src = src.replace(OLD_TECH_HOVER, NEW_TECH_HOVER, 1)
    changes.append("✓ tech-card hover : uniformisé")
else:
    print("⚠  tech-card hover non trouvé")

# -- arch-box : ajouter transform
OLD_ARCH_HOVER = """.arch-box {
  border: 1px solid var(--border);
  background: linear-gradient(170deg, rgba(46,52,59,.7), rgba(35,40,44,.9));
  border-radius: var(--r); padding: 1.3rem;
  transition: border-color .25s;
}
.arch-box:not(.highlight):hover { border-color: rgba(252,188,1,.25); }"""
NEW_ARCH_HOVER = """.arch-box {
  border: 1px solid var(--border);
  background: linear-gradient(170deg, rgba(46,52,59,.7), rgba(35,40,44,.9));
  border-radius: var(--r); padding: 1.3rem;
  transition: border-color .22s, transform .22s, box-shadow .22s;
}
.arch-box:not(.highlight):hover { border-color: rgba(252,188,1,.28); transform: translateY(-3px); box-shadow: 0 8px 24px rgba(0,0,0,.22); }"""
if OLD_ARCH_HOVER in src:
    src = src.replace(OLD_ARCH_HOVER, NEW_ARCH_HOVER, 1)
    changes.append("✓ arch-box hover : lift + shadow ajoutés")
else:
    print("⚠  arch-box hover non trouvé")

# -- fmt-card : ajouter transform
OLD_FMT_HOVER = """.fmt-card {
  border: 1px solid var(--border);
  background: linear-gradient(170deg, rgba(46,52,59,.7), rgba(35,40,44,.9));
  border-radius: var(--r); padding: 1.3rem;
  transition: border-color .25s;
}
.fmt-card:hover { border-color: rgba(252,188,1,.25); }"""
NEW_FMT_HOVER = """.fmt-card {
  border: 1px solid var(--border);
  background: linear-gradient(170deg, rgba(46,52,59,.7), rgba(35,40,44,.9));
  border-radius: var(--r); padding: 1.3rem;
  transition: border-color .22s, transform .22s, box-shadow .22s;
}
.fmt-card:hover { border-color: rgba(252,188,1,.28); transform: translateY(-3px); box-shadow: 0 8px 24px rgba(0,0,0,.22); }"""
if OLD_FMT_HOVER in src:
    src = src.replace(OLD_FMT_HOVER, NEW_FMT_HOVER, 1)
    changes.append("✓ fmt-card hover : lift + shadow ajoutés")
else:
    print("⚠  fmt-card hover non trouvé")

# -- usecase-card : corriger couleur (gris → accent) + ajouter lift
OLD_USECASE_HOVER = """.usecase-card {
  border: 1px solid var(--border);
  background: linear-gradient(170deg, rgba(46,52,59,.6), rgba(35,40,44,.85));
  border-radius: 11px; padding: 1rem 1.1rem;
  display: flex; gap: .85rem; align-items: flex-start;
  transition: border-color .2s;
}
.usecase-card:hover { border-color: rgba(233,237,245,.22); }"""
NEW_USECASE_HOVER = """.usecase-card {
  border: 1px solid var(--border);
  background: linear-gradient(170deg, rgba(46,52,59,.6), rgba(35,40,44,.85));
  border-radius: 11px; padding: 1rem 1.1rem;
  display: flex; gap: .85rem; align-items: flex-start;
  transition: border-color .22s, transform .22s, box-shadow .22s;
}
.usecase-card:hover { border-color: rgba(252,188,1,.28); transform: translateY(-2px); box-shadow: 0 6px 18px rgba(0,0,0,.2); }"""
if OLD_USECASE_HOVER in src:
    src = src.replace(OLD_USECASE_HOVER, NEW_USECASE_HOVER, 1)
    changes.append("✓ usecase-card hover : couleur accent + lift")
else:
    print("⚠  usecase-card hover non trouvé")

# -- btn : ajouter box-shadow à la transition
OLD_BTN_TRANSITION = "  transition: background .18s, border-color .18s, color .18s;"
NEW_BTN_TRANSITION = "  transition: background .18s, border-color .18s, color .18s, box-shadow .18s, transform .18s;"
if OLD_BTN_TRANSITION in src:
    src = src.replace(OLD_BTN_TRANSITION, NEW_BTN_TRANSITION, 1)
    changes.append("✓ .btn transition : box-shadow + transform ajoutés")
else:
    print("⚠  .btn transition non trouvé")

changes.append("✓ Hover uniformisé sur toutes les cartes")

# ══════════════════════════════════════════════════════════
# 3. NAVIGATION — Refonte élégante
# ══════════════════════════════════════════════════════════

# -- site-nav : fond légèrement plus riche, ombre basse, plus haute
OLD_SITE_NAV = """.site-nav {
  position: sticky; top: 0; z-index: 100;
  height: var(--nav-h);
  background: rgba(26,30,34,.9);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border-bottom: 1px solid rgba(233,237,245,.07);
}"""
NEW_SITE_NAV = """.site-nav {
  position: sticky; top: 0; z-index: 100;
  height: var(--nav-h);
  background: rgba(22,26,30,.92);
  backdrop-filter: blur(20px) saturate(1.4);
  -webkit-backdrop-filter: blur(20px) saturate(1.4);
  border-bottom: 1px solid rgba(252,188,1,.09);
  box-shadow: 0 1px 0 rgba(0,0,0,.3), 0 4px 20px rgba(0,0,0,.18);
}"""
if OLD_SITE_NAV in src:
    src = src.replace(OLD_SITE_NAV, NEW_SITE_NAV, 1)
    changes.append("✓ .site-nav : fond + backdrop renforcés, ombre basse")
else:
    print("⚠  .site-nav non trouvé")

# -- nav-h : augmenter à 60px
OLD_NAV_H = "  --nav-h:        56px;"
NEW_NAV_H = "  --nav-h:        62px;"
if OLD_NAV_H in src:
    src = src.replace(OLD_NAV_H, NEW_NAV_H, 1)
    changes.append("✓ --nav-h : 56px → 62px")
else:
    print("⚠  --nav-h non trouvé")

# -- nav-brand : plus généreux, gradient sur 'Apps'
OLD_NAV_BRAND = """.nav-brand {
  font-weight: 800; font-size: 1rem;
  text-decoration: none; color: var(--text);
  letter-spacing: -.01em;
}
.nav-brand span { color: var(--accent); }"""
NEW_NAV_BRAND = """.nav-brand {
  font-weight: 800; font-size: 1.05rem;
  text-decoration: none; color: var(--text);
  letter-spacing: -.01em;
}
.nav-brand span {
  background: linear-gradient(110deg, var(--accent) 20%, #ffe07a 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}"""
if OLD_NAV_BRAND in src:
    src = src.replace(OLD_NAV_BRAND, NEW_NAV_BRAND, 1)
    changes.append("✓ .nav-brand : gradient sur 'Apps'")
else:
    print("⚠  .nav-brand non trouvé")

# -- nav-links : underline animation élégante, spacing généreux
OLD_NAV_LINKS = """.nav-links {
  display: flex; align-items: center;
  gap: .1rem; list-style: none; padding: 0;
}
.nav-links a {
  text-decoration: none; color: var(--muted);
  font-size: .88rem; font-weight: 600;
  padding: .3rem .6rem; border-radius: 7px;
  transition: color .15s, background .15s;
}
.nav-links a:hover { color: var(--text); background: rgba(233,237,245,.07); }"""
NEW_NAV_LINKS = """.nav-links {
  display: flex; align-items: center;
  gap: 0; list-style: none; padding: 0;
}
.nav-links a {
  text-decoration: none; color: var(--muted);
  font-size: .875rem; font-weight: 600;
  padding: .35rem .72rem; border-radius: 7px;
  transition: color .2s;
  position: relative;
}
.nav-links a::after {
  content: '';
  position: absolute; bottom: 2px; left: .72rem; right: .72rem;
  height: 1.5px;
  background: var(--accent);
  transform: scaleX(0);
  transform-origin: center;
  transition: transform .2s ease;
  border-radius: 2px;
}
.nav-links a:hover { color: var(--text); }
.nav-links a:hover::after { transform: scaleX(1); }"""
if OLD_NAV_LINKS in src:
    src = src.replace(OLD_NAV_LINKS, NEW_NAV_LINKS, 1)
    changes.append("✓ nav-links : underline accent animé (élégant)")
else:
    print("⚠  .nav-links non trouvé")

# -- nav-cta : pill shape + glow
OLD_NAV_CTA = """.nav-cta {
  text-decoration: none;
  background: var(--accent); color: var(--accent-text);
  font-weight: 700; font-size: .88rem;
  padding: .4rem .9rem; border-radius: 8px;
  transition: background .15s; white-space: nowrap;
}
.nav-cta:hover { background: var(--accent-hover); }"""
NEW_NAV_CTA = """.nav-cta {
  text-decoration: none;
  background: var(--accent); color: var(--accent-text);
  font-weight: 700; font-size: .85rem;
  padding: .45rem 1.1rem; border-radius: 100px;
  transition: background .18s, box-shadow .18s; white-space: nowrap;
  box-shadow: 0 2px 14px rgba(252,188,1,.3);
  letter-spacing: .01em;
}
.nav-cta:hover { background: var(--accent-hover); box-shadow: 0 2px 22px rgba(252,188,1,.45); }"""
if OLD_NAV_CTA in src:
    src = src.replace(OLD_NAV_CTA, NEW_NAV_CTA, 1)
    changes.append("✓ .nav-cta : pill + glow accent")
else:
    print("⚠  .nav-cta non trouvé")

changes.append("✓ Navigation : refonte élégante complète")

# ══════════════════════════════════════════════════════════
# RAPPORT
# ══════════════════════════════════════════════════════════
print()
print("═" * 54)
print("  design3.py — Résultat")
print("═" * 54)
for c in changes:
    print(c)

with open(OUTPUT, 'w', encoding='utf-8') as f:
    f.write(src)

print()
print(f"✅  Fichier écrit ({len(src):,} octets)")
