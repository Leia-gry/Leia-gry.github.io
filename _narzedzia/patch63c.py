import json,re
W='/home/claude/work/index.html'
s=open(W).read()
H=json.load(open('/home/claude/gen/cats73.json'))
# usuń poprzednie wstawki 73–84 (gdy uruchamiamy ponownie)
s=re.sub(r'\n    // ---------- 73–84: Zimowa strona \(Etap 63\) ----------\n(?:    HERO\[\d+\] = .*\n)+', '\n', s)
lines=['    // ---------- 73–84: Zimowa strona (Etap 63) ----------']
for L in range(73,85):
    lines.append('    HERO[%d] = %s;'%(L, json.dumps(H[str(L)],ensure_ascii=False)))
# po ostatniej definicji HERO[72]
idx=[m.end() for m in re.finditer(r'\n    HERO\[72\] = .*', s)][-1]
s=s[:idx]+'\n'+'\n'.join(lines)+s[idx:]
if 'MAX_LEVEL = 72,' in s: s=s.replace('MAX_LEVEL = 72,','MAX_LEVEL = 84,')
assert 'MAX_LEVEL = 84,' in s
if '68000000000000];' in s:
    s=s.replace('68000000000000];','68000000000000,\n    100000000000000, 150000000000000, 225000000000000, 340000000000000, 510000000000000, 770000000000000, 1150000000000000, 1700000000000000, 2600000000000000, 3900000000000000, 5900000000000000, 8800000000000000];   // Etap 63: 73–84 = Zimowa strona')
m=re.search(r'secretRewardLevels: \[([^\]]*)\]',s)
lv=[int(x) for x in m.group(1).split(',')]
for L in range(73,85):
    if L not in lv: lv.append(L)
s=s[:m.start()]+'secretRewardLevels: ['+', '.join(map(str,lv))+']'+s[m.end():]
open(W,'w').write(s); print('ok', len(lv))
