"""Copia os tokens carimbados (512x512) para starter/img/tokens/ e gera starter/img/tokens.json.

    py -I starter/fonte/tokens.py "C:/.../Tokens Nothic"

O tokens.json diz quais artes cada statblock do catálogo ganha, e os grupos avulsos (espécies, classes). Ele fica dentro de
starter/img/ (fora do git, vai no .zip): sem o .zip baixado, o Starter Pack traz só o statblock.
"""
import json, os, re, shutil, sys, unicodedata

# arquivo da pasta (sem .png, sem número) -> nome do statblock em starter/statblocks.json
NOMES = {
    'Aparicao': 'Aparição', 'Cubo Gelationso': 'Cubo Gelatinoso', 'Devorador de Mentes': 'Mind Flayer',
    'Dragao Vermelho': 'Dragão Vermelho Adulto', 'Hydra': 'Hidra', 'Mimic': 'Mímico', 'Ogre': 'Ogro',
    'Strahd': 'Vampiro', 'Cria Vampírica': 'Vampiro',
}
# sem statblock: viram grupos avulsos no Starter Pack (prefixo do arquivo -> grupo, nome do token)
GRUPOS = {'Anao': ('Anões', 'Anão'), 'Dragonborn': ('Draconatos', 'Draconato'), 'Drow': ('Elfos', 'Drow'), 'Elfo': ('Elfos', 'Elfo'),
          'Halfling': ('Halflings', 'Halfling'), 'Tiefling': ('Tieflings', 'Tiefling'), 'Human': ('Humanos', 'Humano')}
CLASSES = {'Artificer': 'Artífice', 'Barbarian': 'Bárbaro', 'Bardo': 'Bardo', 'Bruxo': 'Bruxo', 'Clerigo': 'Clérigo', 'Druida': 'Druida',
           'Feiticeiro': 'Feiticeiro', 'Ladino': 'Ladino', 'Mago': 'Mago', 'Monge': 'Monge', 'Paladin': 'Paladino', 'Patrulheiro': 'Patrulheiro', 'Warrior': 'Guerreiro'}

def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()).strip('-')

raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
origem = sys.argv[1]
nomes = {s['name'] for s in json.load(open(os.path.join(raiz, 'statblocks.json'), encoding='utf-8'))}
destino = os.path.join(raiz, 'img', 'tokens'); os.makedirs(destino, exist_ok=True)

tokens, grupos, sobrou = {}, {}, []
arquivos = [(d, a) for d, _, fs in os.walk(origem) for a in fs]   # subpastas também (Monstros/, ...)
for pasta, arq in sorted(arquivos, key=lambda x: x[1].lower()):
    base, ext = os.path.splitext(arq)
    if ext.lower() != '.png': continue
    chave = re.sub(r'\s*\d+$', '', unicodedata.normalize('NFC', base)).strip()
    chave = next((k for k in NOMES if k.lower() == chave.lower()), chave)   # "MImic 3" -> "Mimic"
    nome, num = NOMES.get(chave, chave), base[len(chave):].strip()
    img = 'starter/img/tokens/' + slug(base) + '.png'
    if nome in nomes: tokens.setdefault(nome, []).append(img)
    if chave in CLASSES: grupos.setdefault('Classes', []).append({'n': CLASSES[chave], 'img': img})   # Druida e Mago: nos dois
    elif chave in GRUPOS: grupos.setdefault(GRUPOS[chave][0], []).append({'n': f'{GRUPOS[chave][1]} {num}'.strip(), 'img': img})
    elif nome not in nomes: sobrou.append(arq); continue
    shutil.copyfile(os.path.join(pasta, arq), os.path.join(raiz, '..', img))

for g in grupos.values(): g.sort(key=lambda t: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', t['n'])])
json.dump({'statblocks': tokens, 'grupos': grupos}, open(os.path.join(raiz, 'img', 'tokens.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(sum(map(len, tokens.values())), 'tokens para', len(tokens), 'statblocks')
print('grupos:', {g: len(v) for g, v in grupos.items()})
print('sem lugar:', sobrou)
print('statblock sem token:', sorted(nomes - tokens.keys()))
