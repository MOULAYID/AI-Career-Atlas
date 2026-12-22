#!/usr/bin/env python3
"""Regenerate index.html (GitHub Pages) from data/roles.json.

Usage: python3 scripts/build-site.py
No dependencies. The output is a single self-contained HTML file:
inline CSS/JS only, no external assets, fonts, images or CDNs.
"""
import html
import json
import re
from collections import Counter, OrderedDict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/MOULAYID/AI-Career-Atlas"
BLOB = REPO + "/blob/main/"

CATEGORY_ORDER = [
    "Building models",
    "Data",
    "Product & engineering",
    "Business & applied",
    "Safety & governance",
    "Industry specialists",
]
CATEGORY_BLURB = {
    "Building models": "Train, adapt or deeply specialise models themselves.",
    "Data": "Turn raw data into answers, pipelines and training signal.",
    "Product & engineering": "Turn models into reliable products and platforms.",
    "Business & applied": "Sell, lead and apply AI inside organisations.",
    "Safety & governance": "Keep AI systems safe, legal and trustworthy.",
    "Industry specialists": "Apply AI inside one regulated or technical industry.",
}
LEVEL = {"Low": 1, "Entry–Mid": 1, "Easy–Medium": 1, "Low–Medium": 2,
         "Medium": 3, "Mid": 3, "Medium–High": 4, "Mid–High": 4,
         "High": 5, "Very high": 6, "Medium–Hard": 4, "Hard": 5,
         "Very hard": 6}


def esc(value):
    return html.escape(str(value), quote=True)


def time_bucket(value):
    """Bucket a free-text time-to-job-ready label for filtering/sorting."""
    nums = [int(n) for n in re.findall(r"\d+", value)]
    months = nums[0] * 12 if "year" in value and nums else (nums[0] if nums else 99)
    if months <= 4:
        return ("fast", "Fastest (starts ≤4 months)", months)
    if months <= 9:
        return ("mid", "Mid (starts 6–9 months)", months)
    return ("long", "Longer (starts 12+ months)", months)


def category_path(role):
    return str(Path(role["path"]).parent / "README.md")


def card(role):
    bucket, _, months = time_bucket(role["time"])
    tags = " ".join(role.get("tags", []))
    search = " ".join([role["title"], role["category"], tags,
                       role["coding"], role["difficulty"], role["demand"]]).lower()
    rows = "".join(
        f"<div><dt>{esc(k)}</dt><dd>{esc(role[v])}</dd></div>"
        for k, v in [("Coding", "coding"), ("Maths", "maths"),
                     ("Difficulty", "difficulty"), ("Time to job-ready", "time"),
                     ("Demand", "demand"), ("Remote", "remote"),
                     ("Salary label", "salary")])
    tag_html = "".join(f'<li>{esc(t)}</li>' for t in role.get("tags", []))
    return f"""<article class="card" data-slug="{esc(role['slug'])}"
      data-category="{esc(role['category'])}" data-coding="{esc(role['coding'])}"
      data-demand="{esc(role['demand'])}" data-time-bucket="{bucket}"
      data-time-months="{months}" data-demand-rank="{LEVEL.get(role['demand'], 0)}"
      data-difficulty-rank="{LEVEL.get(role['difficulty'], 0)}"
      data-search="{esc(search)}">
      <p class="eyebrow"><a href="{BLOB}{esc(category_path(role))}">{esc(role['category'])}</a></p>
      <h3><a href="{BLOB}{esc(role['path'])}">{esc(role['title'])}</a></h3>
      <dl>{rows}</dl>
      <ul class="tags" aria-label="Tags">{tag_html}</ul>
      <div class="card-actions">
        <a class="button" href="{BLOB}{esc(role['path'])}">Read the guide</a>
        <button type="button" class="compare-btn" data-compare="{esc(role['slug'])}"
          aria-pressed="false">Compare</button>
      </div>
    </article>"""


def options(values, all_label):
    out = [f'<option value="">{esc(all_label)}</option>']
    out += [f'<option value="{esc(v)}">{esc(v)}</option>' for v in values]
    return "".join(out)


def main():
    data = json.loads((ROOT / "data" / "roles.json").read_text(encoding="utf-8"))
    roles = data["roles"]
    counts = Counter(r["category"] for r in roles)
    assert len(roles) == 38, len(roles)
    assert [counts[c] for c in CATEGORY_ORDER] == [11, 4, 9, 5, 3, 6], counts
    for role in roles:
        assert (ROOT / role["path"]).is_file(), role["path"]
        assert (ROOT / category_path(role)).is_file(), category_path(role)

    ordered = sorted(roles, key=lambda r: (CATEGORY_ORDER.index(r["category"]),
                                           roles.index(r)))
    cat_cards = []
    for cat in CATEGORY_ORDER:
        sample = next(r for r in roles if r["category"] == cat)
        cat_cards.append(
            f'<li><a href="{BLOB}{esc(category_path(sample))}">'
            f'<strong>{esc(cat)}</strong><span>{counts[cat]} roles</span>'
            f'<small>{esc(CATEGORY_BLURB[cat])}</small></a></li>')
    coding_values = sorted({r["coding"] for r in roles},
                           key=lambda v: LEVEL.get(v, 0))
    demand_values = sorted({r["demand"] for r in roles},
                           key=lambda v: LEVEL.get(v, 0))
    embedded = json.dumps(roles, ensure_ascii=False).replace("</", "<\\/")
    today = date.today().isoformat()

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Career Atlas — 38 AI careers, mapped</title>
<meta name="description" content="A free, open-source map of 38 AI careers: what each role does, what to learn, where to learn it, and how to prove you can do it.">
<style>
:root{{--bg:#f7f7f4;--surface:#fff;--text:#17201b;--muted:#5b6a61;--line:#d9ded8;
--accent:#0b6e4f;--accent-soft:#e2f2ea;--focus:#b25f00;--shadow:0 10px 30px rgba(20,40,30,.08)}}
@media (prefers-color-scheme:dark){{:root{{--bg:#101613;--surface:#18201b;--text:#edf3ee;
--muted:#a9b8ad;--line:#2c3830;--accent:#55c79a;--accent-soft:#17352a;--focus:#ffb454;
--shadow:0 10px 30px rgba(0,0,0,.3)}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--text);
font:16px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif}}
a{{color:var(--accent)}}:focus-visible{{outline:3px solid var(--focus);outline-offset:2px}}
.wrap{{max-width:1180px;margin:auto;padding:0 20px}}
header{{padding:56px 0 30px}}h1{{font-size:clamp(2.2rem,6vw,4rem);line-height:1.02;margin:.15em 0}}
.lede{{font-size:1.2rem;max-width:760px;color:var(--muted)}}
.kicker{{text-transform:uppercase;letter-spacing:.14em;font-weight:700;color:var(--accent);font-size:.8rem}}
nav.links{{display:flex;flex-wrap:wrap;gap:10px;margin:24px 0}}
nav.links a,.button{{border:1px solid var(--line);background:var(--surface);border-radius:999px;
padding:8px 14px;text-decoration:none;font-weight:650}}
.stats{{display:flex;flex-wrap:wrap;gap:10px;color:var(--muted)}}
.stats strong{{color:var(--text)}}
.categories{{display:grid;grid-template-columns:repeat(auto-fit,minmax(165px,1fr));gap:12px;
list-style:none;padding:0;margin:28px 0}}
.categories a{{display:block;height:100%;background:var(--surface);border:1px solid var(--line);
border-radius:16px;padding:16px;text-decoration:none;color:var(--text);box-shadow:var(--shadow)}}
.categories span{{display:block;color:var(--accent);font-weight:750;margin:4px 0}}
.categories small{{color:var(--muted)}}
.controls{{position:sticky;top:0;z-index:5;background:var(--bg);padding:16px 0;border-block:1px solid var(--line)}}
.controls-grid{{display:grid;grid-template-columns:2fr repeat(5,1fr);gap:10px}}
label{{font-size:.82rem;font-weight:700;color:var(--muted);display:grid;gap:5px}}
input,select,button{{font:inherit;color:var(--text);background:var(--surface);
border:1px solid var(--line);border-radius:10px;padding:10px}}
#result-count{{color:var(--muted);margin:12px 0 0}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px;padding:26px 0 50px}}
.card{{background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:20px;
box-shadow:var(--shadow);display:flex;flex-direction:column}}
.card[hidden]{{display:none}}.eyebrow{{margin:0;text-transform:uppercase;letter-spacing:.08em;
font-size:.72rem;font-weight:800}}.eyebrow a{{text-decoration:none}}
h3{{font-size:1.35rem;line-height:1.2;margin:.35em 0 .7em}}h3 a{{color:var(--text);text-decoration:none}}
dl{{display:grid;grid-template-columns:1fr 1fr;gap:9px 14px;margin:0}}
dt{{font-size:.72rem;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);font-weight:750}}
dd{{margin:0;font-weight:620}}.tags{{display:flex;flex-wrap:wrap;gap:6px;list-style:none;padding:0;margin:16px 0}}
.tags li{{background:var(--accent-soft);border-radius:999px;padding:2px 9px;font-size:.78rem}}
.card-actions{{display:flex;gap:9px;margin-top:auto}}.compare-btn{{cursor:pointer;font-weight:650}}
.compare-btn[aria-pressed="true"]{{background:var(--accent);color:#fff;border-color:var(--accent)}}
#compare{{background:var(--surface);border:1px solid var(--line);border-radius:18px;
padding:20px;margin:0 0 50px;box-shadow:var(--shadow)}}
#compare[hidden]{{display:none}}.compare-head{{display:flex;justify-content:space-between;gap:16px;align-items:center}}
.table-wrap{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;min-width:560px}}
th,td{{text-align:left;border-top:1px solid var(--line);padding:10px;vertical-align:top}}
th:first-child{{color:var(--muted);width:170px}}footer{{border-top:1px solid var(--line);
padding:28px 0 44px;color:var(--muted)}}
@media(max-width:900px){{.controls-grid{{grid-template-columns:1fr 1fr}}}}
@media(max-width:540px){{.controls-grid{{grid-template-columns:1fr}}header{{padding-top:36px}}}}
</style>
</head>
<body>
<header class="wrap">
  <p class="kicker">Free · Open source · CC BY 4.0</p>
  <h1>AI Career Atlas</h1>
  <p class="lede">A map of <strong>38 AI careers</strong>: what each role really does,
  what to learn, where to learn it, and how to prove you can do it — with a decision
  card, skills map, checkpoint roadmap, curated sources, projects and interview prep
  for every role.</p>
  <nav class="links" aria-label="Atlas resources">
    <a href="{REPO}">GitHub repo</a>
    <a href="{BLOB}shared/foundations.md">Shared foundations</a>
    <a href="{BLOB}shared/source-bank.md">Source bank</a>
    <a href="{BLOB}docs/compare-all-roles.md">Compare all roles</a>
  </nav>
  <p class="stats"><span><strong>38</strong> role guides</span>
  <span><strong>6</strong> categories</span>
  <span><strong>574</strong> verified sources, none listed twice</span></p>
  <ul class="categories">{''.join(cat_cards)}</ul>
</header>

<main class="wrap">
  <section class="controls" aria-label="Search and filter roles">
    <div class="controls-grid">
      <label>Search roles or tags
        <input id="search" type="search" placeholder="e.g. LLM, robotics, marketing" autocomplete="off">
      </label>
      <label>Category
        <select id="filter-category">{options(CATEGORY_ORDER, "All categories")}</select>
      </label>
      <label>Coding level
        <select id="filter-coding">{options(coding_values, "Any coding level")}</select>
      </label>
      <label>Time to job-ready
        <select id="filter-time">
          <option value="">Any timeline</option>
          <option value="fast">Fastest (starts ≤4 months)</option>
          <option value="mid">Mid (starts 6–9 months)</option>
          <option value="long">Longer (starts 12+ months)</option>
        </select>
      </label>
      <label>Demand
        <select id="filter-demand">{options(demand_values, "Any demand")}</select>
      </label>
      <label>Sort by
        <select id="sort">
          <option value="atlas">Atlas order</option>
          <option value="title">Title A–Z</option>
          <option value="fastest">Fastest to job-ready</option>
          <option value="demand">Highest demand</option>
          <option value="difficulty">Easiest first</option>
        </select>
      </label>
    </div>
    <p id="result-count" role="status" aria-live="polite"></p>
  </section>

  <section class="grid" id="role-grid" aria-label="AI roles">
{''.join(card(r) for r in ordered)}
  </section>
  <p id="empty" hidden>No roles match those filters. Try clearing the search or choosing “Any”.</p>

  <section id="compare" hidden aria-label="Role comparison">
    <div class="compare-head">
      <h2>Compare roles</h2>
      <button type="button" id="clear-compare">Clear comparison</button>
    </div>
    <p>Select up to three roles with the Compare button on each card.</p>
    <div class="table-wrap"><table id="compare-table"></table></div>
  </section>
</main>

<footer><div class="wrap">
  <p><strong>AI Career Atlas</strong> · Content licensed
  <a href="{BLOB}LICENSE">CC BY 4.0</a> · Last updated {today} ·
  Generated from <a href="{BLOB}data/roles.json">data/roles.json</a> by
  <a href="{BLOB}scripts/build-site.py">scripts/build-site.py</a>.</p>
  <p>Salary, demand and remote labels are qualitative comparisons between roles,
  not market statistics — always check current listings for your country, city and experience.</p>
</div></footer>

<script>
const ROLES = {embedded};
const bySlug = Object.fromEntries(ROLES.map(r => [r.slug, r]));
const grid = document.getElementById('role-grid');
const cards = [...grid.querySelectorAll('.card')];
const fields = {{search:'search', category:'filter-category', coding:'filter-coding',
  time:'filter-time', demand:'filter-demand', sort:'sort'}};
const el = Object.fromEntries(Object.entries(fields).map(([k,id]) => [k, document.getElementById(id)]));
const selected = [];

function applyFilters() {{
  const q = el.search.value.trim().toLowerCase();
  let visible = cards.filter(card =>
    (!q || card.dataset.search.includes(q)) &&
    (!el.category.value || card.dataset.category === el.category.value) &&
    (!el.coding.value || card.dataset.coding === el.coding.value) &&
    (!el.time.value || card.dataset.timeBucket === el.time.value) &&
    (!el.demand.value || card.dataset.demand === el.demand.value));
  const sorters = {{
    title: (a,b) => bySlug[a.dataset.slug].title.localeCompare(bySlug[b.dataset.slug].title),
    fastest: (a,b) => a.dataset.timeMonths - b.dataset.timeMonths,
    demand: (a,b) => b.dataset.demandRank - a.dataset.demandRank,
    difficulty: (a,b) => a.dataset.difficultyRank - b.dataset.difficultyRank
  }};
  if (sorters[el.sort.value]) visible.sort(sorters[el.sort.value]);
  const visibleSet = new Set(visible);
  cards.forEach(card => card.hidden = !visibleSet.has(card));
  visible.forEach(card => grid.appendChild(card));
  document.getElementById('result-count').textContent =
    `Showing ${{visible.length}} of ${{cards.length}} roles`;
  document.getElementById('empty').hidden = visible.length !== 0;
}}
Object.values(el).forEach(input => input.addEventListener('input', applyFilters));

function renderCompare() {{
  const section = document.getElementById('compare');
  section.hidden = selected.length === 0;
  document.querySelectorAll('[data-compare]').forEach(btn => {{
    const active = selected.includes(btn.dataset.compare);
    btn.setAttribute('aria-pressed', active);
    btn.textContent = active ? 'Selected' : 'Compare';
  }});
  if (!selected.length) return;
  const rows = [['Category','category'],['Coding','coding'],['Maths','maths'],
    ['Difficulty','difficulty'],['Time to job-ready','time'],['Demand','demand'],
    ['Remote','remote'],['Salary label','salary']];
  const head = selected.map(slug => {{
    const r = bySlug[slug];
    return `<th><a href="{BLOB}${{r.path}}">${{r.title}}</a></th>`;
  }}).join('');
  const body = rows.map(([label,key]) =>
    `<tr><th scope="row">${{label}}</th>${{selected.map(slug =>
      `<td>${{bySlug[slug][key]}}</td>`).join('')}}</tr>`).join('');
  document.getElementById('compare-table').innerHTML =
    `<thead><tr><th scope="col">Role</th>${{head}}</tr></thead><tbody>${{body}}</tbody>`;
  section.scrollIntoView({{behavior:'smooth', block:'nearest'}});
}}
grid.addEventListener('click', event => {{
  const btn = event.target.closest('[data-compare]');
  if (!btn) return;
  const slug = btn.dataset.compare;
  const i = selected.indexOf(slug);
  if (i >= 0) selected.splice(i, 1);
  else if (selected.length < 3) selected.push(slug);
  else {{ alert('Compare holds up to 3 roles. Remove one first.'); return; }}
  renderCompare();
}});
document.getElementById('clear-compare').addEventListener('click', () => {{
  selected.length = 0; renderCompare();
}});
applyFilters();
</script>
</body>
</html>
"""
    (ROOT / "index.html").write_text(page, encoding="utf-8")
    print(f"Wrote index.html: {len(roles)} roles, counts "
          f"{[counts[c] for c in CATEGORY_ORDER]}, {len(page)} bytes")


if __name__ == "__main__":
    main()
