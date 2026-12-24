"""Generates the project card thumbnails in images/ (640x360 SVG), in the same
style as laparoscopic-pipeline.svg. Run from anywhere: python3 tools/make-thumbnails.py"""
import os
OUT = os.path.join(os.path.dirname(__file__), '..', 'images') + os.sep
MUTED, TEXT, LINE, CARD, AQUA, CORAL = '#8C9AA3', '#E6EDF1', '#2E3A40', '#141C21', '#00E5E5', '#FF7260'

def svg(name, comment, title, body, foot_a, foot_b, accent):
    s = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360" font-family="'JetBrains Mono', ui-monospace, monospace">
  <!-- {comment}
       Same style as laparoscopic-pipeline.svg: original artwork, no screenshots. -->
  <rect width="640" height="360" fill="#0B0F12"/>
  <defs>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M24 0H0V24" fill="none" stroke="#18222A" stroke-width="1"/>
    </pattern>
    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0 0L10 5L0 10z" fill="{MUTED}"/>
    </marker>
  </defs>
  <rect width="640" height="360" fill="url(#grid)"/>
{body}
  <!-- Headline -->
  <text x="40" y="58" fill="{TEXT}" font-size="20" font-weight="600">{title}</text>
  <text x="40" y="318" font-size="15"><tspan fill="{accent}">{foot_a}</tspan><tspan fill="{MUTED}"> {foot_b}</tspan></text>
</svg>
'''
    open(OUT + name, 'w').write(s)

arrow = lambda x1, y, x2: f'  <line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{MUTED}" stroke-width="2" marker-end="url(#arrow)"/>\n'
label = lambda x, y, t: f'  <text x="{x}" y="{y}" fill="{MUTED}" font-size="13" text-anchor="middle">{t}</text>\n'

# ---------------------------------------------------------------- Electrical J
B = '#5BC0F8'  # light blue from the old banner
body = f'''
  <!-- Browser window -->
  <rect x="40" y="88" width="360" height="190" rx="10" fill="{CARD}" stroke="{LINE}"/>
  <path d="M40 98a10 10 0 0 1 10-10h340a10 10 0 0 1 10 10v14H40z" fill="#1B252B"/>
  <circle cx="56" cy="100" r="4" fill="{CORAL}"/><circle cx="70" cy="100" r="4" fill="#F5B700"/><circle cx="84" cy="100" r="4" fill="#7CE36B"/>
  <!-- Logo + nav -->
  <rect x="56" y="124" width="22" height="22" rx="5" fill="{B}" fill-opacity="0.2" stroke="{B}"/>
  <path d="M69 127l-7 10h5l-2 7 7-10h-5z" fill="#F5B700"/>
  <g fill="{MUTED}"><rect x="250" y="132" width="28" height="5" rx="2"/><rect x="288" y="132" width="28" height="5" rx="2"/><rect x="326" y="132" width="28" height="5" rx="2"/></g>
  <!-- Hero text -->
  <rect x="56" y="164" width="170" height="10" rx="3" fill="{TEXT}"/>
  <rect x="56" y="182" width="130" height="10" rx="3" fill="{B}"/>
  <rect x="56" y="202" width="150" height="5" rx="2" fill="{MUTED}" opacity="0.6"/>
  <rect x="56" y="214" width="120" height="5" rx="2" fill="{MUTED}" opacity="0.6"/>
  <rect x="56" y="236" width="74" height="20" rx="10" fill="#F5B700"/>
  <rect x="138" y="236" width="74" height="20" rx="10" fill="none" stroke="{B}"/>
  <!-- Service tiles -->
  <g fill="#1B252B" stroke="{LINE}"><rect x="250" y="164" width="44" height="40" rx="6"/><rect x="302" y="164" width="44" height="40" rx="6"/><rect x="250" y="212" width="44" height="40" rx="6"/><rect x="302" y="212" width="44" height="40" rx="6"/></g>
  <g fill="{B}" opacity="0.7"><circle cx="272" cy="184" r="7"/><circle cx="324" cy="184" r="7"/><circle cx="272" cy="232" r="7"/><circle cx="324" cy="232" r="7"/></g>

  <!-- Quote card -->
  <rect x="424" y="88" width="176" height="104" rx="10" fill="{CARD}" stroke="{B}"/>
  <text x="440" y="112" fill="{TEXT}" font-size="13">quote</text>
  <g fill="{MUTED}" font-size="11"><text x="440" y="134">2 x sockets</text><text x="440" y="152">travel (SE1)</text></g>
  <g fill="{MUTED}" font-size="11" text-anchor="end"><text x="584" y="134">£90</text><text x="584" y="152">£10</text></g>
  <line x1="440" y1="162" x2="584" y2="162" stroke="{LINE}"/>
  <text x="440" y="180" fill="{TEXT}" font-size="12">inc. VAT</text>
  <text x="584" y="180" fill="{B}" font-size="13" text-anchor="end">£120</text>

  <!-- Booking calendar -->
  <rect x="424" y="204" width="176" height="74" rx="10" fill="{CARD}" stroke="{LINE}"/>
  <g fill="#1B252B">''' + ''.join(
    f'<rect x="{438 + c*22}" y="{216 + r*18}" width="16" height="12" rx="2"/>' for r in range(3) for c in range(7)) + f'''</g>
  <rect x="504" y="234" width="16" height="12" rx="2" fill="{B}"/>
'''
svg('electricalj.svg', 'Thumbnail for the Electrical J card: website, quote and booking.',
    'Electrical J', body, '8 pages', '· quote calculator · online booking', B)

# ---------------------------------------------------------------- Food app
F = CORAL
rows = ''
for i, (w, c) in enumerate([(120, F), (80, AQUA), (150, F), (60, AQUA)]):
    y = 112 + i * 40
    rows += f'''  <rect x="56" y="{y}" width="230" height="30" rx="6" fill="#1B252B"/>
  <circle cx="74" cy="{y+15}" r="7" fill="{c}" fill-opacity="0.35" stroke="{c}"/>
  <rect x="90" y="{y+8}" width="70" height="6" rx="3" fill="{TEXT}" opacity="0.8"/>
  <rect x="90" y="{y+19}" width="{w*0.6:.0f}" height="4" rx="2" fill="{MUTED}" opacity="0.6"/>
  <!-- edit / delete icons -->
  <g stroke="{MUTED}" stroke-width="1.5" fill="none" stroke-linecap="round">
    <path d="M246 {y+20}l8-8 3 3-8 8h-3z"/>
    <path d="M266 {y+11}h10M268 {y+11}v10h6v-10"/>
  </g>
'''
body = f'''
  <!-- App panel: search + food list -->
  <rect x="40" y="88" width="262" height="196" rx="10" fill="{CARD}" stroke="{LINE}"/>
{rows}
  <!-- Daily total ring -->
  <circle cx="400" cy="186" r="62" fill="none" stroke="#1B252B" stroke-width="16"/>
  <circle cx="400" cy="186" r="62" fill="none" stroke="{F}" stroke-width="16" stroke-linecap="round"
          stroke-dasharray="270 390" transform="rotate(-90 400 186)"/>
  <text x="400" y="182" fill="{TEXT}" font-size="20" text-anchor="middle">kcal</text>
  <text x="400" y="202" fill="{MUTED}" font-size="12" text-anchor="middle">today</text>

  <!-- CRUD actions -->
  <g font-size="13">
    <rect x="498" y="104" width="102" height="30" rx="15" fill="none" stroke="{AQUA}"/><text x="549" y="124" fill="{AQUA}" text-anchor="middle">add</text>
    <rect x="498" y="144" width="102" height="30" rx="15" fill="none" stroke="{LINE}"/><text x="549" y="164" fill="{MUTED}" text-anchor="middle">update</text>
    <rect x="498" y="184" width="102" height="30" rx="15" fill="none" stroke="{LINE}"/><text x="549" y="204" fill="{MUTED}" text-anchor="middle">delete</text>
    <rect x="498" y="224" width="102" height="30" rx="15" fill="none" stroke="{LINE}"/><text x="549" y="244" fill="{MUTED}" text-anchor="middle">search</text>
  </g>
'''
svg('food-app.svg', 'Thumbnail for the food calories tracker card: food list, daily total, CRUD actions.',
    'Food calories tracker', body, 'Node.js · MongoDB', '· register, add, update, search', F)

# ---------------------------------------------------------------- Tic Tac Toe
G = '#7CE36B'
def X(cx, cy, s, col): return f'<path d="M{cx-s} {cy-s}L{cx+s} {cy+s}M{cx+s} {cy-s}L{cx-s} {cy+s}" stroke="{col}" stroke-width="{max(2, s/3):.0f}" stroke-linecap="round"/>'
def O(cx, cy, s, col): return f'<circle cx="{cx}" cy="{cy}" r="{s}" fill="none" stroke="{col}" stroke-width="{max(2, s/3):.0f}"/>'
b3 = [['X', 'O', ''], ['O', 'X', ''], ['', 'O', 'X']]
cells = ''
for r in range(3):
    for c in range(3):
        x, y = 90 + c * 58, 88 + r * 58
        cells += f'<rect x="{x}" y="{y}" width="52" height="52" rx="8" fill="{CARD}" stroke="{LINE}"/>'
        v = b3[r][c]
        if v == 'X': cells += X(x + 26, y + 26, 12, G)
        if v == 'O': cells += O(x + 26, y + 26, 13, CORAL)
# 5x5 board: O needs 5 in a row, here blocked by X
b5 = ['O O X  ', ' X O X ', '  OO X', ' X  O ', '  X  ']
cells5 = ''
pattern = {(0,0):'O',(0,1):'O',(0,2):'X',(1,1):'X',(1,2):'O',(1,3):'X',(2,2):'O',(2,3):'O',(2,4):'X',(3,1):'X',(3,3):'O',(4,2):'X',(2,1):'O'}
for r in range(5):
    for c in range(5):
        x, y = 410 + c * 34, 88 + r * 34
        cells5 += f'<rect x="{x}" y="{y}" width="28" height="28" rx="5" fill="{CARD}" stroke="{LINE}"/>'
        v = pattern.get((r, c))
        if v == 'X': cells5 += X(x + 14, y + 14, 6, G)
        if v == 'O': cells5 += O(x + 14, y + 14, 7, CORAL)
body = f'''
  <!-- 3x3 board with X's winning diagonal -->
  {cells}
  <line x1="102" y1="100" x2="244" y2="242" stroke="{G}" stroke-width="3" stroke-opacity="0.5" stroke-linecap="round"/>
{label(171, 282, "3 × 3")}
  <!-- 5x5 board: O moves twice, X moves once -->
  {cells5}
{label(492, 282, "5 × 5")}
'''
svg('tictactoe.svg', 'Thumbnail for the Tic Tac Toe card: 3x3 board with a win and the 5x5 variant.',
    'Tic Tac Toe', body, '2 modes', '· O moves twice in 5x5 · JavaScript', G)

# ---------------------------------------------------------------- Space Adventure (Unity)
P = '#FF5FC8'
import random
random.seed(4)
stars = ''.join(f'<circle cx="{random.randint(20,620)}" cy="{random.randint(80,290)}" r="{random.choice([1,1,1.5,2])}" fill="{TEXT}" opacity="{random.choice([0.3,0.5,0.8])}"/>' for _ in range(45))
body = f'''
  <!-- Stars -->
  {stars}
  <!-- Planet -->
  <circle cx="540" cy="120" r="34" fill="{P}" fill-opacity="0.2" stroke="{P}"/>
  <ellipse cx="540" cy="120" rx="54" ry="10" fill="none" stroke="{P}" opacity="0.6"/>
  <!-- Platforms (levels) -->
  <g fill="#1B252B" stroke="{AQUA}">
    <rect x="50" y="250" width="130" height="16" rx="4"/>
    <rect x="220" y="208" width="110" height="16" rx="4"/>
    <rect x="370" y="168" width="100" height="16" rx="4"/>
    <rect x="500" y="238" width="100" height="16" rx="4"/>
  </g>
  <!-- Jump path -->
  <path d="M130 238 Q 200 150 260 204" fill="none" stroke="{MUTED}" stroke-dasharray="4 5"/>
  <path d="M290 196 Q 360 110 410 164" fill="none" stroke="{MUTED}" stroke-dasharray="4 5" marker-end="url(#arrow)"/>
  <!-- Player -->
  <rect x="112" y="220" width="22" height="30" rx="6" fill="{P}"/>
  <rect x="117" y="226" width="12" height="8" rx="3" fill="#0B0F12"/>
  <!-- Collectibles -->
  <g fill="#F5B700"><path d="M275 180l4 9 9 1-7 6 2 9-8-5-8 5 2-9-7-6 9-1z"/><path d="M420 140l4 9 9 1-7 6 2 9-8-5-8 5 2-9-7-6 9-1z"/></g>
  <!-- Exit portal -->
  <ellipse cx="560" cy="216" rx="14" ry="22" fill="none" stroke="{AQUA}" stroke-width="3"/>
  <g fill="{MUTED}" font-size="12"><text x="115" y="284" text-anchor="middle">level 1</text><text x="420" y="202" text-anchor="middle">level 2</text><text x="550" y="272" text-anchor="middle">exit</text></g>
'''
svg('space-adventure.svg', 'Thumbnail for the Space Adventure card: platform levels in space.',
    'Space Adventure', body, 'C# · Unity', '· platform game, multiple levels', P)

# ---------------------------------------------------------------- Credit card default
body = f'''
  <!-- Client record: card + feature bars -->
  <rect x="40" y="104" width="150" height="94" rx="12" fill="{CARD}" stroke="{LINE}"/>
  <rect x="56" y="124" width="26" height="18" rx="4" fill="#F5B700" opacity="0.8"/>
  <g fill="{MUTED}" opacity="0.7"><rect x="56" y="160" width="28" height="6" rx="2"/><rect x="90" y="160" width="28" height="6" rx="2"/><rect x="124" y="160" width="28" height="6" rx="2"/></g>
  <rect x="56" y="176" width="70" height="5" rx="2" fill="{MUTED}" opacity="0.5"/>
  <g>''' + ''.join(f'<rect x="{50 + i*6}" y="{262 - h}" width="4" height="{h}" fill="{AQUA}" opacity="0.6"/>' for i, h in enumerate([18,30,12,40,22,34,16,26,38,10,28,20,36,14,24,32,18,42,22,12,30,26,16])) + f'''</g>
{label(115, 280, "23 inputs")}
{arrow(204, 175, 246)}
  <!-- Decision tree -->
  <g stroke="{MUTED}" stroke-width="1.5">
    <line x1="320" y1="112" x2="282" y2="172"/><line x1="320" y1="112" x2="358" y2="172"/>
    <line x1="282" y1="172" x2="262" y2="232"/><line x1="282" y1="172" x2="302" y2="232"/>
    <line x1="358" y1="172" x2="338" y2="232"/><line x1="358" y1="172" x2="378" y2="232"/>
  </g>
  <g fill="{CARD}" stroke="{AQUA}"><circle cx="320" cy="112" r="12"/><circle cx="282" cy="172" r="10"/><circle cx="358" cy="172" r="10"/></g>
  <g stroke="{LINE}"><circle cx="262" cy="232" r="9" fill="{AQUA}" fill-opacity="0.4"/><circle cx="302" cy="232" r="9" fill="{CORAL}" fill-opacity="0.5"/><circle cx="338" cy="232" r="9" fill="{AQUA}" fill-opacity="0.4"/><circle cx="378" cy="232" r="9" fill="{CORAL}" fill-opacity="0.5"/></g>
{label(320, 268, "RF · tree · KNN")}
{arrow(404, 175, 446)}
  <!-- Prediction -->
  <rect x="456" y="118" width="144" height="44" rx="10" fill="{CARD}" stroke="{AQUA}"/>
  <text x="528" y="145" fill="{AQUA}" font-size="14" text-anchor="middle">pays on time</text>
  <rect x="456" y="178" width="144" height="44" rx="10" fill="{CARD}" stroke="{CORAL}"/>
  <text x="528" y="205" fill="{CORAL}" font-size="14" text-anchor="middle">defaults</text>
{label(528, 248, "prediction")}
'''
svg('credit-card.svg', 'Thumbnail for the credit card default card: client data, models, prediction.',
    'Credit card default prediction', body, 'scikit-learn', '· random forest, decision tree, KNN', AQUA)

# ---------------------------------------------------------------- Deep learning classifiers
digit = ['11111110', '11111110', '00000110', '00001100', '00011000', '00110000', '00110000', '00110000']
px = ''.join(f'<rect x="{392 + c*11}" y="{112 + r*11}" width="10" height="10" fill="{TEXT if v=="1" else "#1B252B"}"/>' for r, row in enumerate(digit) for c, v in enumerate(row))
def net(x0):
    nodes = [(x0, 132), (x0, 164), (x0, 196), (x0 + 36, 148), (x0 + 36, 180), (x0 + 72, 164)]
    lines = ''.join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>' for a in nodes[:3] for b in nodes[3:5]) + ''.join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{nodes[5][0]}" y2="{nodes[5][1]}"/>' for a in nodes[3:5])
    return f'<g stroke="{MUTED}" stroke-opacity="0.5">{lines}</g>' + ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{CARD}" stroke="{AQUA}"/>' for x, y in nodes)
body = f'''
  <!-- Task 1: movie review sentiment -->
  <rect x="40" y="104" width="112" height="120" rx="10" fill="{CARD}" stroke="{LINE}"/>
  <g fill="{MUTED}" opacity="0.7">''' + ''.join(f'<rect x="54" y="{122 + i*16}" width="{w}" height="6" rx="3"/>' for i, w in enumerate([84, 70, 80, 52, 76, 60])) + f'''</g>
  <rect x="54" y="138" width="40" height="6" rx="3" fill="{AQUA}"/>
  {net(176)}
  <text x="276" y="160" fill="{AQUA}" font-size="22" text-anchor="middle">+</text>
  <text x="276" y="186" fill="{CORAL}" font-size="22" text-anchor="middle" opacity="0.35">−</text>
{label(160, 256, "movie review → sentiment")}
  <line x1="320" y1="104" x2="320" y2="240" stroke="{LINE}"/>
  <!-- Task 2: handwritten digits -->
  {px}
  {net(500)}
  <text x="600" y="172" fill="{CORAL}" font-size="24" text-anchor="middle">7</text>
{label(480, 256, "handwritten digit → 0–9")}
'''
svg('deep-learning.svg', 'Thumbnail for the deep learning classifiers card: sentiment and digit recognition.',
    'Deep learning classifiers', body, 'TensorFlow · Keras', '· 2 classification tasks', CORAL)

# ---------------------------------------------------------------- Violence in the UK
# Abstract hex tile map (not a real map): darker = fewer incidents.
import math
rows_cols = [[3], [2, 3], [2, 3], [1, 2, 3], [2, 3, 4], [2, 3, 4], [1, 2, 3, 4, 5], [2, 3, 4, 5, 6], [3, 4, 5]]
hexes = [(c, r) for r, cols in enumerate(rows_cols) for c in cols]
shades = [0.15, 0.2, 0.3, 0.25, 0.5, 0.35, 0.3, 0.6, 0.4, 0.55, 0.7, 0.35, 0.65, 0.9,
          0.2, 0.45, 0.6, 0.8, 1.0, 0.55, 0.4, 0.7, 0.85, 0.5, 0.3, 0.45, 0.6]
def hexpath(cx, cy, r=13):
    pts = [(cx + r*math.cos(math.radians(60*i+30)), cy + r*math.sin(math.radians(60*i+30))) for i in range(6)]
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z'
hx = ''.join(f'<path d="{hexpath(70 + c*23 + (11.5 if r%2 else 0), 92 + r*19)}" fill="{CORAL}" fill-opacity="{s}" stroke="#0B0F12" stroke-width="2"/>' for (c, r), s in zip(hexes, shades))
bars = [70, 112, 58, 140, 96, 84]
chart = ''.join(f'<rect x="{340 + i*42}" y="{262 - h}" width="28" height="{h}" rx="3" fill="{AQUA}" fill-opacity="{0.35 + 0.1*i}"/>' for i, h in enumerate(bars))
body = f'''
  <!-- Abstract hex tile map; shading stands for incident rate -->
  {hx}
  <g font-size="11" fill="{MUTED}"><rect x="60" y="272" width="12" height="8" fill="{CORAL}" fill-opacity="0.2"/><text x="78" y="280">low</text>
  <rect x="114" y="272" width="12" height="8" fill="{CORAL}"/><text x="132" y="280">high</text></g>
  <!-- Bar chart by category -->
  <line x1="330" y1="262" x2="600" y2="262" stroke="{LINE}"/>
  <line x1="330" y1="110" x2="330" y2="262" stroke="{LINE}"/>
  {chart}
{label(465, 284, "incidents by category")}
'''
svg('uk-violence.svg', 'Thumbnail for the violent crime card: shaded tile map and bar chart (illustrative, not real data).',
    'Violent crime, England &amp; Wales', body, 'GeoPandas', '· pandas · Matplotlib', CORAL)

# ---------------------------------------------------------------- Metal or rock (KNN)
wave = 'M40 175 ' + ' '.join(f'L{40 + i*4} {175 + 34*math.sin(i*0.55)*math.sin(i*0.09):.1f}' for i in range(46))
random.seed(7)
pts_a = [(random.gauss(430, 34), random.gauss(150, 26)) for _ in range(14)]
pts_b = [(random.gauss(530, 30), random.gauss(220, 24)) for _ in range(14)]
scatter = ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{AQUA}" fill-opacity="0.7"/>' for x, y in pts_a)
scatter += ''.join(f'<rect x="{x-4.5:.0f}" y="{y-4.5:.0f}" width="9" height="9" fill="{CORAL}" fill-opacity="0.7"/>' for x, y in pts_b)
body = f'''
  <!-- Sound recording -->
  <rect x="30" y="118" width="200" height="114" rx="10" fill="{CARD}" stroke="{LINE}"/>
  <path d="{wave}" fill="none" stroke="{AQUA}" stroke-width="2" transform="translate(0 0)"/>
{label(130, 256, "sonar signal")}
{arrow(244, 175, 300)}
  <!-- Feature space: k nearest neighbours around a new point -->
  <rect x="340" y="94" width="260" height="170" rx="10" fill="none" stroke="{LINE}"/>
  {scatter}
  <circle cx="478" cy="186" r="46" fill="none" stroke="{TEXT}" stroke-dasharray="4 4" opacity="0.6"/>
  <circle cx="478" cy="186" r="7" fill="#F5B700"/>
  <g font-size="12"><text x="360" y="118" fill="{AQUA}">● metal</text><text x="520" y="118" fill="{CORAL}">■ rock</text></g>
{label(470, 284, "k nearest neighbours")}
'''
svg('metal-or-rock.svg', 'Thumbnail for the Metal or rock card: recording to KNN classification.',
    'Metal or rock?', body, 'KNN', '· Minkowski, Manhattan, Euclidean', AQUA)
print('done')
