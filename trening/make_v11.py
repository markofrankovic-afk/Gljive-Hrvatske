"""Iz bilježnice v10 slaže v11: nove otrovne vrste, spajanje srodnih otrovnih vrsta, ispravak krivo spojenih naziva.
Upotreba: python trening/make_v11.py"""
import json
P = 'trening/GljiveHrvatske_model.ipynb'
nb = json.load(open(P, encoding='utf-8')); C = nb['cells']; src = [''.join(c['source']) for c in C]
def rep(i, a, b):
    assert src[i].count(a) == 1, (i, src[i].count(a), a[:80]); src[i] = src[i].replace(a, b)
rep(0, '**`GljiveModel_v10.zip`**', '**`GljiveModel_v11.zip`**')
rep(0, '**v10 (prosinac 2026.): dotreniravanje', '''**v11 (prosinac 2026.): otrovne vrste koje su modelu nedostajale.**
- Kreće od modela v10 (`najbolji_v10.pt` na Driveu) i uči još 14 epoha na 288 px.
- **Nove vrste:** Chlorophyllum molybdites (dvojnik sunčanice), male otrovne štitarke (Lepiota subincarnata i srodne), Agaricus moelleri, Pholiotina rugosa, Entoloma rhodopolium, Ramaria formosa, otrovne cjepače (Inocybe), Leucocoprinus birnbaumii, Gyromitra infula, Amanita regalis i Amanita proxima. Vrsta s manje od 20 slobodnih fotografija se preskače.
- **Pridružene srodnoj otrovnoj vrsti** (same imaju premalo slobodnih fotografija): Amanita verna uz bijelu pupavku, Cortinarius orellanus uz C. rubellus, Omphalotus illudens uz O. olearius i druge.
- **Ispravak:** Agaricus macrosporus je dosad učen na fotografijama druge gljive (Panus lecomtei) zbog krivo spojenog naziva.
- **Prije pokretanja:** Vrijeme izvođenja → Promijeni vrstu vremena izvođenja → **L4**, pa **Pokreni sve**. Ako se prekine, opet **Pokreni sve**.

**v10 (prosinac 2026.): dotreniravanje''')
rep(1, 'EPOHE        = 10         # v10: dotreniravanje v9', 'EPOHE        = 14         # v11: dotreniravanje v10 s novim vrstama')
rep(1, 'VERZIJA      = 10', 'VERZIJA      = 11')
rep(1, 'FINAL_EP     = 10         # v10', 'FINAL_EP     = 14         # v11')
rep(1, 'LR_FINAL     = (1e-4, 1e-5)', 'LR_FINAL     = (2e-4, 1e-5)')
rep(1, "DOTRENIRAJ_OD  = 'najbolji_v9.pt'    # v10: kreni od naučenog modela v9", "DOTRENIRAJ_OD  = 'najbolji_v10.pt'   # v11: kreni od naučenog modela v10")
rep(1, "FIKSNI_RAZREDI = 'najbolji_v71.pt'  # popis od 632 vrste iz v7.1, isti redoslijed", "FIKSNI_RAZREDI = 'najbolji_v10.pt'  # popis od 632 vrste ostaje isti, nove vrste dolaze na kraj")
# --- popis vrsta
src[4] = src[4].rstrip().removesuffix("print(len(VRSTE), 'vrsta u atlasu')").rstrip() + '''
# v11: nove vrste (razred: vrsta čija se naučena svojstva uzimaju kao početak)
NOVE = {'Chlorophyllum molybdites': 'Chlorophyllum rhacodes', 'Lepiota subincarnata': 'Lepiota castanea', 'Agaricus moelleri': 'Agaricus xanthodermus',
        'Pholiotina rugosa': 'Galerina marginata', 'Entoloma rhodopolium': 'Entoloma sinuatum', 'Ramaria formosa': 'Ramaria botrytis',
        'Inocybe asterospora': 'Pseudosperma rimosum', 'Leucocoprinus birnbaumii': 'Lepiota cristata', 'Gyromitra infula': 'Gyromitra esculenta',
        'Amanita regalis': 'Amanita muscaria', 'Amanita proxima': 'Amanita ovoidea'}
# v11: srodne otrovne vrste koje same imaju premalo slobodnih fotografija uče se u istom razredu
SPOJI = {'Lepiota brunneoincarnata': 'Lepiota subincarnata', 'Lepiota helveola': 'Lepiota subincarnata', 'Lepiota boudieri': 'Lepiota subincarnata',
         'Lepiota echinella': 'Lepiota subincarnata', 'Lepiota felina': 'Lepiota subincarnata', 'Lepiota ignivolvata': 'Lepiota subincarnata',
         'Agaricus phaeolepidotus': 'Agaricus moelleri', 'Agaricus iodosmus': 'Agaricus moelleri', 'Agaricus pseudopratensis': 'Agaricus moelleri', 'Agaricus bresadolanus': 'Agaricus moelleri',
         'Entoloma vernum': 'Entoloma rhodopolium', 'Entoloma hebes': 'Entoloma rhodopolium',
         'Inosperma maculatum': 'Inocybe asterospora', 'Inocybe maculata': 'Inocybe asterospora', 'Inosperma bongardii': 'Inocybe asterospora', 'Inocybe fraudans': 'Inocybe asterospora',
         'Inocybe griseolilacina': 'Inocybe asterospora', 'Inosperma adaequatum': 'Inocybe asterospora', 'Pseudosperma sororium': 'Pseudosperma rimosum',
         'Inocybe lilacina': 'Inocybe geophylla', 'Amanita verna': 'Amanita virosa', 'Cortinarius orellanus': 'Cortinarius rubellus', 'Omphalotus illudens': 'Omphalotus olearius',
         'Rubroboletus legaliae': 'Boletus rhodoxanthus', 'Rubroboletus pulchrotinctus': 'Boletus rhodoxanthus', 'Gyromitra gigas': 'Gyromitra fastigiata',
         'Paxillus obscurisporus': 'Paxillus involutus', 'Paxillus rubicundulus': 'Paxillus involutus', 'Clitocybe dealbata': 'Clitocybe rivulosa'}
VRSTE += [v for v in list(NOVE) + list(SPOJI) if v not in VRSTE]
print(len(VRSTE), 'vrsta u atlasu i dodanih')'''
rep(5, "print('Otrovnih:'", '''OTROVNE |= set(NOVE)   # v11: sve nove vrste su otrovne
print('Otrovnih:\'''')
rep(5, "print('Teških vrsta:'", '''TESKE |= set(NOVE) | set(SPOJI.values()) | {'Macrolepiota procera', 'Macrolepiota mastoidea', 'Macrolepiota excoriata', 'Chlorophyllum rhacodes', 'Chlorophyllum olivieri',
          'Agaricus macrosporus', 'Agaricus arvensis', 'Agaricus sylvaticus', 'Agaricus bitorquis', 'Agaricus bisporus', 'Amanita ovoidea', 'Entoloma sinuatum', 'Calocybe gambosa', 'Clitopilus prunulus',
          'Tricholoma pardinum', 'Tricholoma terreum', 'Pleurocybella porrigens', 'Pleurotus pulmonarius', 'Marasmius oreades', 'Clitocybe fragrans', 'Rhodocollybia butyracea', 'Ramaria botrytis'}
print('Teških vrsta:\'''')
# --- nazivi
rep(7, " 'Hygrophorus hypotheius': 'Hygrophorus hypothejus',\n}", " 'Hygrophorus hypotheius': 'Hygrophorus hypothejus',\n 'Agaricus macrosporus': 'Agaricus crocodilinus', 'Amanita solitaria': 'Amanita strobiliformis',   # v11\n}")
rep(7, "# False = sigurno nema; None/nedostaje", '''# v11: ispravi dva krivo spojena naziva (macrosporus je bio Panus lecomtei, solitaria američka A. cokeri)
KRIVI_TID = {}
KT_F = OUT / 'krivi_taksoni_v11.json'
if KT_F.exists(): KRIVI_TID = json.loads(KT_F.read_text())
for v in ('Agaricus macrosporus', 'Amanita solitaria'):
    if TAKS.get(v) and TAKS[v]['name'].lower() != ISPRAVCI[v].lower():
        KRIVI_TID[v] = TAKS.pop(v); print('Ispravljam naziv:', v, '| dosad:', KRIVI_TID[v]['name'])
        (OUT / 'commons' / (hashlib.md5(v.encode()).hexdigest() + '.json')).unlink(missing_ok=True)
KT_F.write_text(json.dumps(KRIVI_TID, ensure_ascii=False))
# False = sigurno nema; None/nedostaje''')
# --- ostale gljive
rep(10, "    OSTALO_FOTO = OSTALO_FOTO[:OSTALO_MAX]", '''    # v11: nove vrste više nisu "ostale", a gljiva koja je krivo bila Agaricus macrosporus sada jest
    _nasi = {t['id'] for t in TAKS.values() if isinstance(t, dict) and 'id' in t}
    _n0 = len(OSTALO_FOTO); OSTALO_FOTO = [p for p in OSTALO_FOTO if p['ot'] not in _nasi][:OSTALO_MAX]
    print('Iz "Ostalih gljiva" maknuto jer su sada zasebne vrste:', _n0 - len(OSTALO_FOTO) if _n0 <= OSTALO_MAX else 'provjereno')
    for _t in KRIVI_TID.values():
        _f = OUT / 'popis' / f"{_t['id']}.json"
        if _t['id'] not in _nasi and _f.exists(): OSTALO_FOTO += [p for p in json.loads(_f.read_text())['fotke'] if p.get('poz') == 0][:150]''')
# --- razredi
rep(11, "RAZREDI, PRESKOCENE = [], []\n", "RAZREDI, PRESKOCENE, KAND = [], [], []\n")
rep(11, '''    if len(fot) >= MIN_PO_VRSTI:
        RAZREDI.append({'ime': imena[0], 'sinonimi': imena[1:], 'tid': tid, 'fotke': fot})
    else:
        PRESKOCENE.append((imena[0], len(fot)))
''', '''    KAND.append({'ime': imena[0], 'sinonimi': imena[1:], 'tid': tid, 'fotke': fot})
# v11: srodne otrovne vrste idu u zajednički razred
_po = {n: r for r in KAND for n in [r['ime']] + r['sinonimi']}
for clan, glavna in SPOJI.items():
    a, b = _po.get(clan), _po.get(glavna)
    if not a or a is b: continue
    if b is None:   # glavna vrsta sama nema fotografija: razred nosi njezino ime
        a['ime'] = glavna; _po[glavna] = a; continue
    b['fotke'] = b['fotke'] + a['fotke'][:300]; b.setdefault('spojeno', []).append((clan, len(a['fotke'][:300]))); a['fotke'] = []; a['maknuto'] = True
for r in KAND:
    if r.get('maknuto'): continue
    if len(r['fotke']) >= MIN_PO_VRSTI: RAZREDI.append(r)
    else: PRESKOCENE.append((r['ime'], len(r['fotke'])))
for n in NOVE: print('Nova vrsta', n, '|', next((f"{len(r['fotke'])} fotografija, spojeno: {r.get('spojeno', [])}" for r in RAZREDI if r['ime'] == n), 'PRESKOČENA, premalo fotografija'))
''')
# --- skidanje: nove fotografije u zasebnu arhivu, stara od 20 GB se ne prepisuje
rep(12, "TAR = OUT / 'slike.tar'\nif TAR.exists() and not any(SLIKE.iterdir()):", "TAR, TAR_NOVO = OUT / 'slike.tar', OUT / 'slike_v11.tar'\nGOTOVO = WORK / 'raspakirano.txt'\nif TAR.exists() and not GOTOVO.exists():")
rep(12, '''        try: t.extractall(WORK, filter='data')
        except TypeError: t.extractall(WORK)
''', '''        try: t.extractall(WORK, filter='data')
        except TypeError: t.extractall(WORK)
    if TAR_NOVO.exists():
        with tarfile.open(TAR_NOVO) as t: t.extractall(WORK, filter='data')
    GOTOVO.write_text('ok')
''')
rep(12, '''if treba and ok:
    print('Spremam kopiju fotografija na Drive (da sljedeći put ne treba skidati)…')
    with tarfile.open(TAR, 'w') as t: t.add(SLIKE, arcname='slike')
''', '''if treba and ok:
    print('Spremam nove fotografije na Drive (da sljedeći put ne treba skidati)…')
    # v11: samo nove fotografije u zasebnu datoteku; velika slike.tar ostaje netaknuta
    _stare = []
    if TAR_NOVO.exists():
        with tarfile.open(TAR_NOVO) as t: _stare = [Path(n).name for n in t.getnames() if n.endswith('.jpg')]
    _imena = sorted(set(_stare) | {f"{p['pid']}.jpg" for p in treba})
    _tmp = OUT / 'slike_v11.tar.tmp'
    with tarfile.open(_tmp, 'w') as t:
        for n in _imena:
            if (SLIKE / n).exists(): t.add(SLIKE / n, arcname='slike/' + n)
    _tmp.replace(TAR_NOVO)
''')
# --- podjela
rep(13, "    _idx = {n: i for i, n in enumerate(_fix)}\n", "    _fix = list(_fix) + [n for n in NOVE if n in LABELS and n not in _fix]   # v11: nove vrste na kraj popisa\n    _idx = {n: i for i, n in enumerate(_fix)}\n")
# --- trening
rep(14, '''    assert _p['labels'] == LABELS, 'Popis vrsta se ne slaže s početnim modelom'
    model.load_state_dict(_p['model'])''', '''    _st, _stari = _p['labels'], len(_p['labels'])
    assert _st == LABELS[:_stari], 'Popis vrsta se ne slaže s početnim modelom'
    # v11: izlazni sloj se proširuje; nova vrsta kreće od srodne vrste, a Agaricus macrosporus (krivo učen) od A. arvensis
    _w, _b = model.classifier.weight.data.clone(), model.classifier.bias.data.clone()
    _w[:_stari], _b[:_stari] = _p['model']['classifier.weight'], _p['model']['classifier.bias']
    for n in LABELS[_stari:]: _w[LABELS.index(n)], _b[LABELS.index(n)] = _w[_st.index(NOVE[n])].clone(), _b[_st.index(NOVE[n])].clone()
    if 'Agaricus macrosporus' in _st and 'Agaricus arvensis' in _st:
        _w[_st.index('Agaricus macrosporus')], _b[_st.index('Agaricus macrosporus')] = _w[_st.index('Agaricus arvensis')].clone(), _b[_st.index('Agaricus arvensis')].clone()
    _p['model']['classifier.weight'], _p['model']['classifier.bias'] = _w, _b
    print('Novih vrsta u modelu:', len(LABELS) - _stari)
    model.load_state_dict(_p['model'])''')
src[14] += '''
# v11: koliko dobro model poznaje nove vrste (na provjeri) i s čime ih mijenja
PO_NOVIMA = {}
model.load_state_dict(_b['model']); model.eval(); _pr, _yy = [], []
with torch.no_grad(), torch.autocast(DEV, enabled=DEV == 'cuda'):
    for x, y in dl_va: _pr += model(x.to(DEV).to(memory_format=torch.channels_last)).argmax(1).tolist(); _yy += y.tolist()
for n in [x for x in LABELS if x in NOVE] + sorted(set(SPOJI.values()) - set(NOVE)) + ['Agaricus macrosporus', 'Macrolepiota procera', 'Chlorophyllum rhacodes']:
    if n not in LABELS: continue
    c = LABELS.index(n); z = Counter(LABELS[p] for p, y in zip(_pr, _yy) if y == c); u = sum(z.values())
    PO_NOVIMA[n] = {'provjera': u, 'tocno': z[n], 'zamjene': [k for k in z.most_common(4) if k[0] != n], 'jestivom': sum(v for k, v in z.items() if k in JESTIVE and n in OTROVNE)}
    print(f"{n}: točno {z[n]}/{u} | kao jestiva: {PO_NOVIMA[n]['jestivom']} | zamjene: {PO_NOVIMA[n]['zamjene']}")
'''
rep(15, "    'preskocene': PRESKOCENE,", "    'nove_vrste': PO_NOVIMA, 'spojeno': {r['ime']: r['spojeno'] for r in RAZREDI if r.get('spojeno')}, 'ispravljeni_nazivi': KRIVI_TID,\n    'preskocene': PRESKOCENE,")
for c, s in zip(C, src):
    c['source'] = s.splitlines(keepends=True)
    if c['cell_type'] == 'code': c['outputs'] = []; c['execution_count'] = None; compile(s.replace('%pip', '#%pip'), 'celija', 'exec')
json.dump(nb, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('v11 složena, ćelija:', len(C))
