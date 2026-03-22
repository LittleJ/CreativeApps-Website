# -*- coding: utf-8 -*-
"""
design2.py — Corrections + vraies améliorations visuelles
  1. Supprime le badge hero (regression)
  2. Réduit l'espacement entre sections (trop grande)
  3. Corrige "L'auteur" → "Auteur"
  4. Gradient text sur hero em
  5. Glow sur hero-shell
  6. Eyebrow pill avec dot
  7. Glow sur btn-primary
  8. Glow sur stat-value
  9. Glow plus fort sur pricing-suite-card
"""

import sys, re
sys.stdout.reconfigure(encoding='utf-8')

INPUT  = r"D:\Projets\Creative Apps\website\index.html"
OUTPUT = r"D:\Projets\Creative Apps\website\index.html"

with open(INPUT, encoding='utf-8') as f:
    src = f.read()

original = src  # garde pour diff final
changes = []

# ══════════════════════════════════════════════════════════
# 1. RÉGRESSION — Supprimer le bloc hero-badge du HTML
# ══════════════════════════════════════════════════════════
OLD_BADGE_HTML = '''        <div class="hero-badge">
          <span class="hero-badge-dot"></span>
          Suite Windows 100 % locale
        </div>
        '''
NEW_BADGE_HTML = '''        '''

if OLD_BADGE_HTML in src:
    src = src.replace(OLD_BADGE_HTML, NEW_BADGE_HTML, 1)
    changes.append("✓ Badge hero supprimé (regression corrigée)")
else:
    print("⚠  Badge hero non trouvé (déjà supprimé ?)")

# ══════════════════════════════════════════════════════════
# 2. RÉGRESSION — Réduire margin-top entre sections
#    3rem → 1.5rem
# ══════════════════════════════════════════════════════════
OLD_MARGIN = 'main > section + section { margin-top: 3rem; }'
NEW_MARGIN = 'main > section + section { margin-top: 1.5rem; }'

if OLD_MARGIN in src:
    src = src.replace(OLD_MARGIN, NEW_MARGIN, 1)
    changes.append("✓ Margin inter-sections réduit : 3rem → 1.5rem")
else:
    print("⚠  Règle margin-top sections non trouvée")

# ══════════════════════════════════════════════════════════
# 3. RÉGRESSION — Retirer le padding-top 3rem sur toutes
#    les sections (on garde juste le bottom padding)
#    padding: 3rem 0 3rem  →  padding: 0 0 3rem
#    (sauf pricing-section qui a son propre style)
# ══════════════════════════════════════════════════════════
sections_to_fix = [
    'stats-section', 'problem-section', 'benefits-section',
    'workflow-section', 'apps-section', 'yaml-section',
    'tech-section', 'arch-section', 'specs-section',
    'concept-section', 'screenshots-section', 'usecases-section',
    'fmts-section',
]

for cls in sections_to_fix:
    old = f'.{cls} {{ position: relative; z-index: 1; padding: 3rem 0 3rem; }}'
    new = f'.{cls} {{ position: relative; z-index: 1; padding: 0 0 3rem; }}'
    if old in src:
        src = src.replace(old, new, 1)
        changes.append(f"  · padding-top retiré : .{cls}")
    else:
        print(f"  ⚠  Non trouvé pour .{cls}")

# Author section a padding: 3rem 0 5rem → 0 0 5rem
OLD_AUTHOR_PAD = '.author-section { position: relative; z-index: 1; padding: 3rem 0 5rem; }'
NEW_AUTHOR_PAD = '.author-section { position: relative; z-index: 1; padding: 0 0 5rem; }'
if OLD_AUTHOR_PAD in src:
    src = src.replace(OLD_AUTHOR_PAD, NEW_AUTHOR_PAD, 1)
    changes.append("  · padding-top retiré : .author-section")
else:
    print("  ⚠  Non trouvé pour .author-section")

changes.append("✓ Padding-top retiré sur toutes les sections")

# ══════════════════════════════════════════════════════════
# 4. RÉGRESSION — Corriger "L'auteur" → "Auteur"
# ══════════════════════════════════════════════════════════
OLD_EYEBROW_AUTH = '<p class="eyebrow">L\'auteur</p>'
NEW_EYEBROW_AUTH = '<p class="eyebrow">Auteur</p>'
if OLD_EYEBROW_AUTH in src:
    src = src.replace(OLD_EYEBROW_AUTH, NEW_EYEBROW_AUTH, 1)
    changes.append("✓ Eyebrow auteur : \"L'auteur\" → \"Auteur\"")
else:
    print("⚠  'L'auteur' non trouvé (déjà corrigé ?)")

# ══════════════════════════════════════════════════════════
# 5. VISUEL — Gradient text sur h1.hero-title em
# ══════════════════════════════════════════════════════════
OLD_TITLE_EM = 'h1.hero-title em { font-style: normal; color: var(--accent); }'
NEW_TITLE_EM = (
    'h1.hero-title em {\n'
    '  font-style: normal;\n'
    '  background: linear-gradient(110deg, var(--accent) 15%, #ffe680 85%);\n'
    '  -webkit-background-clip: text;\n'
    '  -webkit-text-fill-color: transparent;\n'
    '  background-clip: text;\n'
    '}'
)
if OLD_TITLE_EM in src:
    src = src.replace(OLD_TITLE_EM, NEW_TITLE_EM, 1)
    changes.append("✓ Gradient text sur hero em (jaune → jaune clair)")
else:
    print("⚠  Règle h1.hero-title em non trouvée")

# ══════════════════════════════════════════════════════════
# 6. VISUEL — Glow ambiant sur .hero-shell + border accent
# ══════════════════════════════════════════════════════════
OLD_HERO_SHELL = (
    '.hero-shell {\n'
    '  border: 1px solid var(--border);\n'
    '  background: linear-gradient(165deg, rgba(46,52,59,.82), rgba(30,35,39,.96));\n'
    '  border-radius: 18px; padding: 1.8rem;\n'
    '}'
)
NEW_HERO_SHELL = (
    '.hero-shell {\n'
    '  border: 1px solid rgba(252,188,1,.18);\n'
    '  background: linear-gradient(165deg, rgba(46,52,59,.82), rgba(30,35,39,.96));\n'
    '  border-radius: 18px; padding: 1.8rem;\n'
    '  box-shadow: 0 0 80px rgba(252,188,1,.06), 0 24px 60px rgba(0,0,0,.45);\n'
    '}'
)
if OLD_HERO_SHELL in src:
    src = src.replace(OLD_HERO_SHELL, NEW_HERO_SHELL, 1)
    changes.append("✓ Hero shell : border accent + glow ambiant ajoutés")
else:
    print("⚠  .hero-shell non trouvé (structure CSS différente ?)")

# ══════════════════════════════════════════════════════════
# 7. VISUEL — Eyebrow : style pill avec dot coloré
# ══════════════════════════════════════════════════════════
OLD_EYEBROW = (
    '.eyebrow {\n'
    '  display: inline-block;\n'
    '  text-transform: uppercase; letter-spacing: .15em;\n'
    '  color: var(--accent); font-size: .77rem; font-weight: 800;\n'
    '  margin: 0 0 .55rem;\n'
    '}'
)
NEW_EYEBROW = (
    '.eyebrow {\n'
    '  display: inline-flex; align-items: center; gap: .38rem;\n'
    '  text-transform: uppercase; letter-spacing: .13em;\n'
    '  color: var(--accent); font-size: .74rem; font-weight: 800;\n'
    '  margin: 0 0 .8rem;\n'
    '  background: rgba(252,188,1,.07);\n'
    '  border: 1px solid rgba(252,188,1,.22);\n'
    '  border-radius: 100px;\n'
    '  padding: .28rem .75rem;\n'
    '}\n'
    '.eyebrow::before {\n'
    '  content: \'\';\n'
    '  width: 5px; height: 5px; border-radius: 50%;\n'
    '  background: var(--accent);\n'
    '  flex-shrink: 0; opacity: .75;\n'
    '}'
)
if OLD_EYEBROW in src:
    src = src.replace(OLD_EYEBROW, NEW_EYEBROW, 1)
    changes.append("✓ Eyebrow : pill jaune translucide + dot accent")
else:
    print("⚠  .eyebrow non trouvé")

# ══════════════════════════════════════════════════════════
# 8. VISUEL — Glow sur .btn-primary
# ══════════════════════════════════════════════════════════
OLD_BTN_PRIMARY = '.btn-primary { background: var(--accent); color: var(--accent-text); border-color: var(--accent); }'
NEW_BTN_PRIMARY = '.btn-primary { background: var(--accent); color: var(--accent-text); border-color: var(--accent); box-shadow: 0 4px 22px rgba(252,188,1,.3); }'
if OLD_BTN_PRIMARY in src:
    src = src.replace(OLD_BTN_PRIMARY, NEW_BTN_PRIMARY, 1)
    changes.append("✓ btn-primary : glow jaune ajouté")
else:
    print("⚠  .btn-primary non trouvé")

OLD_BTN_PRIMARY_HOVER = '.btn-primary:hover { background: var(--accent-hover); border-color: var(--accent-hover); }'
NEW_BTN_PRIMARY_HOVER = '.btn-primary:hover { background: var(--accent-hover); border-color: var(--accent-hover); box-shadow: 0 4px 30px rgba(252,188,1,.42); }'
if OLD_BTN_PRIMARY_HOVER in src:
    src = src.replace(OLD_BTN_PRIMARY_HOVER, NEW_BTN_PRIMARY_HOVER, 1)
    changes.append("✓ btn-primary:hover : glow intensifié")
else:
    print("⚠  .btn-primary:hover non trouvé")

# ══════════════════════════════════════════════════════════
# 9. VISUEL — Glow text sur .stat-value
# ══════════════════════════════════════════════════════════
OLD_STAT_VALUE = (
    '.stat-value {\n'
    '  font-size: 1.6rem; font-weight: 800;\n'
    '  color: var(--accent); line-height: 1;\n'
    '}'
)
NEW_STAT_VALUE = (
    '.stat-value {\n'
    '  font-size: 1.6rem; font-weight: 800;\n'
    '  color: var(--accent); line-height: 1;\n'
    '  text-shadow: 0 0 22px rgba(252,188,1,.28);\n'
    '}'
)
if OLD_STAT_VALUE in src:
    src = src.replace(OLD_STAT_VALUE, NEW_STAT_VALUE, 1)
    changes.append("✓ stat-value : glow texte accent ajouté")
else:
    print("⚠  .stat-value non trouvé")

# ══════════════════════════════════════════════════════════
# 10. VISUEL — Glow plus fort sur .pricing-suite-card
# ══════════════════════════════════════════════════════════
OLD_SUITE_CARD = (
    '.pricing-suite-card {\n'
    '  margin-top: 1rem;\n'
    '  border: 1px solid rgba(252,188,1,.35);\n'
    '  border-radius: 18px;\n'
    '  background: linear-gradient(165deg, rgba(252,188,1,.08), rgba(35,40,44,.96));\n'
    '  box-shadow: 0 10px 28px rgba(0,0,0,.28);\n'
    '  padding: 1.5rem;\n'
    '}'
)
NEW_SUITE_CARD = (
    '.pricing-suite-card {\n'
    '  margin-top: 1rem;\n'
    '  border: 1px solid rgba(252,188,1,.42);\n'
    '  border-radius: 18px;\n'
    '  background: linear-gradient(165deg, rgba(252,188,1,.1), rgba(35,40,44,.97));\n'
    '  box-shadow: 0 0 60px rgba(252,188,1,.09), 0 16px 40px rgba(0,0,0,.35);\n'
    '  padding: 1.5rem;\n'
    '}'
)
if OLD_SUITE_CARD in src:
    src = src.replace(OLD_SUITE_CARD, NEW_SUITE_CARD, 1)
    changes.append("✓ pricing-suite-card : glow ambiant accent renforcé")
else:
    print("⚠  .pricing-suite-card non trouvé")

# ══════════════════════════════════════════════════════════
# RAPPORT
# ══════════════════════════════════════════════════════════
print()
print("═" * 52)
print("  design2.py — Résultat")
print("═" * 52)
for c in changes:
    print(c)

if src == original:
    print()
    print("⚠  AUCUN CHANGEMENT APPLIQUÉ — vérifier les patterns")
    sys.exit(1)

with open(OUTPUT, 'w', encoding='utf-8') as f:
    f.write(src)

chars_changed = sum(1 for a, b in zip(original, src) if a != b)
print()
print(f"✅  Fichier écrit : {OUTPUT}")
print(f"   Taille : {len(src):,} octets  |  ~{chars_changed:,} caractères modifiés")
