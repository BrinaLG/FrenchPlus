from pathlib import Path
import json,csv
p=Path(__file__).parent
units=[]; words=[]; seen={}
for line in (p/'course.txt').read_text().splitlines():
    if not line.strip():continue
    if line.startswith('# '):
        title,level,goal,rule=line[2:].split('|');i=len(units);u={'id':f'u{i+1}','title':title,'level':level,'goal':goal,'rule':rule,'examples':[],'dialogue':[],'words':[],'quiz':[]};units.append(u)
    elif line.startswith('= '):u['examples'].append(line[2:].split('|'))
    elif line.startswith('> '):u['dialogue'].append(line[2:].split('|'))
    elif line.startswith('? '):
        prompt,answer,b,c,why=line[2:].split('|');assert len({answer,b,c})==3,line;u['quiz'].append({'prompt':prompt,'answer':answer,'options':[answer,b,c],'why':why})
    else:
        fr,de=line.split('|');key=(fr.casefold(),de.casefold());
        if key not in seen:
            w={'id':f'w{len(words)+1}','fr':fr,'de':de,'unit':u['id']};words.append(w);seen[key]=w['id']
        u['words'].append(seen[key])
assert all(len(u['quiz'])==5 and len(u['dialogue'])==4 and len(u['examples'])==2 and len(u['words'])>=30 for u in units)
(p/'data.js').write_text('const WORDS = '+json.dumps(words,ensure_ascii=False)+';\nconst UNITS = '+json.dumps(units,ensure_ascii=False)+';\n')
with (p/'vocabulary.csv').open('w',encoding='utf-8-sig',newline='') as f:
    wr=csv.writer(f);wr.writerow(['Französisch','Deutsch','Lektion','Niveau']);wr.writerows((w['fr'],w['de'],next(u['title'] for u in units if u['id']==w['unit']),next(u['level'] for u in units if u['id']==w['unit'])) for w in words)
print(len(words),'words',len(units),'units',sum(len(u['quiz']) for u in units),'questions')
