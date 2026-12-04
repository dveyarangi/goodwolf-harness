"""Draw daily.json as one HTML page: chart.py <dir holding daily.json>

Each tree a card: above, the tokens each day spent, stacked by what woke the turn, with a
seven-day moving average; below, its commits stacked by kind; under them, its records opened and
closed. Agreed at q-vb4cfy daily-cost-and-output-charts.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

PAGE = r"""<!doctype html>
<html lang="ru"><head><meta charset="utf-8">
<title>Что стоил и что произвёл каждый день</title>
<style>
.viz-root{color-scheme:light;--surface-1:#fcfcfb;--page:#f9f9f7;--ink:#0b0b0b;--ink-2:#52514e;--muted:#898781;
 --grid:#e1e0d9;--axis:#c3c2b7;--ring:rgba(11,11,11,.10);
 --s1:#2a78d6;--s2:#eb6834;--s3:#1baf7a;--s4:#eda100;--s5:#e87ba4;--s6:#008300;--s7:#6250d6;--s8:#e34948;
 --other:#898781;--store:#c3c2b7}
@media (prefers-color-scheme:dark){:root:where(:not([data-theme="light"])) .viz-root{color-scheme:dark;--surface-1:#1a1a19;
 --page:#0d0d0d;--ink:#f0efec;--ink-2:#c3c2b7;--grid:#2c2c2a;--axis:#383835;--ring:rgba(255,255,255,.10);
 --s1:#3987e5;--s2:#d95926;--s3:#199e70;--s4:#c98500;--s5:#d55181;--s6:#0ca30c;--s7:#9085e9;--s8:#e66767;
 --store:#52514e}}
:root[data-theme="dark"] .viz-root{color-scheme:dark;--surface-1:#1a1a19;--page:#0d0d0d;--ink:#f0efec;--ink-2:#c3c2b7;
 --grid:#2c2c2a;--axis:#383835;--ring:rgba(255,255,255,.10);--s1:#3987e5;--s2:#d95926;--s3:#199e70;--s4:#c98500;
 --s5:#d55181;--s6:#0ca30c;--s7:#9085e9;--s8:#e66767;--store:#52514e}
body{margin:0}
.viz-root{background:var(--page);color:var(--ink);font:14px system-ui,-apple-system,"Segoe UI",sans-serif;padding:24px;min-height:100vh}
h1{font-size:20px;font-weight:600;margin:0 0 4px} .lede{color:var(--ink-2);margin:0 0 20px;max-width:900px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(620px,1fr));gap:16px}
.card{background:var(--surface-1);border:1px solid var(--ring);border-radius:12px;padding:16px}
.card h2{font-size:16px;font-weight:600;margin:0} .total{color:var(--ink-2);font-size:13px;margin:2px 0 8px}
.ch{margin-top:10px} .ch h3{font-size:12px;font-weight:600;color:var(--ink-2);margin:0 0 2px}
.legend{display:flex;flex-wrap:wrap;gap:4px 12px;font-size:12px;color:var(--ink-2);margin:2px 0 4px}
.legend i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:4px;vertical-align:-1px}
.legend i.line{height:2px;border-radius:1px;vertical-align:3px;width:14px}
svg{display:block;width:100%;overflow:visible} text{fill:var(--muted);font-size:10px;font-variant-numeric:tabular-nums}
.tip{position:fixed;pointer-events:none;background:var(--surface-1);border:1px solid var(--ring);border-radius:8px;
 padding:8px 10px;font-size:12px;box-shadow:0 4px 16px rgba(0,0,0,.12);display:none;z-index:9;min-width:160px}
.tip b{display:block;margin-bottom:4px} .tip div{display:flex;justify-content:space-between;gap:12px;color:var(--ink-2)}
.tip div span:last-child{color:var(--ink);font-variant-numeric:tabular-nums}
details{margin-top:24px;color:var(--ink-2)} table{border-collapse:collapse;font-size:12px;font-variant-numeric:tabular-nums}
td,th{padding:3px 8px;border-bottom:1px solid var(--grid);text-align:right} th:first-child,td:first-child{text-align:left}
</style></head><body><div class="viz-root">
<h1>Что стоил и что произвёл каждый день</h1>
<p class="lede">С __SINCE__ по __UNTIL__. Токены — в единицах по ценам API: чтение кэша 0.1, запись в кэш 1.25–2,
выход 5, свежий вход 1; у Codex — кэш 0.1, выход 8. Написанное — текст, который писали сессии,
без записанных входов API, архивов, картинок, данных и чужого кода; изменение за день — строки, добавленные и удалённые
коммитами дня, без записей хранилища, которые пишет скрипт; отношение — эти строки на миллион единиц того же дня,
дня нет, где единиц меньше миллиона. Столбик — день, линия — среднее за 7 дней. Шкала у каждого дерева своя.
Коммиты без слияний, по шагу цикла или по типу Conventional Commits. Вопрос q-vb4cfy daily-cost-and-output-charts.</p>
<div class="grid" id="grid"></div>
<details><summary>Таблица по неделям</summary><div id="table"></div></details>
<div class="tip" id="tip"></div>
</div>
<script>
const DATA = __DATA__;
const WAKES = {"person":"вы","another session":"другая сессия","subagents":"подагенты","own subagent back":"возврат подагента","compaction":"сжатие","codex":"Codex"};
const STEPS = ["ALIGN","TICKET","PLAN","IMPLEMENT","VERIFY","MAINTAIN","DISCOVER","FIX"];
const CONV = ["feat","fix","docs","refactor","perf","test","chore","revert"];
const RECORDS = {"questions opened":"вопросов открыто","questions closed":"вопросов закрыто","tickets minted":"тикетов создано","tickets done":"тикетов сделано","entry-contract versions":"версий договора входа","criteria met":"критериев отмечено"};
const MONTHS = ["янв","фев","мар","апр","май","июн","июл","авг","сен","окт","ноя","дек"];
const BANDS = ["method","records","code"], BAND_NAMES = {"method":"текст метода","records":"записи","code":"код"};
const FLOOR = 1e6, kb = v => Math.round(v/1000)+" КБ";
const mb = v => (v/1e6).toFixed(v>=1e7?0:1)+" МБ";
const SLOT = i => `var(--s${i+1})`;
const days = []; for (let d = new Date(DATA.since+"T12:00"); d.toISOString().slice(0,10) <= DATA.until; d.setDate(d.getDate()+1)) days.push(d.toISOString().slice(0,10));
const fmt = v => v >= 1e6 ? (v/1e6).toFixed(1)+" M" : v >= 1e3 ? Math.round(v/1e3)+" k" : String(Math.round(v));
const tip = document.getElementById("tip");
function showTip(e, title, rows){ tip.innerHTML = `<b>${title}</b>` + rows.map(([k,v])=>`<div><span>${k}</span><span>${v}</span></div>`).join("");
  tip.style.display="block"; const x=Math.min(e.clientX+14, innerWidth-tip.offsetWidth-8); tip.style.left=x+"px"; tip.style.top=(e.clientY+14)+"px"; }
function hideTip(){ tip.style.display="none"; }
function legend(items){ return `<div class="legend">${items.map(([n,c,line])=>`<span><i class="${line?"line":""}" style="background:${c}"></i>${n}</span>`).join("")}</div>`; }
function ticks(max){ const p = Math.pow(10, Math.floor(Math.log10(max||1))); const s=[1,2,5,10].map(m=>m*p).find(s=>max/s<=4)||p*10; const t=[0]; while(t[t.length-1]<max-1e-9) t.push(t[t.length-1]+s); return t; }
const W=600, H=120, L=40, B=16;
function axes(max, valFmt){ const t=ticks(max), top=t[t.length-1]||1; let g="";
  for(const v of t){ const y=H-B-(H-B-6)*v/top; g+=`<line x1="${L}" x2="${W}" y1="${y}" y2="${y}" stroke="var(--grid)" stroke-width="1"/><text x="${L-4}" y="${y+3}" text-anchor="end">${valFmt(v)}</text>`; }
  const months = days.map((d,i)=>[d,i]).filter(([d],i)=>i===0||d.endsWith("-01"));
  for(const [d,i] of months){ const x=L+(W-L)*(i+.5)/days.length; g+=`<text x="${x}" y="${H-2}" text-anchor="${i?"middle":"start"}">${MONTHS[+d.slice(5,7)-1]}${i?"":" "+(+d.slice(8))}</text>`; }
  g+=`<line x1="${L}" x2="${W}" y1="${H-B}" y2="${H-B}" stroke="var(--axis)"/>`; return [g, top]; }
function stacked(series, colorOf, labelOf, valFmt, withAverage){
  const totals = days.map(d => series.reduce((s,k)=>s+((DATAROW[d]||{})[k]||0),0));
  const [g, top] = axes(Math.max(...totals,1), valFmt); let bars="", hits="";
  const bw = (W-L)/days.length, gap = bw>3?1:0;
  days.forEach((d,i)=>{ let y=H-B; const row=DATAROW[d]||{};
    for(const k of series){ const v=row[k]||0; if(!v) continue; const h=(H-B-6)*v/top; y-=h;
      bars+=`<rect x="${L+i*bw+gap/2}" y="${y}" width="${Math.max(bw-gap,.6)}" height="${Math.max(h-(h>2?1:0),.5)}" fill="${colorOf(k)}"/>`; }
    hits+=`<rect data-d="${d}" x="${L+i*bw}" y="0" width="${bw}" height="${H-B}" fill="transparent"/>`; });
  let avg="";
  if(withAverage){ const pts=totals.map((_,i)=>{ const w=totals.slice(Math.max(0,i-6),i+1); return [L+(i+.5)*bw, H-B-(H-B-6)*(w.reduce((a,b)=>a+b,0)/w.length)/top]; });
    avg=`<polyline points="${pts.map(p=>p.join(",")).join(" ")}" fill="none" stroke="var(--ink)" stroke-width="2" stroke-linejoin="round"/>`; }
  return `<svg viewBox="0 0 ${W} ${H}">${g}${bars}${avg}${hits}</svg>`; }
function lines(series, valFmt, gaps, colorOf){ const val=(d,k)=>{ const v=(DATAROW[d]||{})[k]; return v==null ? (gaps?null:0) : v; };
  const max=Math.max(1e-9,...days.flatMap(d=>series.map(k=>val(d,k)||0)));
  const [g, top]=axes(max, valFmt); const bw=(W-L)/days.length; let out=""; let hits="";
  series.forEach((k,j)=>{ let run=[]; const runs=[run];
    days.forEach((d,i)=>{ const v=val(d,k); if(v==null){ if(run.length){ run=[]; runs.push(run); } return; } run.push([L+(i+.5)*bw, H-B-(H-B-6)*v/top]); });
    for(const r of runs){ if(!r.length) continue; if(r.length===1) out+=`<circle cx="${r[0][0]}" cy="${r[0][1]}" r="2" fill="${(colorOf||SLOT)(j)}"/>`;
      else out+=`<polyline points="${r.map(p=>p.join(",")).join(" ")}" fill="none" stroke="${(colorOf||SLOT)(j)}" stroke-width="2" stroke-linejoin="round"/>`; } });
  days.forEach((d,i)=>{ hits+=`<rect data-d="${d}" x="${L+i*bw}" y="0" width="${bw}" height="${H-B}" fill="transparent"/>`; });
  return `<svg viewBox="0 0 ${W} ${H}">${g}${out}${hits}</svg>`; }
function curve(points){ if(points.length<2) return `<svg viewBox="0 0 ${W} ${H}"></svg>`;
  const xmax=points[points.length-1][0]||1, ymax=Math.max(1,...points.map(p=>p[1]));
  const ty=ticks(ymax), ytop=ty[ty.length-1], tx=ticks(xmax), xtop=tx[tx.length-1];
  const X=v=>L+(W-L)*v/xtop, Y=v=>H-B-(H-B-6)*v/ytop; let g="";
  for(const v of ty) g+=`<line x1="${L}" x2="${W}" y1="${Y(v)}" y2="${Y(v)}" stroke="var(--grid)"/><text x="${L-4}" y="${Y(v)+3}" text-anchor="end">${v}</text>`;
  for(const v of tx) g+=`<text x="${X(v)}" y="${H-2}" text-anchor="${v?"middle":"start"}">${fmt(v)}</text>`;
  g+=`<line x1="${L}" x2="${W}" y1="${H-B}" y2="${H-B}" stroke="var(--axis)"/>`;
  let hits=""; points.forEach(([x,y,d])=>{ hits+=`<circle data-d="${d}" cx="${X(x)}" cy="${Y(y)}" r="5" fill="transparent"/>`; });
  return `<svg viewBox="0 0 ${W} ${H}">${g}<polyline points="${points.map(([x,y])=>X(x)+","+Y(y)).join(" ")}" fill="none" stroke="var(--ink)" stroke-width="2" stroke-linejoin="round"/>${hits}</svg>`; }
let DATAROW;
const grid=document.getElementById("grid");
for(const [name, tree] of Object.entries(DATA.trees)){
  const card=document.createElement("div"); card.className="card";
  const tokenSum=Object.values(tree.tokens).reduce((s,r)=>s+Object.values(r).reduce((a,b)=>a+b,0),0);
  const commitSum=Object.values(tree.commits).reduce((s,r)=>s+Object.values(r).reduce((a,b)=>a+b,0),0);
  let html=`<h2>${name}</h2><div class="total">${fmt(tokenSum)} единиц · ${commitSum} коммитов</div>`;
  DATAROW=tree.tokens; const wakes=DATA.wakes;
  html+=`<div class="ch" data-kind="tokens"><h3>Токены в день</h3>${legend([...wakes.map((w,i)=>[WAKES[w],SLOT(i)]),["среднее за 7 дней","var(--ink)",true]])}${stacked(wakes, w=>SLOT(wakes.indexOf(w)), w=>WAKES[w], fmt, true)}</div>`;
  const spent=d=>Object.values(tree.tokens[d]||{}).reduce((a,b)=>a+b,0);
  tree.ratio={}; days.forEach(d=>{ const changed=BANDS.reduce((s,b)=>s+((tree.churn[d]||{})[b]||0),0), units=spent(d);
    if(units>=FLOOR) tree.ratio[d]={"per M":changed/(units/1e6),"changed":changed,"units":units}; });
  const HOSTS=["claude","codex","cursor"], HOST_NAMES={"claude":"Claude Code","codex":"Codex","cursor":"Cursor"};
  DATAROW=tree.turns;
  html+=`<div class="ch" data-kind="turns"><h3>Ваших ходов в день</h3>${legend(HOSTS.map((h,i)=>[HOST_NAMES[h],SLOT(i)]))}${stacked(HOSTS,h=>SLOT(HOSTS.indexOf(h)),h=>HOST_NAMES[h],v=>String(Math.round(v)),false)}</div>`;
  DATAROW=tree.churn;
  html+=`<div class="ch" data-kind="churn"><h3>Изменённых строк за день, добавленных и удалённых</h3>${legend(BANDS.map((b,i)=>[BAND_NAMES[b],SLOT(i)]))}${stacked(BANDS,b=>SLOT(BANDS.indexOf(b)),b=>BAND_NAMES[b],fmt,false)}</div>`;
  const KINDS=["code","research","decisions","rules","skills"], KIND_NAMES={"code":"код","research":"исследования","decisions":"решения: архитектура, ADR, глоссарий, доки механизмов","rules":"правила","skills":"скиллы"};
  const reworkKinds=KINDS.filter(k=>Object.values(tree.rework||{}).some(r=>r[k]));
  DATAROW=tree.rework||{};
  html+=`<div class="ch" data-kind="rework"><h3>Переделок в день — единиц отданного, в которых изменили написанное раньше</h3>${legend(reworkKinds.map(k=>[KIND_NAMES[k],SLOT(KINDS.indexOf(k))]))}${stacked(reworkKinds,k=>SLOT(KINDS.indexOf(k)),k=>KIND_NAMES[k],v=>String(Math.round(v)),false)}</div>`;
  DATAROW=tree.ratio;
  html+=`<div class="ch" data-kind="ratio"><h3>Изменённых строк на миллион единиц, по дням</h3>${stacked(["per M"],()=>"var(--ink-2)",()=>"",fmt,false)}</div>`;
  const met=d=>(tree.records[d]||{})["criteria met"]||0;
  if(days.some(d=>met(d))){ let su=0, sc=0; tree.cumulative={}; const pts=[];
    days.forEach(d=>{ su+=spent(d); sc+=met(d); tree.cumulative[d]={"units":su,"criteria":sc}; if(spent(d)||met(d)) pts.push([su,sc,d]); });
    html+=`<div class="ch" data-kind="cumulative"><h3>Критериев отмечено нарастающим итогом — по единицам, потраченным с начала</h3>${curve(pts)}</div>`;
    tree.window={}; days.forEach((d,i)=>{ if(i<29) return; const w=days.slice(i-29,i+1), u=w.reduce((s,x)=>s+spent(x),0), k=w.reduce((s,x)=>s+met(x),0);
      if(u>=FLOOR) tree.window[d]={"per 100M":k/(u/1e8),"criteria":k,"units":u}; });
    DATAROW=tree.window;
    html+=`<div class="ch" data-kind="window"><h3>Критериев на сто миллионов единиц, окно 30 дней</h3>${lines(["per 100M"],v=>String(Math.round(v*10)/10),true,()=>"var(--ink)")}</div>`; }
  const kinds = tree.words==="steps" ? [...STEPS,"other","store's own writes"] : [...CONV,"other"];
  const kcolor = k => k==="other" ? "var(--other)" : k==="store's own writes" ? "var(--store)" : SLOT((tree.words==="steps"?STEPS:CONV).indexOf(k));
  const klabel = k => k==="other" ? (tree.words==="steps"?"прочие шаги":"прочие") : k==="store's own writes" ? "записи хранилища" : k;
  DATAROW=tree.commits; const used=kinds.filter(k=>Object.values(tree.commits).some(r=>r[k]));
  html+=`<div class="ch" data-kind="commits"><h3>Коммиты в день, ${tree.words==="steps"?"по шагу цикла":"по типу"}</h3>${legend(used.map(k=>[klabel(k),kcolor(k)]))}${stacked(used,kcolor,klabel,v=>String(v),false)}</div>`;
  const recs=Object.keys(RECORDS).filter(k=>Object.values(tree.records).some(r=>r[k]));
  if(recs.length){ DATAROW=tree.records;
    html+=`<div class="ch" data-kind="records"><h3>Записи в день</h3>${legend(recs.map((k,i)=>[RECORDS[k],SLOT(i),true]))}${lines(recs,v=>String(v))}</div>`; }
  card.innerHTML=html; grid.appendChild(card);
  card.querySelectorAll(".ch").forEach(ch=>{ const kind=ch.dataset.kind; const src=tree[kind];
    ch.querySelectorAll("[data-d]").forEach(r=>{ r.addEventListener("mousemove",e=>{ const d=r.dataset.d, row=src[d]||{};
      let rows; if(kind==="tokens"){ rows=wakes.filter(w=>row[w]).map(w=>[WAKES[w],fmt(row[w])]); rows.push(["всего",fmt(Object.values(row).reduce((a,b)=>a+b,0))]); }
      else if(kind==="commits"){ rows=used.filter(k=>row[k]).map(k=>[klabel(k),row[k]]); }
      else if(kind==="cumulative"){ const c=tree.cumulative[d]||{}; rows=[["единиц с начала",fmt(c.units||0)],["критериев с начала",c.criteria||0]]; }
      else if(kind==="window"){ rows=row.units?[["критериев на 100 М",(Math.round(row["per 100M"]*10)/10)],["критериев за 30 дней",row.criteria],["единиц за 30 дней",fmt(row.units)]]:[]; }
      else if(kind==="turns"){ rows=HOSTS.filter(h=>row[h]).map(h=>[HOST_NAMES[h],row[h]]); if(row["cursor steps"]) rows.push(["шагов агента в Cursor",row["cursor steps"]]); }
      else if(kind==="rework"){ rows=KINDS.filter(k=>row[k]).map(k=>[KIND_NAMES[k],row[k]]); }
      else if(kind==="churn"){ rows=BANDS.filter(b=>row[b]).map(b=>[BAND_NAMES[b],row[b]+" строк"]); }
      else if(kind==="ratio"){ rows=row.units?[["строк на миллион единиц",Math.round(row["per M"])],["изменено строк",row.changed],["единиц",fmt(row.units)]]:[]; }
      else rows=recs.filter(k=>row[k]).map(k=>[RECORDS[k],row[k]]);
      showTip(e, `${name} · ${d}`, rows.length?rows:[["ничего",""]]); }); r.addEventListener("mouseleave",hideTip); }); });
}
// With the harness and without it, per turn of the person's.
if(DATA.compare && DATA.compare.length){
  const per=(v,n)=>n?(v/n).toFixed(v/n>=10?0:1):"—";
  let c=`<h2 style="font-size:16px;margin:28px 0 8px">С харнессом и без — на ваш ход</h2><p class="lede">Те же репозитории до того, как харнесс до них дошёл, и после. Ваш ход — ваше сообщение в Cursor или Codex, ход, который разбудили вы, в Claude Code. Единицы — только Claude Code и Codex; Cursor считал токены лишь до января 2026, они стоят отдельно. «До» — обычно ранняя стадия проекта: разница показывает и стадию, и харнесс.</p>`;
  c+=`<table><tr><th>дерево</th><th>период</th><th>ваших ходов</th><th>из них Cursor</th><th>коммитов на ход</th><th>изменённых строк на ход</th><th>переделанных единиц на ход</th><th>из них файлов кода</th><th>единиц на ход</th><th>токенов Cursor на ход</th></tr>`;
  for(const r of DATA.compare){ c+=`<tr><td>${r.tree}</td><td>${r.period==="before"?"без":"с харнессом"} ${r.from} – ${r.to}</td><td>${r.turns}</td><td>${r.cursor}</td>
    <td>${per(r.commits,r.turns)}</td><td>${per(r.changed,r.turns)}</td><td>${per(r.reworked,r.turns)}</td><td>${per(r["reworked code"],r.turns)}</td>
    <td>${r.units?fmt(r.units/Math.max(r.claude+r.codex,1)):"—"}</td><td>${r["cursor tokens in"]?fmt((r["cursor tokens in"]+5*r["cursor tokens out"])/Math.max(r.cursor,1)):"—"}</td></tr>`; }
  const box=document.createElement("div"); box.innerHTML=c+"</table>"; document.getElementById("grid").after(box); }
// The table view: each tree's week, tokens and commits.
const weeks={}; for(const d of days){ const dt=new Date(d+"T12:00"); dt.setDate(dt.getDate()-((dt.getDay()+6)%7)); weeks[d]=dt.toISOString().slice(0,10); }
const names=Object.keys(DATA.trees); const wk=[...new Set(Object.values(weeks))];
let t=`<table><tr><th>неделя с</th>${names.map(n=>`<th>${n}: единиц</th><th>коммитов</th>`).join("")}</tr>`;
for(const w of wk){ t+=`<tr><td>${w}</td>`; for(const n of names){ const tr=DATA.trees[n]; let u=0,c=0;
  for(const d of days.filter(d=>weeks[d]===w)){ u+=Object.values(tr.tokens[d]||{}).reduce((a,b)=>a+b,0); c+=Object.values(tr.commits[d]||{}).reduce((a,b)=>a+b,0); }
  t+=`<td>${fmt(u)}</td><td>${c}</td>`; } t+="</tr>"; }
document.getElementById("table").innerHTML=t+"</table>";
</script></body></html>
"""


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__.splitlines()[0], file=sys.stderr)
        return 2
    folder = Path(argv[0])
    data = json.loads((folder / "daily.json").read_text(encoding="utf-8"))
    page = (PAGE.replace("__DATA__", json.dumps(data)).replace("__SINCE__", data["since"])
            .replace("__UNTIL__", data["until"]))
    (folder / "daily.html").write_text(page, encoding="utf-8")
    print(folder / "daily.html")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
