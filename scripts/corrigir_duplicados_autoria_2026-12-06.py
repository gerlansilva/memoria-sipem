#!/usr/bin/env python3
"""Correções conservadoras do acervo (2026-12-06).

1. Remove registros duplicados do mesmo trabalho (mantendo o registro com PDF/metadados mais confiáveis
   e preservando o link do PDF do registro removido em `alternateDrivePdf`).
2. Corrige listas de autoria com erro evidente (marcador "Desconhecido", dois autores num só item).
Nada é inferido: o que não é evidente fica listado em auditoria/ para conferência no PDF original.
Uso: python3 scripts/corrigir_duplicados_autoria_2026-12-06.py   (na raiz do repositório)
"""
import json, csv, copy

def load(path):
    raw = open(path, encoding='utf-8').read()
    return json.loads(raw), raw.endswith('\n')

def dump(path, data, compact=False, nl=True):
    if compact:
        s = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    else:
        s = json.dumps(data, ensure_ascii=False, indent=2)
    open(path, 'w', encoding='utf-8').write(s + ('\n' if nl else ''))

log = []  # (acao, id, arquivo, detalhe)

# ---------- acervo.json (compacto, sem quebra de linha final) ----------
acervo, _ = load('data/acervo.json')
recs = acervo['records']
byid = {r['id']: r for r in recs}

# I SIPEM: mesmo trabalho listado em GT04 e GT07 (títulos idênticos, exceto acentuação)
keep, drop = byid['I-2000-GT04-004'], byid['I-2000-GT07-022']
keep['alsoListedIn'] = ['GT07']
if drop.get('drivePdf') and drop['drivePdf'] != keep.get('drivePdf'):
    keep['alternateDrivePdf'] = drop['drivePdf']
recs.remove(drop)
log.append(('removido (duplicado)', 'I-2000-GT07-022', 'data/acervo.json', 'mesmo trabalho de I-2000-GT04-004 (listado também no GT07); link do outro PDF guardado em alternateDrivePdf'))

# VIII SIPEM: autor fictício gerado na importação
r = byid['VIIISIPEM-2021-GT15-382053']
before = list(r['authors'])
r['authors'] = [a for a in r['authors'] if not a.lower().startswith('desconhecido')]
log.append(('autoria corrigida', r['id'], 'data/acervo.json', f'removido item "{before[-1]}" (marcador de importação, não é pessoa)'))

# Textos de contagem das edições
for e in acervo['editions']:
    if e['id'] == 1:
        e['works'] = '97 (histórico oficial) · 105 registros preservados'

dump('data/acervo.json', acervo, compact=True, nl=False)

# ---------- II SIPEM ----------
g4, nl4 = load('data/ii-2003-gt04.json')
for r in g4:
    if r['id'] == 'II-2003-GT04-015':
        old = r['authors'][1]
        assert old.startswith('Tânia Cristina B. Cabral e Roberto R. Baldino')
        r['authors'][1:2] = ['Tânia Cristina B. Cabral (UERGS)', 'Roberto R. Baldino (UERGS)']
        log.append(('autoria corrigida', r['id'], 'data/ii-2003-gt04.json', f'item "{old}" separado em dois autores'))
dump('data/ii-2003-gt04.json', g4)

g7, nl7 = load('data/ii-2003-gt07.json')
by7 = {r['id']: r for r in g7}
r = by7['II-2003-GT07-018']
old = r['authors'][0]
assert '«' in old
r['authors'][0:1] = ['Adair Mendes Nacarato (USF)', 'Cármen Lúcia B. Passos (DME/UFSCar)']
log.append(('autoria corrigida', r['id'], 'data/ii-2003-gt07.json', f'item "{old}" separado em dois autores'))

# II SIPEM GT07: Trigonometria... duas capturas do mesmo trabalho. 026 tem o PDF do trabalho; 001 tem os
# metadados conferidos no Livro de Resumos (e seu PDF é capa de seção). Mantém 026 com os campos conferidos de 001.
k, d = by7['II-2003-GT07-026'], by7['II-2003-GT07-001']
for campo in ('metadataStatus', 'abstractStatus', 'authorStatus', 'keywordStatus'):
    if d.get(campo):
        k[campo] = d[campo]
if d.get('abstract') and not k.get('abstract'):
    k['abstract'] = d['abstract']
k['verifiedAgainst'] = 'Livro de Resumos oficial da SBEM, p.112 (conferência herdada do registro II-2003-GT07-001)'
g7.remove(d)
log.append(('removido (duplicado)', 'II-2003-GT07-001', 'data/ii-2003-gt07.json', 'mesmo trabalho de II-2003-GT07-026; o PDF de 001 é capa de seção; conferência do Livro de Resumos (p.112) transferida para 026'))
dump('data/ii-2003-gt07.json', g7)

# ---------- III SIPEM ----------
g3, nl3 = load('data/iii-2006.json')
by3 = {r['id']: r for r in g3}
k, d = by3['III-2006-GT05-012'], by3['III-2006-GT05-013']
k['alternateDrivePdf'] = d['drivePdf']
g3.remove(d)
log.append(('removido (duplicado)', 'III-2006-GT05-013', 'data/iii-2006.json', 'o próprio registro informa "Segunda captura do mesmo trabalho (GT05-012)"; link do outro PDF em alternateDrivePdf'))
dump('data/iii-2006.json', g3)

with open('auditoria/correcoes-2026-12-06.csv', 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f); w.writerow(['acao', 'registro', 'arquivo', 'detalhe']); w.writerows(log)
print(len(log), 'alterações registradas')
