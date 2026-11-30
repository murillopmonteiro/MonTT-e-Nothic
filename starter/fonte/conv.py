"""SRD 5.2 (5e-bits JSON) -> starter/statblocks.json. Antes, baixe para esta pasta (não vão no git):
  https://raw.githubusercontent.com/5e-bits/5e-database/main/src/2024/en/5e-SRD-Monsters.json  -> m24.json
  https://raw.githubusercontent.com/5e-bits/5e-database/main/src/2014/en/5e-SRD-Monsters.json  -> m14.json (só o Orc)
pt.json tem os textos traduzidos à mão. Etapa 1: `py -I conv.py dump` gera textos.json (inglês com macros).
Etapa 2: `py -I conv.py build pt.json saida.json` junta a tradução."""
import json, re, sys, os

AQUI = os.path.dirname(os.path.abspath(__file__))
SRD24 = {m['name']: m for m in json.load(open(os.path.join(AQUI, 'm24.json'), encoding='utf-8'))}
SRD14 = {m['name']: m for m in json.load(open(os.path.join(AQUI, 'm14.json'), encoding='utf-8'))}

# nome no SRD -> (nome no Nothic, tag)
LISTA = [('Kobold Warrior', 'Kobold', 'foe'), ('Goblin Warrior', 'Goblin', 'foe'), ('Worg', 'Worg', 'foe'), ('Skeleton', 'Esqueleto', 'foe'),
  ('Shadow', 'Sombra', 'foe'), ('Zombie', 'Zumbi', 'foe'), ('14:Orc', 'Orc', 'foe'), ('Gnoll Warrior', 'Gnoll', 'foe'), ('Bugbear Warrior', 'Bugbear', 'foe'),
  ('Ghoul', 'Carniçal', 'foe'), ('Gelatinous Cube', 'Cubo Gelatinoso', 'foe'), ('Mimic', 'Mímico', 'foe'), ('Ogre', 'Ogro', 'foe'), ('Owlbear', 'Owlbear', 'foe'),
  ('Doppelganger', 'Doppelganger', 'foe'), ('Wraith', 'Aparição', 'foe'), ('Hydra', 'Hidra', 'foe'), ('Vampire, Vampire Form', 'Vampiro', 'foe'),
  ('Adult Red Dragon', 'Dragão Vermelho Adulto', 'foe'), ('Lich', 'Lich', 'foe'), ('Tarrasque', 'Tarrasque', 'foe'),
  ('Priest Acolyte', 'Acólito', 'npc'), ('Assassin', 'Assassino', 'foe'), ('Bandit', 'Bandido', 'foe'), ('Bandit Captain', 'Capitão Bandido', 'foe'),
  ('Berserker', 'Berserker', 'foe'), ('Knight', 'Cavaleiro', 'npc'), ('Cultist', 'Cultista', 'foe'), ('Druid', 'Druida', 'npc'), ('Guard', 'Guarda', 'npc'),
  ('Mage', 'Mago', 'npc'), ('Noble', 'Nobre', 'npc'), ('Commoner', 'Plebeu', 'npc'), ('Priest', 'Sacerdote', 'npc')]

ATRS = [('strength', 'for', 'STR'), ('dexterity', 'des', 'DEX'), ('constitution', 'con', 'CON'), ('intelligence', 'int', 'INT'), ('wisdom', 'sab', 'WIS'), ('charisma', 'car', 'CHA')]
TAM = {'Tiny': 'Miúdo', 'Small': 'Pequeno', 'Medium': 'Médio', 'Large': 'Grande', 'Huge': 'Enorme', 'Gargantuan': 'Imenso'}
TIPO = {'aberration': 'aberração', 'beast': 'besta', 'celestial': 'celestial', 'construct': 'constructo', 'dragon': 'dragão', 'elemental': 'elemental',
  'fey': 'fada', 'fiend': 'corruptor', 'giant': 'gigante', 'humanoid': 'humanoide', 'monstrosity': 'monstruosidade', 'ooze': 'limo', 'plant': 'planta', 'undead': 'morto-vivo'}
TEND = {'lawful good': 'leal e bom', 'neutral good': 'neutro e bom', 'chaotic good': 'caótico e bom', 'lawful neutral': 'leal e neutro', 'neutral': 'neutro',
  'chaotic neutral': 'caótico e neutro', 'lawful evil': 'leal e mau', 'neutral evil': 'neutro e mau', 'chaotic evil': 'caótico e mau', 'unaligned': 'sem tendência',
  'neutral evil or chaotic evil': 'neutro e mau', 'any alignment': 'qualquer tendência'}
DANO = {'acid': 'ácido', 'bludgeoning': 'concussão', 'cold': 'frio', 'fire': 'fogo', 'force': 'energia', 'lightning': 'elétrico', 'necrotic': 'necrótico',
  'piercing': 'perfurante', 'poison': 'veneno', 'psychic': 'psíquico', 'radiant': 'radiante', 'slashing': 'cortante', 'thunder': 'trovejante'}
COND = {'blinded': 'cego', 'charmed': 'enfeitiçado', 'deafened': 'surdo', 'exhaustion': 'exaustão', 'frightened': 'amedrontado', 'grappled': 'agarrado',
  'incapacitated': 'incapacitado', 'invisible': 'invisível', 'paralyzed': 'paralisado', 'petrified': 'petrificado', 'poisoned': 'envenenado', 'prone': 'caído',
  'restrained': 'contido', 'stunned': 'atordoado', 'unconscious': 'inconsciente'}
SENT = {'darkvision': 'visão no escuro', 'blindsight': 'percepção às cegas', 'tremorsense': 'sentido sísmico', 'truesight': 'visão verdadeira'}
PER = {'acrobatics': 'acrobacia', 'animal-handling': 'adestrar', 'arcana': 'arcanismo', 'athletics': 'atletismo', 'performance': 'atuacao', 'deception': 'enganacao',
  'stealth': 'furtividade', 'history': 'historia', 'intimidation': 'intimidacao', 'insight': 'intuicao', 'investigation': 'investigacao', 'medicine': 'medicina',
  'nature': 'natureza', 'perception': 'percepcao', 'persuasion': 'persuasao', 'sleight-of-hand': 'prestidigitacao', 'religion': 'religiao', 'survival': 'sobrevivencia'}
PER_ATR = {'acrobacia': 'des', 'adestrar': 'sab', 'arcanismo': 'int', 'atletismo': 'for', 'atuacao': 'car', 'enganacao': 'car', 'furtividade': 'des', 'historia': 'int',
  'intimidacao': 'car', 'intuicao': 'sab', 'investigacao': 'int', 'medicina': 'sab', 'natureza': 'int', 'percepcao': 'sab', 'persuasao': 'car',
  'prestidigitacao': 'des', 'religiao': 'int', 'sobrevivencia': 'sab'}
IDIOMA = {'Common': 'Comum', 'Goblin': 'Goblin', 'Draconic': 'Dracônico', 'Orc': 'Orc', 'Gnoll': 'Gnoll', 'Giant': 'Gigante', 'Abyssal': 'Abissal',
  'Infernal': 'Infernal', 'Elvish': 'Élfico', 'Dwarvish': 'Anão', 'Sylvan': 'Silvestre', 'Celestial': 'Celestial', 'Druidic': 'Druídico',
  "Thieves' Cant": 'Gíria de Ladrão', 'Thieves’ Cant': 'Gíria de Ladrão'}

mod = lambda v: (v - 10) // 2
nd_txt = lambda cr: {0.125: '1/8', 0.25: '1/4', 0.5: '1/2'}.get(cr, str(int(cr)))


def macros(txt, a, prof):
    """Troca acerto e dano pelos macros do Nothic, escolhendo o atributo que bate com o número do livro."""
    def atq(m):
        b, alcance = int(m[2]), m[1]
        ordem = ['des', 'for'] if m[0].startswith('Ranged') else ['for', 'des']
        ordem += [k for _, k, _ in ATRS if k not in ordem]
        for k in ordem:
            if mod(a[k]) + prof == b:
                return f'{alcance}: [{k.upper()} ATQ]'
        k = ordem[0]; ex = b - mod(a[k]) - prof
        return f'{alcance}: [{k.upper()} ATQ {"+" if ex > 0 else "-"} {abs(ex)}]'
    txt = re.sub(r'((?:Melee|Ranged|Melee or Ranged) Attack Roll): \+(\d+)', atq, txt)

    def dano(m):
        n, d, sinal, b = m[2], m[3], m[4], m[5]
        b = (int(b) if sinal == '+' else -int(b)) if b else 0
        if b:
            for _, k, _ in ATRS:
                if mod(a[k]) == b:
                    return f'[{k.upper()} {n}D{d}]'
            return f'[{n}D{d} {"+" if b > 0 else "-"} {abs(b)}]'
        return f'[{n}D{d}]'
    txt = re.sub(r'(\d+) \((\d+)d(\d+)(?: ([+−-]) (\d+))?\)', lambda m: dano(m) if m[4] != '−' else f'[{m[2]}D{m[3]} - {m[5]}]', txt)
    return txt.replace('’', "'")


def uso(it):
    u = it.get('usage') or {}
    t = u.get('type')
    if t == 'recharge on roll':
        return {'sufixo': f" (Recarga {u['min_value']}–6)" if u.get('min_value', 6) < 6 else ' (Recarga 6)'}
    if t == 'per day':
        return {'lim': u['times']}
    if t == 'recharge after rest':
        return {'lim': 1, **({'rec': 'curto'} if 'short' in ' '.join(u.get('rest_types', [])) else {})}
    return {}


def base(srd_nome):
    return SRD14[srd_nome[3:]] if srd_nome.startswith('14:') else SRD24[srd_nome]


def textos():
    out = {}
    for srd, nome, _ in LISTA:
        m = base(srd); a = {k: m[c] for c, k, _ in ATRS}; prof = m.get('proficiency_bonus') or 2
        for lst in ('special_abilities', 'actions', 'bonus_actions', 'reactions', 'legendary_actions'):
            for i, it in enumerate(m.get(lst) or []):
                out[f'{nome}|{lst}|{i}'] = [it['name'], macros(it['desc'], a, prof)]
    return out


def build(pt):
    LST = {'special_abilities': 'tracos', 'actions': 'sb_acoes', 'bonus_actions': 'bonus', 'reactions': 'reacoes', 'legendary_actions': 'lendarias'}
    fichas = []
    for srd, nome, tag in LISTA:
        m = base(srd); a = {k: m[c] for c, k, _ in ATRS}; prof = m.get('proficiency_bonus') or 2
        tipo = m['type'].split(' (')[0]
        ac = m['armor_class'][0]
        arm = ', '.join(x['name'] for x in ac.get('armor', [])) or {'natural': 'armadura natural'}.get(ac.get('type'), '')
        sp = {k: int(re.match(r'\d+', v)[0]) for k, v in m['speed'].items() if isinstance(v, str) and re.match(r'\d+', v)}
        at = {'ficha': 'statblock', 'tag': tag, 'tamanho': TAM[m['size'].split(' ')[0]], 'tipo': TIPO.get(tipo, tipo), 'tendencia': TEND.get(m['alignment'], m['alignment']),
              'apelido': ('a ' if nome in ('Sombra', 'Aparição', 'Hidra', 'Banshee') else 'o ') + nome.lower().replace('dragão vermelho adulto', 'dragão'),
              'ca': ac['value'], 'ca_tipo': ARMAS.get(arm, arm), 'dados_vida': m['hit_dice'], 'pv': m['hit_points'], 'pvmax': m['hit_points'],
              'desloc': sp.get('walk', 0), 'nd': nd_txt(m['challenge_rating']), 'prof': prof, 'lendarias_n': 3, **a}
        for k_en, k in (('climb', 'escalada'), ('burrow', 'escavacao'), ('swim', 'natacao'), ('fly', 'voo')):
            if k_en in sp: at[k] = sp[k_en]
        if m['speed'].get('hover'): at['pairar'] = True
        for p in m.get('proficiencies', []):
            idx = p['proficiency']['index']
            if idx.startswith('saving-throw-'):
                at['res_' + dict((e.lower(), k) for _, k, e in ATRS)[idx[-3:]]] = True
            elif idx.startswith('skill-'):
                k = PER[idx[6:]]; at['per_' + k] = 2 if p['value'] - mod(a[PER_ATR[k]]) >= 2 * prof else 1
        lista_dano = lambda l: '; '.join(DANO.get(x, x) for x in l)
        at['vulnerabilidades'] = lista_dano(m.get('damage_vulnerabilities', []))
        at['resistencias'] = lista_dano(m.get('damage_resistances', []))
        at['imunidades'] = lista_dano(m.get('damage_immunities', []))
        at['imun_condicoes'] = ', '.join(COND.get(c['index'], c['name']) for c in m.get('condition_immunities', []))
        at['sentidos'] = ', '.join(f"{SENT[k]} {re.match(r'\d+', v)[0]} ft" for k, v in m['senses'].items() if k in SENT)
        lang = m.get('languages') or ''
        for en, p_ in sorted(IDIOMA.items(), key=lambda x: -len(x[0])): lang = lang.replace(en, p_)
        lang = lang.replace('’', "'")
        for a_, b_ in ((r'^None$', ''), (r'^All$', 'todos'), (r' plus one other language', ' e mais um idioma'), (r' plus two other languages', ' e mais dois idiomas'),
                       (r' plus three other languages', ' e mais três idiomas'), (r"^Understands (.*) but can't speak$", r'entende \1, mas não fala')):
            lang = re.sub(a_, b_, lang)
        at['idiomas'] = lang
        for lst, chave in LST.items():
            itens = []
            for i, it in enumerate(m.get(lst) or []):
                n, desc = pt[f'{nome}|{lst}|{i}']
                u = uso(it); e = {'n': n + u.pop('sufixo', ''), 'desc': desc, **u}
                itens.append(e)
            if itens: at[chave] = itens
        fichas.append({'name': nome, 'owner': [], 'ver': [], 'attrs': {k: v for k, v in at.items() if v not in ('', None)}})
    return fichas


ARMAS = {'Leather Armor, Shield': 'armadura de couro, escudo', 'Leather Armor': 'armadura de couro', 'Studded Leather Armor': 'couro batido',
  'Chain Mail': 'cota de malha', 'Plate Armor': 'armadura de placas', 'Chain Shirt': 'camisão de malha', 'Breastplate': 'peitoral',
  'Hide Armor': 'gibão de peles', 'Scale Mail': 'brunea', 'Chain Shirt, Shield': 'camisão de malha, escudo', 'Chain Mail, Shield': 'cota de malha, escudo',
  'Plate Armor, Shield': 'armadura de placas, escudo', 'Hide Armor, Shield': 'gibão de peles, escudo', 'Studded Leather Armor, Shield': 'couro batido, escudo',
  'Breastplate, Shield': 'peitoral, escudo', 'Scale Mail, Shield': 'brunea, escudo'}
LINGUA_EXTRA = {}

if __name__ == '__main__':
    if sys.argv[1] == 'dump':
        json.dump(textos(), open(os.path.join(AQUI, 'textos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    else:
        pt = json.load(open(sys.argv[2], encoding='utf-8'))
        # só o SRD: os que não são do SRD ficam em starter/livro.json, fora do git (a mesa junta se o arquivo existir)
        json.dump(build(pt), open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
