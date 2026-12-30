"""Run from the project folder. All included records are synthetic."""
from html import escape
import json
from pathlib import Path
import sqlite3
import numpy as np
import pandas as pd

title,question,axis,notes,color = ["Workforce exits","Which departments show the largest difference in exit rates by overtime status?","Exits as a share of cohort (%)","A fixed cohort of employees is followed for one year. Overtime is a synthetic flag measured at entry. Group differences are descriptive and cannot support personnel decisions.","#984743"]
rng = np.random.default_rng(42)
db = sqlite3.connect('analysis.sqlite')

def money(n):
    return f'${n:,.2f}'

def query():
    return pd.read_sql_query(Path('analysis.sql').read_text(encoding='utf8'),db)

dept = rng.choice(['Operations','Product','Sales','Support'],1200)
overtime = rng.binomial(1,.36,1200)
people = pd.DataFrame({'department':dept,'overtime':np.where(overtime,'Yes','No'),'exited':rng.binomial(1,.07+.09*overtime+.035*(dept=='Sales'))})
people.to_sql('people',db,index=False,if_exists='replace')
table = query()
gap = table.pivot(index='department',columns='overtime',values='exit_pct')
delta = gap.Yes-gap.No
assert table.employees.sum()==1200 and people.exited.sum()==table.exits.sum()
metrics = {'Cohort':len(people),'Exits':int(table.exits.sum()),'Exit rate':f'{people.exited.mean():.1%}'}
bars = dict(zip(table.department+' / '+table.overtime,table.exit_pct))
story = f'{delta.idxmax()} has the largest overtime gap ({delta.max():.1f} percentage points). Check team mix and sample sizes before investigating further.'

db.commit()
db.close()
table.to_csv('results.csv',index=False)
Path('metrics.json').write_text(json.dumps(metrics,indent=2,default=str),encoding='utf8')
scale=max([abs(float(v)) for v in bars.values()]+[1])
chart=''.join(f'<div class="row"><span>{escape(str(k))}</span><div><i style="width:{100*abs(v)/scale:.2f}%;background:{"#b2472c" if v<0 else color}"></i></div><b>{v:,.2f}</b></div>' for k,v in bars.items())
cards=''.join(f'<section>{k}<strong>{v}</strong></section>' for k,v in metrics.items())
style="""
*{box-sizing:border-box}body{background:#eff2f6;color:#13263b;font:16px/1.5 'Segoe UI',sans-serif;margin:0}main{max-width:1100px;margin:auto;padding:40px 5%}h1{font-size:clamp(36px,5vw,64px);line-height:1;margin:20px 0;letter-spacing:-.055em}nav{display:flex;flex-wrap:wrap;gap:14px;margin:28px 0}section,article{background:white;padding:22px;border-radius:18px}section{flex:1;min-width:155px;color:#536379}strong{display:block;font-size:32px;color:#142338;letter-spacing:-1px}article{margin-bottom:20px}h2{font-size:21px;margin:0 0 18px}.row{display:grid;grid-template-columns:160px 1fr 100px;gap:14px;align-items:center;padding:5px 0;font-size:14px}.row div{background:#edf1f5;border-radius:5px}.row i{display:block;height:16px;border-radius:5px}.row b{text-align:right;font-variant-numeric:tabular-nums}small{font-weight:bold;letter-spacing:.08em}table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:right;padding:9px;border-bottom:1px solid #e0e6eb}td:first-child,th:first-child{text-align:left}summary{cursor:pointer}p{max-width:76ch}input{font:inherit;padding:8px;border:1px solid #bdc9d2;border-radius:8px;max-width:100%}@media(max-width:600px){main{padding:24px 4%}.row{grid-template-columns:95px 1fr 76px;gap:5px;font-size:12px}article,section{padding:14px}strong{font-size:25px}section{min-width:130px}}
"""
script="""function filterRows(q){for(const r of document.querySelectorAll('tbody tr'))r.hidden=!r.textContent.toLowerCase().includes(q.toLowerCase())}"""
html=f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{style}</style><main>
<small style="color:{color}">ANALYSIS / SYNTHETIC DATA</small><h1>{title}</h1><p>{question}</p>
<nav>{cards}</nav><article><h2>{axis}</h2>{chart}<p>{story}</p></article>
<article><h2>Method and limits</h2>{notes}</article>
<article><h2>Results</h2><input aria-label="Filter rows" oninput="filterRows(this.value)" placeholder="Filter table"><div style="overflow:auto">{table.to_html(index=False,border=0)}</div></article></main><script>{script}</script></html>"""
Path('index.html').write_text(html,encoding='utf8')
print(title,metrics,story)
