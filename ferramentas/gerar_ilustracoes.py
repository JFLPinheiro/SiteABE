"""Ilustrações vetoriais dos produtos (estilo 'foto de catálogo' em flat com sombreado).
Uso: python ferramentas/gerar_ilustracoes.py src/static/img/produtos
Todas próprias, sem referência a marcas. Rotuladas no site como 'Imagem ilustrativa'.
"""
import sys, os
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

INK = '#1d2433'


def svg(body, defs=''):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" width="600" height="600">
<defs>
<radialGradient id="sh" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#0a2152" stop-opacity=".28"/><stop offset="1" stop-color="#0a2152" stop-opacity="0"/></radialGradient>
<linearGradient id="hl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".45"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="dk" x1="0" y1="0" x2="0" y2="1"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".28"/></linearGradient>
{defs}
</defs>
{body}
</svg>
'''


def sombra(cx=300, cy=535, rx=210, ry=26):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#sh)"/>'


def costura(d, cor='#f3d38a', w=3):
    return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{w}" stroke-dasharray="7 6" stroke-linecap="round" opacity=".9"/>'


def forma(d, cor, contorno=None, w=3):
    c = contorno or 'rgba(0,0,0,.35)'
    return (f'<path d="{d}" fill="{cor}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="url(#dk)"/><path d="{d}" fill="url(#hl)"/>')


# ---------------------------------------------------------------- calçados
def bota(cor, sola='#26211d', bico=False, costura_cor='#e9c27a', sem_cadarco=False):
    cano = 'M190 95 L330 95 Q340 95 342 108 L350 300 Q352 330 380 342 L470 372 Q520 388 528 432 L530 452 L150 452 L156 300 L176 110 Q178 95 190 95Z'
    lingua = 'M232 92 L296 92 L304 300 L226 300Z'
    s = [sombra(rx=230)]
    s.append(forma(cano, cor))
    s.append(f'<path d="M150 452 L530 452 L532 478 Q532 498 512 498 L162 498 Q146 498 146 482Z" fill="{sola}"/>')
    s.append('<path d="M148 466 L532 466" stroke="#000" stroke-opacity=".35" stroke-width="3"/>')
    for x in range(170, 520, 26):
        s.append(f'<rect x="{x}" y="484" width="14" height="12" rx="3" fill="#000" opacity=".25"/>')
    s.append(f'<path d="M176 110 Q260 128 342 108 L344 132 Q260 152 174 134Z" fill="#000" opacity=".18"/>')  # colarinho
    if not sem_cadarco:
        s.append(forma(lingua, cor))
        for i, y in enumerate(range(130, 300, 30)):
            s.append(f'<circle cx="224" cy="{y}" r="6" fill="#c9c9c9" stroke="#555" stroke-width="2"/><circle cx="306" cy="{y}" r="6" fill="#c9c9c9" stroke="#555" stroke-width="2"/>')
            s.append(f'<path d="M224 {y} L306 {y + 30}" stroke="#d9c39a" stroke-width="5" stroke-linecap="round"/>' if y < 270 else '')
        s.append('<path d="M262 300 q-30 22 -48 8 M262 300 q26 26 44 10" stroke="#d9c39a" stroke-width="5" fill="none" stroke-linecap="round"/>')
    else:
        s.append('<path d="M200 120 L236 120 L244 300 L196 300Z" fill="#111" opacity=".85"/>')  # elástico lateral
        for y in range(130, 300, 14):
            s.append(f'<path d="M200 {y} L240 {y}" stroke="#444" stroke-width="2"/>')
    s.append(costura('M164 430 L520 430'))
    s.append(costura('M300 312 Q330 346 400 362 L470 384'))
    if bico:
        s.append('<path d="M420 360 Q505 380 522 432 L522 448 L408 448 Z" fill="#000" opacity=".12"/>')
    s.append(costura('M176 300 L330 300', costura_cor))
    return svg(''.join(s))


def botina(cor, elastico=True, bico_pvc=False):
    corpo = 'M180 210 L320 210 Q332 212 334 226 L344 318 Q352 340 384 350 L474 378 Q522 394 528 434 L530 452 L150 452 L158 320 L170 222 Q172 210 180 210Z'
    s = [sombra(rx=230), forma(corpo, cor)]
    s.append('<path d="M150 452 L530 452 L532 478 Q532 498 512 498 L162 498 Q146 498 146 482Z" fill="#1b1b1b"/>')
    for x in range(170, 520, 26):
        s.append(f'<rect x="{x}" y="484" width="14" height="12" rx="3" fill="#000" opacity=".35"/>')
    if elastico:
        s.append('<path d="M210 214 L260 214 L270 330 L214 330 Z" fill="#111"/>')
        for y in range(224, 330, 12):
            s.append(f'<path d="M212 {y} L268 {y}" stroke="#3a3a3a" stroke-width="2"/>')
    s.append('<path d="M300 205 q14 -30 30 -2" stroke="#555" stroke-width="8" fill="none" stroke-linecap="round"/>')  # puxador
    s.append(costura('M164 430 L520 430', '#bdbdbd'))
    s.append(costura('M290 336 Q336 356 410 368 L476 392', '#bdbdbd'))
    if bico_pvc:
        s.append('<path d="M424 362 Q508 384 524 434 L524 448 L414 448 Z" fill="#3b3b3b"/>')
    return svg(''.join(s))


def bota_pvc():
    corpo = 'M200 70 L340 70 Q352 70 352 84 L356 330 Q360 352 392 362 L476 386 Q520 400 526 438 L528 456 L160 456 L170 330 L186 84 Q188 70 200 70Z'
    s = [sombra(rx=225), forma(corpo, '#f4f6f8', '#9aa3ad')]
    s.append('<path d="M186 84 Q270 100 352 84 L352 112 Q270 128 184 112Z" fill="#e3c21b"/>')
    s.append('<path d="M160 456 L528 456 L530 480 Q530 500 510 500 L170 500 Q156 500 156 486Z" fill="#e3c21b" stroke="#b39812" stroke-width="3"/>')
    for x in range(176, 516, 24):
        s.append(f'<rect x="{x}" y="486" width="12" height="12" rx="3" fill="#000" opacity=".22"/>')
    s.append('<path d="M206 130 L214 420" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".7"/>')
    return svg(''.join(s))


def palmilha():
    p = 'M130 330 Q120 250 190 232 Q260 218 330 236 Q420 260 470 236 Q520 214 528 262 Q536 318 470 330 Q400 342 330 352 Q230 368 170 366 Q136 364 130 330Z'
    s = [sombra(rx=230, cy=420), forma(p, '#3d7ec9', '#1d4f86')]
    s.append('<path d="M170 300 Q260 280 330 296 Q420 312 480 290" stroke="#9cc4ee" stroke-width="4" fill="none" stroke-dasharray="2 10" stroke-linecap="round"/>')
    for i in range(10):
        x = 200 + i * 30
        s.append(f'<circle cx="{x}" cy="{314 - (i % 2) * 12}" r="4" fill="#9cc4ee"/>')
    s.append('<path d="M130 330 Q120 250 190 232" stroke="#fff" stroke-width="6" fill="none" opacity=".5"/>')
    return svg(''.join(s))


# ------------------------------------------------------- respiratória/auditiva
def mascara():
    s = [sombra(rx=180)]
    s.append('<path d="M150 230 Q60 250 80 330 Q100 390 170 380" stroke="#e46c2e" stroke-width="10" fill="none" stroke-linecap="round"/>')
    s.append('<path d="M450 230 Q540 250 520 330 Q500 390 430 380" stroke="#e46c2e" stroke-width="10" fill="none" stroke-linecap="round"/>')
    cup = 'M300 120 Q440 130 470 250 Q490 360 400 430 Q350 470 300 472 Q250 470 200 430 Q110 360 130 250 Q160 130 300 120Z'
    s.append(forma(cup, '#f7f7f3', '#b9b6a8'))
    s.append('<path d="M300 124 L300 470" stroke="#d8d5c8" stroke-width="4"/>')
    s.append('<path d="M190 175 Q300 150 410 175" stroke="#a7a9ad" stroke-width="12" fill="none" stroke-linecap="round"/>')  # clipe nasal
    for y in range(200, 440, 28):
        s.append(f'<path d="M170 {y} Q300 {y - 18} 430 {y}" stroke="#e7e4d8" stroke-width="2" fill="none"/>')
    s.append('<path d="M150 230 Q300 200 450 230" stroke="#e46c2e" stroke-width="8" fill="none" opacity=".0"/>')
    s.append('<text x="300" y="400" font-family="Arial,sans-serif" font-size="30" font-weight="700" fill="#b0ad9e" text-anchor="middle">PFF2</text>')
    return svg(''.join(s))


def plug():
    s = [sombra(rx=200)]
    s.append('<path d="M180 250 Q160 420 300 440 Q440 420 420 250" stroke="#2a6fd6" stroke-width="7" fill="none" stroke-linecap="round"/>')
    for cx in (180, 420):
        s.append(f'<g transform="translate({cx} 210)">'
                 '<path d="M-36 -10 Q-40 -70 0 -82 Q40 -70 36 -10 Q30 20 0 26 Q-30 20 -36 -10Z" fill="#f28a1d" stroke="#b65d08" stroke-width="3"/>'
                 '<path d="M-28 -6 Q0 6 28 -6 M-32 -30 Q0 -18 32 -30 M-30 -54 Q0 -44 30 -54" stroke="#c96a0d" stroke-width="3" fill="none"/>'
                 '<path d="M-20 -60 Q-22 -30 -12 -10" stroke="#fff" stroke-width="7" fill="none" opacity=".45" stroke-linecap="round"/>'
                 '<rect x="-8" y="24" width="16" height="22" rx="4" fill="#2a6fd6"/></g>')
    return svg(''.join(s))


def abafador():
    s = [sombra(rx=200)]
    s.append('<path d="M150 330 Q140 110 300 100 Q460 110 450 330" stroke="#25313f" stroke-width="30" fill="none" stroke-linecap="round"/>')
    s.append('<path d="M160 300 Q160 130 300 122 Q440 130 440 300" stroke="#47566a" stroke-width="8" fill="none"/>')
    for cx in (150, 450):
        s.append(f'<rect x="{cx - 26}" y="290" width="52" height="40" rx="10" fill="#9aa4b1"/>')
        s.append(forma(f'M{cx - 70} 340 Q{cx - 76} 300 {cx} 300 Q{cx + 76} 300 {cx + 70} 340 L{cx + 66} 450 Q{cx + 60} 500 {cx} 500 Q{cx - 60} 500 {cx - 66} 450Z', '#3e9636', '#1f5c1b'))
        s.append(f'<ellipse cx="{cx}" cy="400" rx="38" ry="64" fill="#000" opacity=".12"/>')
    return svg(''.join(s))


# ------------------------------------------------------------ óculos / face
def oculos():
    s = [sombra(rx=220, cy=470)]
    s.append('<path d="M70 300 Q60 250 110 238 L120 270 Q100 280 102 310" stroke="#1d2433" stroke-width="14" fill="none" stroke-linecap="round"/>')
    s.append('<path d="M530 300 Q540 250 490 238 L480 270 Q500 280 498 310" stroke="#1d2433" stroke-width="14" fill="none" stroke-linecap="round"/>')
    lens = 'M100 236 Q300 196 500 236 Q512 300 470 352 Q420 392 340 372 Q312 362 300 330 Q288 362 260 372 Q180 392 130 352 Q88 300 100 236Z'
    s.append(f'<path d="{lens}" fill="#bfe1ff" fill-opacity=".55" stroke="#1d2433" stroke-width="10" stroke-linejoin="round"/>')
    s.append('<path d="M140 260 Q200 248 250 250 L210 330 Q160 330 140 300Z" fill="#fff" opacity=".55"/>')
    s.append('<path d="M100 236 Q300 196 500 236" stroke="#3e9636" stroke-width="12" fill="none" stroke-linecap="round"/>')
    s.append('<path d="M280 328 Q300 300 320 328" stroke="#1d2433" stroke-width="8" fill="none"/>')
    return svg(''.join(s))


def protetor_facial():
    s = [sombra(rx=190)]
    s.append('<path d="M150 170 Q300 90 450 170" stroke="#1d2433" stroke-width="22" fill="none" stroke-linecap="round"/>')
    s.append('<path d="M170 150 Q300 70 430 150" stroke="#3a4a63" stroke-width="10" fill="none"/>')
    s.append('<rect x="140" y="160" width="320" height="34" rx="12" fill="#2b3a52"/>')
    vis = 'M150 194 L450 194 Q470 330 440 480 Q300 520 160 480 Q130 330 150 194Z'
    s.append(f'<path d="{vis}" fill="#d9f0ff" fill-opacity=".55" stroke="#7aa7c8" stroke-width="5"/>')
    s.append('<path d="M190 220 L250 220 L200 470 L170 460Z" fill="#fff" opacity=".55"/>')
    s.append('<circle cx="160" cy="177" r="12" fill="#9aa4b1"/><circle cx="440" cy="177" r="12" fill="#9aa4b1"/>')
    return svg(''.join(s))


# ---------------------------------------------------------------------- luvas
def luva(cor, punho, palma=None, pontos=None, linha=None, padrao_tricot=False):
    mao = ('M212 470 L204 300 Q150 260 120 214 Q104 186 128 176 Q150 170 168 196 L214 250 '
           'L206 120 Q206 94 230 94 Q252 94 254 120 L262 228 L266 84 Q268 58 292 58 Q316 60 316 86 L314 226 '
           'L332 98 Q336 74 358 76 Q380 80 378 104 L362 236 L392 146 Q400 124 420 130 Q440 138 432 162 L402 300 L396 470Z')
    s = [sombra(rx=170, cy=548)]
    s.append(forma(mao, cor, linha))
    if palma:
        s.append(f'<path d="M206 300 Q300 340 402 300 L398 380 Q300 410 208 380Z" fill="{palma}" opacity=".9"/>')
    if padrao_tricot:
        for y in range(120, 470, 14):
            s.append(f'<path d="M200 {y} L410 {y}" stroke="#000" stroke-opacity=".06" stroke-width="2"/>')
    if pontos:
        for i, (x, y) in enumerate([(x, y) for y in range(250, 440, 28) for x in range(226, 392, 28)]):
            s.append(f'<circle cx="{x + (14 if (y // 28) % 2 else 0)}" cy="{y}" r="5" fill="{pontos}"/>')
    s.append(f'<path d="M200 470 L408 470 L414 540 L194 540Z" fill="{punho}" stroke="rgba(0,0,0,.3)" stroke-width="3"/>')
    for y in range(482, 540, 10):
        s.append(f'<path d="M198 {y} L410 {y}" stroke="#000" stroke-opacity=".12" stroke-width="2"/>')
    return svg(''.join(s))


# ------------------------------------------------------------------- vestimentas
def avental(cor, contorno, tiras='#5b4636', costura_cor='#e9d7b0'):
    s = [sombra(rx=180, cy=560)]
    s.append(f'<path d="M232 120 Q300 30 368 120" stroke="{tiras}" stroke-width="12" fill="none"/>')
    corpo = 'M232 110 L368 110 L372 220 Q440 230 452 250 L470 520 Q300 548 130 520 L148 250 Q160 230 228 220Z'
    s.append(forma(corpo, cor, contorno))
    s.append(f'<path d="M150 250 Q90 260 70 300" stroke="{tiras}" stroke-width="12" fill="none" stroke-linecap="round"/>')
    s.append(f'<path d="M450 250 Q510 260 530 300" stroke="{tiras}" stroke-width="12" fill="none" stroke-linecap="round"/>')
    s.append(costura('M240 124 L360 124 M156 262 L146 510 M444 262 L456 510', costura_cor))
    return svg(''.join(s))


def blusao(cor='#a9a39a', contorno='#6f6a62'):
    s = [sombra(rx=230, cy=560)]
    corpo = ('M230 90 Q300 120 370 90 L470 130 Q520 150 530 200 L560 420 L490 430 L468 260 L460 520 L140 520 L132 260 '
             'L110 430 L40 420 L70 200 Q80 150 130 130Z')
    s.append(forma(corpo, cor, contorno))
    s.append('<path d="M230 90 Q300 150 370 90 L360 120 Q300 170 240 120Z" fill="#000" opacity=".15"/>')
    s.append('<path d="M300 140 L300 520" stroke="#6f6a62" stroke-width="4"/>')
    for y in range(180, 500, 60):
        s.append(f'<circle cx="300" cy="{y}" r="7" fill="#5b5650"/>')
    s.append(costura('M140 510 L460 510 M44 410 L108 420 M556 410 L492 420', '#e9d7b0'))
    return svg(''.join(s))


def colete():
    s = [sombra(rx=200, cy=560)]
    corpo = 'M200 90 L250 90 Q300 190 350 90 L400 90 Q420 150 450 190 L460 520 L140 520 L150 190 Q180 150 200 90Z'
    s.append(forma(corpo, '#ff7a1a', '#c4540a'))
    for y in (300, 400):
        s.append(f'<rect x="146" y="{y}" width="308" height="34" fill="#d9dde2"/>'
                 f'<rect x="146" y="{y + 6}" width="308" height="10" fill="#fff" opacity=".8"/>')
    s.append('<path d="M200 90 L182 300 M400 90 L418 300" stroke="#d9dde2" stroke-width="30"/>')
    s.append('<path d="M300 200 L300 520" stroke="#c4540a" stroke-width="4"/>')
    return svg(''.join(s))


def mangote(cor='#a9a39a', contorno='#6f6a62'):
    s = [sombra(rx=200, cy=520)]
    corpo = 'M120 200 Q300 150 480 200 L460 330 Q300 300 140 330Z'
    s.append(f'<g transform="rotate(-18 300 300)">{forma(corpo, cor, contorno)}'
             '<rect x="108" y="196" width="30" height="140" rx="8" fill="#5b5650" transform="rotate(-6 120 260)"/>'
             '<rect x="462" y="196" width="30" height="140" rx="8" fill="#5b5650" transform="rotate(6 480 260)"/>'
             + costura('M150 222 Q300 180 450 222 M156 312 Q300 284 444 312', '#e9d7b0') + '</g>')
    return svg(''.join(s))


def perneira(cor='#a9a39a', contorno='#6f6a62'):
    s = [sombra(rx=150, cy=560)]
    corpo = 'M220 80 L380 80 Q392 300 410 480 Q300 540 190 480 Q208 300 220 80Z'
    s.append(forma(corpo, cor, contorno))
    for y in (140, 260, 380):
        s.append(f'<rect x="170" y="{y}" width="260" height="22" rx="6" fill="#2b2b2b"/><rect x="404" y="{y - 4}" width="30" height="30" rx="4" fill="none" stroke="#c9c9c9" stroke-width="5"/>')
    s.append(costura('M232 96 Q224 300 206 470 M368 96 Q376 300 394 470', '#e9d7b0'))
    return svg(''.join(s))


def touca(variante):
    cor, contorno = '#1f3f7a', '#0f2652'
    s = [sombra(rx=190, cy=480)]
    copa = 'M130 380 Q120 170 300 150 Q480 170 470 380Z'
    s.append(forma(copa, cor, contorno))
    s.append('<path d="M300 152 L300 380 M210 175 Q190 280 200 380 M390 175 Q410 280 400 380" stroke="#0f2652" stroke-width="3" fill="none"/>')
    if variante == 'elastico':
        s.append('<path d="M126 372 Q300 410 474 372 L476 410 Q300 450 124 410Z" fill="#16305f"/>')
        for x in range(140, 470, 14):
            s.append(f'<path d="M{x} 384 L{x} 420" stroke="#0b1f45" stroke-width="2"/>')
    elif variante == 'cordao':
        s.append('<path d="M126 372 Q300 410 474 372 L476 400 Q300 438 124 400Z" fill="#16305f"/>')
        s.append('<path d="M300 410 q-20 40 -50 70 M300 410 q24 40 56 66" stroke="#e9d7b0" stroke-width="7" fill="none" stroke-linecap="round"/>')
        s.append('<circle cx="250" cy="482" r="10" fill="#e9d7b0"/><circle cx="356" cy="478" r="10" fill="#e9d7b0"/>')
    else:
        s.append('<path d="M126 372 Q300 410 474 372 L474 392 Q300 430 126 392Z" fill="#16305f"/>')
    s.append(costura('M140 368 Q300 404 460 368', '#9fb3dc'))
    return svg(''.join(s))


def cinta():
    s = [sombra(rx=230, cy=500)]
    s.append('<path d="M200 330 L230 80 M400 330 L370 80" stroke="#2b2b2b" stroke-width="22" stroke-linecap="round"/>')
    s.append('<path d="M200 330 L230 80 M400 330 L370 80" stroke="#3e9636" stroke-width="5" stroke-dasharray="10 8"/>')
    corpo = 'M70 300 Q300 250 530 300 L530 430 Q300 380 70 430Z'
    s.append(forma(corpo, '#2b2f36', '#111'))
    s.append('<path d="M70 330 Q300 280 530 330 M70 400 Q300 350 530 400" stroke="#3e9636" stroke-width="5" fill="none"/>')
    for x in (230, 300, 370):
        s.append(f'<path d="M{x} 290 L{x} 400" stroke="#111" stroke-width="4"/>')
    s.append('<rect x="460" y="300" width="80" height="120" rx="10" fill="#555"/>')
    return svg(''.join(s))


ILUSTRACOES = {
    'bota-nobuck-marrom': bota('#8a5a35'),
    'bota-nobuck-preta': bota('#2d2d30', costura_cor='#9a9a9a'),
    'bota-bico-aco': bota('#3a2a20', bico=True),
    'bota-sem-bico': bota('#6b4a32'),
    'botina-bico-aco': botina('#5a3a24', elastico=False),
    'bota-flex-elastico': botina('#262628', elastico=True, bico_pvc=True),
    'bota-pvc': bota_pvc(),
    'palmilha-eva': palmilha(),
    'mascara-pff2': mascara(),
    'protetor-plug-cordao': plug(),
    'abafador': abafador(),
    'oculos': oculos(),
    'protetor-facial': protetor_facial(),
    'luva-vaqueta': luva('#e2c79a', '#b6905a', linha='#9c7a48'),
    'luva-tricotada-pigmento': luva('#f4f4ef', '#3b6fc4', pontos='#3b6fc4', padrao_tricot=True, linha='#b9b6a8'),
    'luva-corte': luva('#8f969e', '#4a525c', palma='#3a404a', padrao_tricot=True),
    'luva-mista-raspa': luva('#c9c2b6', '#3b6fc4', palma='#a09888', linha='#7a7468'),
    'avental-raspa': avental('#a9a39a', '#6f6a62'),
    'avental-trevira': avental('#e9ecef', '#9aa3ad', tiras='#9aa3ad', costura_cor='#9aa3ad'),
    'blusao-raspa': blusao(),
    'colete-refletivo': colete(),
    'mangote-raspa': mangote(),
    'perneira-raspa': perneira(),
    'touca-elastico': touca('elastico'),
    'touca-simples': touca('simples'),
    'touca-cordao': touca('cordao'),
    'cinta-ergonomica': cinta(),
}

for nome, conteudo in ILUSTRACOES.items():
    with open(os.path.join(OUT, nome + '.svg'), 'w') as f:
        f.write(conteudo)
print(len(ILUSTRACOES), 'ilustrações')
