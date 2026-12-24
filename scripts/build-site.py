#!/usr/bin/env python3
"""Regenerate the whole GitHub Pages site: index.html from data/roles.json
plus an HTML page for every content markdown file (roles, categories,
foundations, source bank, compare, curation, contributing), so readers
stay on the website instead of being sent to GitHub.

Usage: python3 scripts/build-site.py
No dependencies. The output is a single self-contained HTML file:
inline CSS/JS only, no external assets, fonts, images or CDNs.
"""
import html
import json
import os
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


def role_html(role):
    return role["path"][:-3] + ".html"


def category_html(role):
    return str(Path(role["path"]).parent / "index.html")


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
      <p class="eyebrow"><a href="{esc(category_html(role))}">{esc(role['category'])}</a></p>
      <h3><a href="{esc(role_html(role))}">{esc(role['title'])}</a></h3>
      <dl>{rows}</dl>
      <ul class="tags" aria-label="Tags">{tag_html}</ul>
      <div class="card-actions">
        <a class="button" href="{esc(role_html(role))}">Read the guide</a>
        <a class="source-link" href="{BLOB}{esc(role['path'])}">View source</a>
        <button type="button" class="compare-btn" data-compare="{esc(role['slug'])}"
          aria-pressed="false">Compare</button>
      </div>
    </article>"""


def options(values, all_label):
    out = [f'<option value="">{esc(all_label)}</option>']
    out += [f'<option value="{esc(v)}">{esc(v)}</option>' for v in values]
    return "".join(out)


# ---------------------------------------------------------------------------
# Markdown -> HTML for the content pages.
#
# Dependency-free converter covering the markdown this repo actually uses:
# ATX headings (GitHub slug ids), paragraphs, bold/italic/strikethrough,
# inline code, links/images/autolinks, ordered/unordered/nested lists,
# task-list checkboxes, tables, blockquotes, horizontal rules, fenced code
# (mermaid rendered as a readable code block), and raw <details>/<summary>
# passthrough. Internal .md links are rewritten to the generated .html
# pages so readers stay on the website; GitHub is only a secondary
# "view source" target for files that have no page (templates, .github,
# LICENSE, data files, ...).
# ---------------------------------------------------------------------------

# Source markdown -> generated page (repo-relative posix paths).
# README.md is the site home (index.html, generated from roles.json).
PAGE_MAP = {"README.md": "index.html", "CONTRIBUTING.md": "CONTRIBUTING.html"}


def discover_pages():
    """All content markdown files that get an HTML page, sorted."""
    pages = {}
    for pattern in ("roles/*/*.md", "shared/*.md", "shared/sources/*.md"):
        for path in sorted(ROOT.glob(pattern)):
            rel = path.relative_to(ROOT).as_posix()
            pages[rel] = (str(Path(rel).parent / "index.html")
                          if path.name == "README.md" else rel[:-3] + ".html")
    for rel in ("docs/compare-all-roles.md", "docs/how-we-curate.md",
                "CONTRIBUTING.md"):
        pages[rel] = rel[:-3] + ".html"
    return pages


def github_slug(text):
    """GitHub heading anchor: lowercase, drop punctuation, spaces -> '-'."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)      # links -> text
    text = re.sub(r"[`*_~]", "", text)                        # emphasis/code
    text = html.unescape(text).strip().lower()
    text = "".join(c for c in text if c.isalnum() or c in " -_")
    return text.replace(" ", "-")


class Markdown:
    """Convert one markdown file; ctx carries link rewriting + slug state."""

    def __init__(self, source_rel, page_map):
        self.source_rel = source_rel            # e.g. roles/data/data-analyst.md
        self.page_rel = page_map[source_rel]    # e.g. roles/data/data-analyst.html
        self.page_map = page_map
        self.slug_counts = {}

    # -- links -------------------------------------------------------------
    def rewrite(self, url):
        if re.match(r"^(https?://|mailto:|#)", url):
            return url
        path, _, anchor = url.partition("#")
        if not path:
            return url
        target = os.path.normpath(os.path.join(
            os.path.dirname(self.source_rel), path)).replace(os.sep, "/")
        if target in self.page_map:
            href = os.path.relpath(self.page_map[target],
                                   os.path.dirname(self.page_rel) or ".")
            href = href.replace(os.sep, "/")
        elif target == "README.md":
            href = os.path.relpath("index.html",
                                   os.path.dirname(self.page_rel) or ".")
            href = href.replace(os.sep, "/")
        else:  # no page for this file: secondary GitHub source link
            href = BLOB + target
        return href + ("#" + anchor if anchor else "")

    # -- inline ------------------------------------------------------------
    def inline(self, text):
        out, i, n = [], 0, len(text)
        while i < n:
            rest = text[i:]
            m = re.match(r"\\([\\`*_{}\[\]()#+\-.!|>])", rest)
            if m:
                out.append(esc(m.group(1))); i += 2; continue
            m = re.match(r"(`+)(.+?)\1", rest, re.S)
            if m:
                out.append(f"<code>{esc(m.group(2).strip())}</code>")
                i += m.end(); continue
            m = re.match(r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", rest)
            if m:
                out.append(f'<img src="{esc(self.rewrite(m.group(2)))}" '
                           f'alt="{esc(m.group(1))}">')
                i += m.end(); continue
            m = re.match(r"\[([^\]]+)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", rest)
            if m:
                out.append(f'<a href="{esc(self.rewrite(m.group(2)))}">'
                           f"{self.inline(m.group(1))}</a>")
                i += m.end(); continue
            m = re.match(r"<(https?://[^>\s]+)>", rest)
            if m:
                out.append(f'<a href="{esc(m.group(1))}">{esc(m.group(1))}</a>')
                i += m.end(); continue
            done = False
            for delim, tag in (("**", "strong"), ("__", "strong"),
                               ("~~", "del"), ("*", "em"), ("_", "em")):
                if rest.startswith(delim):
                    end = rest.find(delim, len(delim))
                    if end > len(delim):
                        inner = rest[len(delim):end]
                        if delim == "_" and i > 0 and (text[i - 1].isalnum()):
                            break
                        out.append(f"<{tag}>{self.inline(inner)}</{tag}>")
                        i += end + len(delim); done = True; break
            if done:
                continue
            m = re.match(r"https?://[^\s<>\]]+", rest)
            if m and (i == 0 or text[i - 1] in " \t("):
                url = m.group(0).rstrip(".,;:!?")
                out.append(f'<a href="{esc(url)}">{esc(url)}</a>')
                i += len(url); continue
            out.append(esc(text[i])); i += 1
        return "".join(out)

    # -- blocks ------------------------------------------------------------
    def heading_id(self, text):
        slug = github_slug(text)
        seen = self.slug_counts.get(slug, 0)
        self.slug_counts[slug] = seen + 1
        return slug if seen == 0 else f"{slug}-{seen}"

    @staticmethod
    def split_row(line):
        cells, cur, i = [], "", 0
        line = line.strip().strip("|")
        while i < len(line):
            if line[i] == "\\" and i + 1 < len(line) and line[i + 1] == "|":
                cur += "|"; i += 2
            elif line[i] == "|":
                cells.append(cur.strip()); cur = ""; i += 1
            else:
                cur += line[i]; i += 1
        cells.append(cur.strip())
        return cells

    def render_list(self, items):
        """items: [(indent, ordered, checkbox_or_None, text)] -> nested HTML."""
        def build(pos, base_indent):
            ordered = items[pos][1]
            tag = "ol" if ordered else "ul"
            cls = ' class="task-list"' if any(
                it[2] is not None for it in items[pos:]
                if it[0] == base_indent) else ""
            parts = [f"<{tag}{cls}>"]
            while pos < len(items) and items[pos][0] >= base_indent:
                indent, _, checkbox, text = items[pos]
                if indent > base_indent:      # shouldn't happen; safety
                    sub, pos = build(pos, indent)
                    parts[-1] = parts[-1][:-5] + sub + "</li>"
                    continue
                pos += 1
                if checkbox is not None:
                    box = ('<input type="checkbox" disabled'
                           + (" checked" if checkbox else "") + "> ")
                    body = box + self.inline(text)
                else:
                    body = self.inline(text)
                if pos < len(items) and items[pos][0] > base_indent:
                    sub, pos = build(pos, items[pos][0])
                    body += sub
                parts.append(f"<li>{body}</li>")
            parts.append(f"</{tag}>")
            return "".join(parts), pos
        return build(0, items[0][0])[0]

    def convert(self, md):
        lines = md.split("\n")
        out, i, n = [], 0, len(lines)
        list_re = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")
        while i < n:
            line = lines[i]
            if not line.strip():
                i += 1; continue
            m = re.match(r"^```(\w*)\s*$", line)
            if m:  # fenced code (mermaid -> readable code block)
                lang, buf = m.group(1), []
                i += 1
                while i < n and not re.match(r"^```\s*$", lines[i]):
                    buf.append(lines[i]); i += 1
                i += 1
                cls = f' class="language-{esc(lang)}"' if lang else ""
                note = ('<p class="diagram-note">Diagram source '
                        '(renders as a map on GitHub):</p>'
                        if lang == "mermaid" else "")
                out.append(note + f"<pre><code{cls}>"
                           + esc("\n".join(buf)) + "</code></pre>")
                continue
            m = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)
            if m:
                level, text = len(m.group(1)), m.group(2)
                out.append(f'<h{level} id="{self.heading_id(text)}">'
                           f"{self.inline(text)}</h{level}>")
                i += 1; continue
            if re.match(r"^(\*\*\*|---|___)\s*$", line):
                out.append("<hr>"); i += 1; continue
            if re.match(r"^\s*</?(details|summary)\b", line):
                # Raw passthrough; summary text may carry inline markdown
                # outside the tags, which is already HTML in this repo.
                out.append(line.strip()); i += 1; continue
            if line.lstrip().startswith("<") and re.match(
                    r"^\s*</?[a-zA-Z][^>]*>\s*$", line):
                out.append(line.strip()); i += 1; continue
            if line.startswith(">"):
                buf = []
                while i < n and lines[i].startswith(">"):
                    buf.append(re.sub(r"^>\s?", "", lines[i])); i += 1
                inner = Markdown(self.source_rel, self.page_map)
                inner.slug_counts = self.slug_counts
                out.append("<blockquote>"
                           + inner.convert("\n".join(buf)) + "</blockquote>")
                continue
            if (line.strip().startswith("|") and i + 1 < n
                    and re.match(r"^\|?[\s:|-]+\|?$", lines[i + 1].strip())
                    and "-" in lines[i + 1]):
                header = self.split_row(line)
                aligns = []
                for cell in self.split_row(lines[i + 1]):
                    aligns.append("center" if cell.startswith(":")
                                  and cell.endswith(":") else
                                  "right" if cell.endswith(":") else "left")
                i += 2
                rows = []
                while i < n and lines[i].strip().startswith("|"):
                    rows.append(self.split_row(lines[i])); i += 1
                def cell(tag, text, align):
                    style = (f' style="text-align:{align}"'
                             if align != "left" else "")
                    return f"<{tag}{style}>{self.inline(text)}</{tag}>"
                thead = "".join(cell("th", h, aligns[j] if j < len(aligns)
                                     else "left")
                                for j, h in enumerate(header))
                body = "".join(
                    "<tr>" + "".join(
                        cell("td", c, aligns[j] if j < len(aligns) else "left")
                        for j, c in enumerate(row)) + "</tr>"
                    for row in rows)
                out.append(f'<div class="table-wrap"><table><thead><tr>{thead}'
                           f"</tr></thead><tbody>{body}</tbody></table></div>")
                continue
            if list_re.match(line):
                items = []
                while i < n:
                    m = list_re.match(lines[i])
                    if m:
                        indent = len(m.group(1).expandtabs(2))
                        ordered = m.group(2)[0].isdigit()
                        text = m.group(3)
                        checkbox = None
                        cm = re.match(r"^\[([ xX])\]\s+(.*)$", text)
                        if cm:
                            checkbox = cm.group(1).lower() == "x"
                            text = cm.group(2)
                        items.append([indent, ordered, checkbox, text])
                        i += 1; continue
                    if lines[i].strip() and items and \
                            len(lines[i]) - len(lines[i].lstrip()) >= 2:
                        items[-1][3] += " " + lines[i].strip()  # wrapped item
                        i += 1; continue
                    break
                out.append(self.render_list(items))
                continue
            buf = [line.strip()]; i += 1
            while i < n and lines[i].strip() and not (
                    re.match(r"^(#{1,6}\s|```|>|(\*\*\*|---|___)\s*$)", lines[i])
                    or list_re.match(lines[i])
                    or re.match(r"^\s*</?(details|summary)\b", lines[i])
                    or (lines[i].strip().startswith("|") and i + 1 < n
                        and "-" in lines[i + 1])):
                buf.append(lines[i].strip()); i += 1
            out.append(f"<p>{self.inline(' '.join(buf))}</p>")
        return "\n".join(out)


THEME_INIT = """<script>
(function(){try{var t=localStorage.getItem('atlas-theme');
if(t==='dark'||t==='light')document.documentElement.dataset.theme=t;}catch(e){}})();
function toggleTheme(){var d=document.documentElement;
var next=d.dataset.theme==='dark'?'light':'dark';d.dataset.theme=next;
try{localStorage.setItem('atlas-theme',next);}catch(e){}}
</script>"""

THEME_BUTTON = ('<button type="button" class="theme-toggle" onclick="toggleTheme()" '
                'aria-label="Switch between light and dark theme" '
                'title="Switch theme"><span class="icon-moon" aria-hidden="true">\u263e</span>'
                '<span class="icon-sun" aria-hidden="true">\u2600</span></button>')

DOC_CSS = """
:root{--bg:#f7f7f4;--surface:#fff;--text:#17201b;--muted:#5b6a61;--line:#d9ded8;
--accent:#0b6e4f;--accent-soft:#e2f2ea;--focus:#b25f00;--shadow:0 10px 30px rgba(20,40,30,.08)}
:root[data-theme=dark]{--bg:#101613;--surface:#18201b;--text:#edf3ee;
--muted:#a9b8ad;--line:#2c3830;--accent:#55c79a;--accent-soft:#17352a;--focus:#ffb454;
--shadow:0 10px 30px rgba(0,0,0,.3)}
.theme-toggle{border:1px solid var(--line);background:var(--surface);color:var(--text);border-radius:999px;width:38px;height:38px;font-size:1.05rem;cursor:pointer;line-height:1}
.theme-toggle .icon-sun{display:none}:root[data-theme=dark] .theme-toggle .icon-sun{display:inline}
:root[data-theme=dark] .theme-toggle .icon-moon{display:none}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);
font:16px/1.65 system-ui,-apple-system,"Segoe UI",sans-serif}
a{color:var(--accent)}:focus-visible{outline:3px solid var(--focus);outline-offset:2px}
.wrap{max-width:880px;margin:auto;padding:0 20px}
header.site{border-bottom:1px solid var(--line);background:var(--surface)}
header.site .wrap{display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center;padding-top:14px;padding-bottom:14px}
.brand{font-weight:800;color:var(--text);text-decoration:none;font-size:1.05rem;margin-right:auto}
nav.site{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:.92rem}
nav.site a{text-decoration:none;font-weight:650}
.breadcrumb{color:var(--muted);font-size:.9rem;margin:22px 0 0}
.breadcrumb a{text-decoration:none}
main{padding:10px 0 40px}
h1{font-size:clamp(1.9rem,5vw,2.7rem);line-height:1.12;margin:.4em 0 .5em}
h2{font-size:1.45rem;margin:1.6em 0 .5em;border-top:1px solid var(--line);padding-top:.9em}
h3{font-size:1.15rem;margin:1.4em 0 .4em}h4{margin:1.2em 0 .4em}
blockquote{margin:1em 0;padding:.6em 1em;border-left:4px solid var(--accent);
background:var(--accent-soft);border-radius:0 12px 12px 0}
blockquote p{margin:.3em 0}
code{background:var(--accent-soft);border-radius:6px;padding:.1em .35em;font-size:.92em}
pre{background:var(--surface);border:1px solid var(--line);border-radius:12px;
padding:16px;overflow-x:auto}pre code{background:none;padding:0}
.table-wrap{overflow-x:auto;margin:1em 0}
table{border-collapse:collapse;width:100%;background:var(--surface);
border:1px solid var(--line);border-radius:12px;overflow:hidden}
th,td{text-align:left;border-top:1px solid var(--line);padding:9px 12px;vertical-align:top}
thead th{border-top:none;background:var(--accent-soft)}
ul.task-list{list-style:none;padding-left:.2em}
li{margin:.3em 0}details{margin:1em 0;background:var(--surface);
border:1px solid var(--line);border-radius:12px;padding:6px 16px}
summary{cursor:pointer;font-weight:700;padding:8px 0}
details h2{border-top:none;padding-top:.2em}
hr{border:none;border-top:1px solid var(--line);margin:2em 0}
img{max-width:100%}
footer.site{border-top:1px solid var(--line);padding:24px 0 40px;color:var(--muted);font-size:.92rem}
"""


def rel_href(from_page, to_page):
    return os.path.relpath(to_page, os.path.dirname(from_page) or ".") \
        .replace(os.sep, "/")


def page_title(md, fallback):
    m = re.search(r"^#\s+(.+)$", md, re.M)
    if not m:
        return fallback
    return re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1",
                  re.sub(r"[`*_~]", "", m.group(1))).strip()


def breadcrumb(source_rel, page_rel, title, roles_by_path):
    home = f'<a href="{rel_href(page_rel, "index.html")}">Atlas home</a>'
    parts = [home]
    if source_rel in roles_by_path:
        role = roles_by_path[source_rel]
        cat_page = str(Path(source_rel).parent / "index.html")
        parts.append(f'<a href="{rel_href(page_rel, cat_page)}">'
                     f"{esc(role['category'])}</a>")
    elif re.match(r"roles/[^/]+/README\.md$", source_rel):
        pass  # category landing page: Home > Category
    elif source_rel.startswith("shared/sources/"):
        parts.append(f'<a href="{rel_href(page_rel, "shared/source-bank.html")}">'
                     "Source bank</a>")
    elif source_rel.startswith("shared/"):
        parts.append("Shared")
    elif source_rel.startswith("docs/"):
        parts.append("Docs")
    parts.append(f"<span aria-current=\"page\">{esc(title)}</span>")
    return '<nav class="breadcrumb" aria-label="Breadcrumb">' \
        + " › ".join(parts) + "</nav>"


def build_pages(today):
    page_map = discover_pages()
    assert len(page_map) == 60, len(page_map)
    data = json.loads((ROOT / "data" / "roles.json").read_text(encoding="utf-8"))
    roles_by_path = {r["path"]: r for r in data["roles"]}
    written = []
    for source_rel in sorted(page_map):
        page_rel = page_map[source_rel]
        md = (ROOT / source_rel).read_text(encoding="utf-8")
        title = page_title(md, Path(source_rel).stem)
        body = Markdown(source_rel, page_map).convert(md)
        nav = "".join(
            f'<a href="{rel_href(page_rel, target)}">{label}</a>'
            for label, target in [
                ("All roles", "index.html"),
                ("Compare", "docs/compare-all-roles.html"),
                ("Foundations", "shared/foundations.html"),
                ("Source bank", "shared/source-bank.html"),
                ("Contribute", "CONTRIBUTING.html")])
        page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} — AI Career Atlas</title>
<meta name="description" content="{esc(title)}: part of AI Career Atlas, a free open-source map of 39 AI careers.">
{THEME_INIT}<style>{DOC_CSS}</style>
</head>
<body>
<header class="site"><div class="wrap">
<a class="brand" href="{rel_href(page_rel, 'index.html')}">AI Career Atlas</a>
<nav class="site" aria-label="Site">{nav}<a href="{REPO}">GitHub repo</a></nav>
{THEME_BUTTON}
</div></header>
<div class="wrap">
{breadcrumb(source_rel, page_rel, title, roles_by_path)}
<main>
{body}
</main>
</div>
<footer class="site"><div class="wrap">
<p><strong>AI Career Atlas</strong> · Content licensed
<a href="{BLOB}LICENSE">CC BY 4.0</a> · Last updated {today} ·
<a href="{BLOB}{esc(source_rel)}">Edit / view source on GitHub</a></p>
<p>Salary, demand and remote labels are qualitative comparisons between roles,
not market statistics — always check current listings for your country, city and experience.</p>
</div></footer>
</body>
</html>
"""
        out = ROOT / page_rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page, encoding="utf-8")
        written.append(page_rel)
    return written


def main():
    data = json.loads((ROOT / "data" / "roles.json").read_text(encoding="utf-8"))
    roles = data["roles"]
    counts = Counter(r["category"] for r in roles)
    assert len(roles) == 39, len(roles)
    assert [counts[c] for c in CATEGORY_ORDER] == [11, 4, 10, 5, 3, 6], counts
    for role in roles:
        assert (ROOT / role["path"]).is_file(), role["path"]
        assert (ROOT / category_path(role)).is_file(), category_path(role)

    ordered = sorted(roles, key=lambda r: (CATEGORY_ORDER.index(r["category"]),
                                           roles.index(r)))
    cat_cards = []
    for cat in CATEGORY_ORDER:
        sample = next(r for r in roles if r["category"] == cat)
        cat_cards.append(
            f'<li><a href="{esc(category_html(sample))}">'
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
<title>AI Career Atlas — 39 AI careers, mapped</title>
<meta name="description" content="A free, open-source map of 39 AI careers: what each role does, what to learn, where to learn it, and how to prove you can do it.">
{THEME_INIT}<style>
:root{{--bg:#f7f7f4;--surface:#fff;--text:#17201b;--muted:#5b6a61;--line:#d9ded8;
--accent:#0b6e4f;--accent-soft:#e2f2ea;--focus:#b25f00;--shadow:0 10px 30px rgba(20,40,30,.08)}}
:root[data-theme=dark]{{--bg:#101613;--surface:#18201b;--text:#edf3ee;
--muted:#a9b8ad;--line:#2c3830;--accent:#55c79a;--accent-soft:#17352a;--focus:#ffb454;
--shadow:0 10px 30px rgba(0,0,0,.3)}}
.theme-toggle{{border:1px solid var(--line);background:var(--surface);color:var(--text);border-radius:999px;width:38px;height:38px;font-size:1.05rem;cursor:pointer;line-height:1}}
.theme-toggle .icon-sun{{display:none}}:root[data-theme=dark] .theme-toggle .icon-sun{{display:inline}}
:root[data-theme=dark] .theme-toggle .icon-moon{{display:none}}
header .theme-toggle{{float:right}}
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
.card-actions{{display:flex;gap:9px;margin-top:auto;align-items:center;flex-wrap:wrap}}
.source-link{{font-size:.85rem;color:var(--muted)}}.compare-btn{{cursor:pointer;font-weight:650}}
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
  {THEME_BUTTON}
  <p class="kicker">Free · Open source · CC BY 4.0</p>
  <h1>AI Career Atlas</h1>
  <p class="lede">A map of <strong>39 AI careers</strong>: what each role really does,
  what to learn, where to learn it, and how to prove you can do it — with a decision
  card, skills map, checkpoint roadmap, curated sources, projects and interview prep
  for every role.</p>
  <nav class="links" aria-label="Atlas resources">
    <a href="docs/compare-all-roles.html">Compare all roles</a>
    <a href="shared/foundations.html">Shared foundations</a>
    <a href="shared/source-bank.html">Source bank</a>
    <a href="CONTRIBUTING.html">Contribute</a>
    <a href="{REPO}">GitHub repo</a>
  </nav>
  <p class="stats"><span><strong>39</strong> role guides</span>
  <span><strong>6</strong> categories</span>
  <span><strong>587</strong> verified sources, none listed twice</span></p>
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
    return `<th><a href="${{r.path.slice(0, -3) + '.html'}}">${{r.title}}</a></th>`;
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
    pages = build_pages(today)
    print(f"Wrote index.html: {len(roles)} roles, counts "
          f"{[counts[c] for c in CATEGORY_ORDER]}, {len(page)} bytes")
    print(f"Wrote {len(pages)} content pages: " + ", ".join(pages))


if __name__ == "__main__":
    main()
