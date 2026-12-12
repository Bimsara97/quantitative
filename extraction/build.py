"""Fill the Siyapath Sewana data-entry workbook from per-questionnaire JSON files.
Usage: python3 build.py <template.xlsx> <json_dir> <out.xlsx>"""
import sys, json, glob, os, datetime, openpyxl
tpl, jdir, out = sys.argv[1:4]
wb = openpyxl.load_workbook(tpl)
md, mem, inc = wb['Main_Data'], wb['Members'], wb['Income']
col = {md.cell(2, c).value: c for c in range(1, md.max_column + 1)}

G1112 = ['Water','Electricity','DrinkWater','Toilet_Sewer','Drainage','Garbage','Lift','Stairs_Corridor','CommonLight','OpenSpace']
G21 = ['BasicFac','Employment','Education','Health','SocialEnv','Security','Leisure','Freedom']
G341 = ['Peaceful','Economic','NewOpp','Education','Rights','Citizen','Youth','Hope','FreeEnv']
G337 = ['1_GN','2_DevOff','3_YouthOff','4_MOH','5_PHI','6_MC','7_Police','8_Teachers','9_Other']
# coded columns that must not be blank (mirrors CALC_Blank_Coded formula)
from openpyxl.utils import column_index_from_string as ci, get_column_letter as L
def rng(a, b): return [L(i) for i in range(ci(a), ci(b) + 1)]
req = ['M','P','Q'] + rng('S','AC') + ['AE','AF'] + rng('AH','AQ') + ['AS'] + rng('AV','AY') + rng('BA','BB') + rng('BD','BE') + rng('BG','BH') + rng('BJ','BK') + rng('BM','BN') + rng('BP','BU') + rng('BW','BY') + ['CA','CC','DP','DQ'] + rng('DS','DU') + ['DW','DY','EA','EB','ED','EF','EG'] + rng('EI','ER') + rng('ET','FE') + ['FH','FK','FL']
optional = ['AE','AS','BA','BB','BD','BE','BG','BH','BJ','BK','BM','BN','BP','BQ','BW','BX']

def put(r, name, v):
    if v is None or v == '': return
    md.cell(r, col[name]).value = v

files = sorted(glob.glob(os.path.join(jdir, '*.json')))
r, mr, ir = 4, 4, 4
for f in files:
    d = json.load(open(f, encoding='utf-8'))
    qn = d['Q_No']
    put(r, 'Q_No', qn)
    if d.get('Int_Date'):
        md.cell(r, col['Int_Date']).value = datetime.datetime.strptime(d['Int_Date'], '%Y-%m-%d')
        md.cell(r, col['Int_Date']).number_format = 'yyyy-mm-dd'
    put(r, 'Entry_By', 'Claude (AI transcription from scans)')
    md.cell(r, col['Entry_Date']).value = datetime.datetime(2026, 12, 12); md.cell(r, col['Entry_Date']).number_format = 'yyyy-mm-dd'
    for k, v in d.items():
        if k in col and k not in ('Q_No', 'Int_Date'): put(r, k, v)
    for i, v in enumerate(d.get('q1112', [])): put(r, 'Q1_11_2_' + G1112[i], v)
    for i, v in enumerate(d.get('q21', [])): put(r, 'Q2_1_' + G21[i], v)
    for i, v in enumerate(d.get('q341', [])): put(r, 'Q3_4_1_' + G341[i], v)
    for k, v in d.get('q22', {}).items():
        if k.startswith(('Sport', 'Member', 'Other')):
            nm, b, a = v
            put(r, f'Q2_2_{k}_Name' if k != 'Other' else 'Q2_2_Other_Spec', nm)
            if nm: b = 99 if b is None else b; a = 99 if a is None else a
            put(r, f'Q2_2_{k}_Before', b); put(r, f'Q2_2_{k}_After', a)
        else:
            put(r, f'Q2_2_{k}_Before', v[0]); put(r, f'Q2_2_{k}_After', v[1])
    for k, v in d.get('q313', {}).items():
        if len(v) == 3:
            put(r, f'Q3_1_3_{k}_Name', v[0]); put(r, f'Q3_1_3_{k}_Before', v[1]); put(r, f'Q3_1_3_{k}_After', v[2])
        else:
            put(r, f'Q3_1_3_{k}_Before', v[0]); put(r, f'Q3_1_3_{k}_After', v[1])
    if 'q337' in d:
        sel = d['q337']
        for i, g in enumerate(G337):
            put(r, 'Q3_3_7_' + g, 99 if sel is None else (1 if i + 1 in sel else 0))
    for c in req:
        if c in optional: continue
        if md[f'{c}{r}'].value in (None, ''): md[f'{c}{r}'].value = 99
    for m in d.get('members', []):
        vals = [qn] + m[:3] + [m[3] if m[3] is not None else None] + [x if x is not None else 99 for x in m[4:8]] + [m[8] if len(m) > 8 else None, (m[9] if len(m) > 9 and m[9] is not None else 99)]
        # m = [mem_no, name, rel, age, eth, relig, sex, marital, disab, disab_spec, edu]
        row = [qn, m[0], m[1], m[2] if m[2] is not None else 99, m[3]] + [x if x is not None else 99 for x in m[4:9]] + [m[9], m[10] if m[10] is not None else 99]
        for j, v in enumerate(row):
            if v not in (None, ''): mem.cell(mr, j + 1).value = v
        mr += 1
    for m in d.get('income', []):
        row = [qn] + [m[0], m[1], m[2] if m[2] is not None else 99, m[3], m[4]]
        for j, v in enumerate(row):
            if v not in (None, ''): inc.cell(ir, j + 1).value = v
        ir += 1
    r += 1
wb.save(out)
print('rows', r - 4, 'members', mr - 4, 'income', ir - 4)
