from __future__ import annotations

import json
import re
from pathlib import Path

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parent

DOCS = [
    {
        "slug": "mcq",
        "title": "MCQ",
        "subtitle": "Deep Water Multiple Choice Questions",
        "source": Path(
            r"C:\Users\harsh\OneDrive\Desktop\App Data\Class - XIIth\FLAMINGO\3. Deep Water\MCQ.pdf"
        ),
    },
    {
        "slug": "qa",
        "title": "Q&A",
        "subtitle": "Deep Water Textual Questions and Answers",
        "source": Path(
            r"C:\Users\harsh\OneDrive\Desktop\App Data\Class - XIIth\FLAMINGO\3. Deep Water\Q&A.pdf"
        ),
    },
    {
        "slug": "rbse-pyq",
        "title": "RBSE PYQ",
        "subtitle": "Deep Water Previous Year Questions",
        "source": Path(
            r"C:\Users\harsh\OneDrive\Desktop\App Data\Class - XIIth\FLAMINGO\3. Deep Water\RBSE - PYQ.pdf"
        ),
    },
    {
        "slug": "rbse-qa",
        "title": "RBSE Q&A",
        "subtitle": "Deep Water Important RBSE Board Q&A",
        "source": Path(
            r"C:\Users\harsh\OneDrive\Desktop\App Data\Class - XIIth\FLAMINGO\3. Deep Water\RBSE Q&A.pdf"
        ),
    },
]


def normalize_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def js_dump(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, indent=2)


def build_index(documents: list[dict[str, object]]) -> str:
    cards = []
    for doc in documents:
        cards.append(
            f"""
            <a class="doc-card" href="pages/{doc['slug']}.html">
              <span class="doc-card__eyebrow">PDF to HTML</span>
              <h2>{doc['title']}</h2>
              <p>{doc['subtitle']}</p>
              <div class="doc-card__meta">
                <span>{doc['page_count']} pages</span>
                <span>{doc['char_count']} characters</span>
              </div>
            </a>
            """.strip()
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Deep Water Study Material</title>
  <meta name="description" content="HTML version of Deep Water study material extracted from PDF files.">
  <link rel="stylesheet" href="assets/styles.css">
</head>
<body class="home-body">
  <main class="home-shell">
    <section class="hero">
      <p class="eyebrow">Class XII English</p>
      <h1>Deep Water Study Material</h1>
      <p class="hero-copy">All four PDFs have been converted into lightweight HTML pages with shared styling and fast navigation. No Google PDF viewer is used here.</p>
    </section>

    <section class="doc-grid">
      {''.join(cards)}
    </section>
  </main>
</body>
</html>
"""


def build_page(doc: dict[str, object], index_lookup: list[dict[str, object]]) -> str:
    nav_links = []
    for item in index_lookup:
        active = " nav-link--active" if item["slug"] == doc["slug"] else ""
        nav_links.append(
            f'<a class="nav-link{active}" href="{item["slug"]}.html">{item["title"]}</a>'
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{doc['title']} | Deep Water</title>
  <meta name="description" content="{doc['subtitle']} converted from PDF into HTML.">
  <link rel="stylesheet" href="../assets/styles.css">
</head>
<body>
  <div class="page-shell">
    <aside class="sidebar">
      <a class="brand-link" href="../index.html">Deep Water</a>
      <p class="sidebar-copy">Fast HTML notes split into separate pages for smoother browsing.</p>
      <nav class="nav-list">
        {''.join(nav_links)}
      </nav>
    </aside>

    <main class="content-shell">
      <header class="content-header">
        <p class="eyebrow">Extracted from PDF</p>
        <h1>{doc['title']}</h1>
        <p>{doc['subtitle']}</p>
        <div class="stat-row">
          <span>{doc['page_count']} pages</span>
          <span>{doc['char_count']} characters</span>
        </div>
      </header>

      <section class="pdf-viewer-panel">
        <div class="pdf-viewer-toolbar">
          <div>
            <p class="eyebrow">Local PDF View</p>
            <h2>Built-in reader</h2>
          </div>
          <div class="pdf-actions">
            <a class="action-link" href="../pdfs/{doc['slug']}.pdf" target="_blank" rel="noreferrer">Open PDF</a>
            <a class="action-link" href="../pdfs/{doc['slug']}.pdf" download>Download PDF</a>
          </div>
        </div>
        <div class="pdf-frame-shell">
          <iframe
            class="pdf-frame"
            src="../pdfs/{doc['slug']}.pdf#toolbar=0&navpanes=0"
            title="{doc['title']} PDF"
            loading="lazy"
          ></iframe>
        </div>
      </section>

      <section class="toolbar">
        <label class="search-field" for="searchBox">Search this document</label>
        <input id="searchBox" type="search" placeholder="Type to filter page content...">
      </section>

      <section class="page-nav-panel">
        <h2>Pages</h2>
        <div id="pageNav" class="page-nav"></div>
      </section>

      <section id="documentRoot" class="document-root" aria-live="polite"></section>
    </main>
  </div>

  <script src="../data/{doc['slug']}.js"></script>
  <script src="../assets/app.js"></script>
</body>
</html>
"""


def build_styles() -> str:
    return """* {
  box-sizing: border-box;
}

:root {
  --bg: #f4efe7;
  --surface: #fffaf2;
  --surface-strong: #ffffff;
  --ink: #1f2933;
  --muted: #5b6872;
  --line: #decfb8;
  --accent: #9f5f28;
  --accent-soft: #f0dfc6;
  --shadow: 0 20px 45px rgba(73, 50, 23, 0.08);
  --radius: 22px;
}

html {
  scroll-behavior: smooth;
}

body {
  margin: 0;
  font-family: Georgia, "Times New Roman", serif;
  color: var(--ink);
  background:
    radial-gradient(circle at top left, rgba(159, 95, 40, 0.12), transparent 28%),
    linear-gradient(180deg, #f7f1e8 0%, #efe4d2 100%);
}

a {
  color: inherit;
  text-decoration: none;
}

.home-body {
  min-height: 100vh;
}

.home-shell {
  width: min(1120px, calc(100% - 32px));
  margin: 0 auto;
  padding: 48px 0 64px;
}

.hero,
.doc-card,
.sidebar,
.content-header,
.pdf-viewer-panel,
.toolbar,
.page-nav-panel,
.page-card {
  background: rgba(255, 250, 242, 0.92);
  border: 1px solid rgba(222, 207, 184, 0.9);
  border-radius: var(--radius);
  box-shadow: var(--shadow);
}

.hero {
  padding: 32px;
  margin-bottom: 24px;
}

.eyebrow {
  margin: 0 0 8px;
  color: var(--accent);
  text-transform: uppercase;
  letter-spacing: 0.12em;
  font-size: 0.78rem;
  font-weight: 700;
}

.hero h1,
.content-header h1 {
  margin: 0 0 12px;
  font-size: clamp(2rem, 4vw, 3.5rem);
  line-height: 1.05;
}

.hero-copy,
.content-header p,
.sidebar-copy {
  margin: 0;
  color: var(--muted);
  line-height: 1.6;
}

.doc-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 18px;
}

.doc-card {
  padding: 22px;
  transition: transform 160ms ease, border-color 160ms ease;
}

.doc-card:hover {
  transform: translateY(-4px);
  border-color: var(--accent);
}

.doc-card h2 {
  margin: 8px 0 10px;
}

.doc-card p {
  margin: 0 0 16px;
  color: var(--muted);
  line-height: 1.55;
}

.doc-card__eyebrow,
.doc-card__meta span,
.stat-row span,
.page-jump,
.search-field,
.page-label {
  font-size: 0.85rem;
}

.doc-card__meta,
.stat-row {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  color: var(--accent);
}

.page-shell {
  width: min(1320px, calc(100% - 24px));
  margin: 0 auto;
  padding: 24px 0;
  display: grid;
  grid-template-columns: 280px minmax(0, 1fr);
  gap: 22px;
}

.sidebar {
  position: sticky;
  top: 20px;
  align-self: start;
  padding: 24px;
}

.brand-link {
  display: inline-block;
  font-size: 1.4rem;
  font-weight: 700;
  margin-bottom: 12px;
}

.nav-list {
  display: grid;
  gap: 10px;
  margin-top: 22px;
}

.nav-link {
  display: block;
  padding: 12px 14px;
  border: 1px solid var(--line);
  border-radius: 14px;
  color: var(--muted);
  background: rgba(255, 255, 255, 0.45);
}

.nav-link--active,
.nav-link:hover,
.page-jump:hover,
.page-jump--active {
  border-color: var(--accent);
  color: var(--accent);
  background: var(--accent-soft);
}

.content-shell {
  display: grid;
  gap: 18px;
}

.content-header,
.pdf-viewer-panel,
.toolbar,
.page-nav-panel {
  padding: 24px;
}

.pdf-viewer-toolbar {
  display: flex;
  justify-content: space-between;
  gap: 18px;
  align-items: center;
  margin-bottom: 18px;
}

.pdf-viewer-toolbar h2 {
  margin: 0;
}

.pdf-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.action-link {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 42px;
  padding: 0 16px;
  border-radius: 999px;
  border: 1px solid var(--line);
  background: var(--surface-strong);
  color: var(--accent);
}

.action-link:hover {
  border-color: var(--accent);
  background: var(--accent-soft);
}

.pdf-frame-shell {
  border: 1px solid var(--line);
  border-radius: 18px;
  overflow: hidden;
  background: #d8c5aa;
}

.pdf-frame {
  display: block;
  width: 100%;
  height: 78vh;
  min-height: 680px;
  border: 0;
  background: #fff;
}

.toolbar input {
  width: 100%;
  margin-top: 10px;
  padding: 14px 16px;
  border-radius: 14px;
  border: 1px solid var(--line);
  background: var(--surface-strong);
  font: inherit;
}

.page-nav-panel h2 {
  margin: 0 0 14px;
}

.page-nav {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.page-jump {
  border: 1px solid var(--line);
  background: var(--surface-strong);
  color: var(--muted);
  padding: 10px 14px;
  border-radius: 999px;
  cursor: pointer;
}

.document-root {
  display: grid;
  gap: 18px;
}

.page-card {
  padding: 24px;
}

.page-card[hidden] {
  display: none;
}

.page-card h3 {
  margin: 0 0 18px;
  font-size: 1.35rem;
}

.page-card pre {
  margin: 0;
  white-space: pre-wrap;
  word-break: break-word;
  line-height: 1.72;
  font-family: inherit;
  font-size: 1rem;
}

.empty-state {
  padding: 24px;
  border-radius: var(--radius);
  background: rgba(255, 250, 242, 0.8);
  border: 1px dashed var(--line);
  color: var(--muted);
}

mark {
  background: #f4d58d;
  color: inherit;
  padding: 0 0.1em;
}

@media (max-width: 960px) {
  .page-shell {
    grid-template-columns: 1fr;
  }

  .sidebar {
    position: static;
  }

  .pdf-viewer-toolbar {
    align-items: flex-start;
    flex-direction: column;
  }

  .pdf-frame {
    height: 68vh;
    min-height: 520px;
  }
}
"""


def build_app_js() -> str:
    return """(function () {
  const data = window.PAGE_DATA;
  if (!data) return;

  const root = document.getElementById("documentRoot");
  const pageNav = document.getElementById("pageNav");
  const searchBox = document.getElementById("searchBox");

  const cards = [];
  const navButtons = [];

  function escapeHtml(text) {
    return text
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");
  }

  function escapeRegExp(text) {
    return text.replace(/[.*+?^${}()|[\\]\\\\]/g, "\\\\$&");
  }

  function renderText(text, query) {
    const safe = escapeHtml(text);
    if (!query) return safe;

    const pattern = new RegExp("(" + escapeRegExp(query) + ")", "gi");
    return safe.replace(pattern, "<mark>$1</mark>");
  }

  data.pages.forEach(function (page) {
    const card = document.createElement("article");
    card.className = "page-card";
    card.id = "page-" + page.number;
    card.dataset.text = page.text.toLowerCase();
    card.innerHTML = [
      "<p class=\\"eyebrow\\">Document page</p>",
      "<h3>Page " + page.number + "</h3>",
      "<pre>" + renderText(page.text, "") + "</pre>"
    ].join("");
    root.appendChild(card);
    cards.push(card);

    const button = document.createElement("button");
    button.className = "page-jump";
    button.type = "button";
    button.textContent = "Page " + page.number;
    button.addEventListener("click", function () {
      document.getElementById("page-" + page.number).scrollIntoView({ behavior: "smooth", block: "start" });
    });
    pageNav.appendChild(button);
    navButtons.push(button);
  });

  function applyFilter(query) {
    let visibleCount = 0;
    cards.forEach(function (card, index) {
      const matches = !query || card.dataset.text.includes(query.toLowerCase());
      card.hidden = !matches;
      if (matches) {
        visibleCount += 1;
        const pre = card.querySelector("pre");
        const page = data.pages[index];
        pre.innerHTML = renderText(page.text, query);
      }
      navButtons[index].classList.toggle("page-jump--active", matches && !!query);
    });

    let empty = document.getElementById("emptyState");
    if (!visibleCount) {
      if (!empty) {
        empty = document.createElement("div");
        empty.id = "emptyState";
        empty.className = "empty-state";
        empty.textContent = "No matching text found in this document.";
        root.appendChild(empty);
      }
    } else if (empty) {
      empty.remove();
    }
  }

  searchBox.addEventListener("input", function (event) {
    applyFilter(event.target.value.trim());
  });
})();"""


def main() -> None:
    assets_dir = ROOT / "assets"
    data_dir = ROOT / "data"
    pages_dir = ROOT / "pages"
    pdfs_dir = ROOT / "pdfs"

    assets_dir.mkdir(exist_ok=True)
    data_dir.mkdir(exist_ok=True)
    pages_dir.mkdir(exist_ok=True)
    pdfs_dir.mkdir(exist_ok=True)

    built_docs = []

    for doc in DOCS:
        reader = PdfReader(str(doc["source"]))
        pages = []
        for index, page in enumerate(reader.pages, start=1):
            text = normalize_text(page.extract_text() or "")
            pages.append({"number": index, "text": text})

        full_text = "\n\n".join(page["text"] for page in pages)
        built_docs.append(
            {
                **doc,
                "page_count": len(pages),
                "char_count": len(full_text),
                "pages": pages,
            }
        )

    (assets_dir / "styles.css").write_text(build_styles(), encoding="utf-8")
    (assets_dir / "app.js").write_text(build_app_js(), encoding="utf-8")
    (ROOT / "index.html").write_text(build_index(built_docs), encoding="utf-8")

    for doc in built_docs:
        page_html = build_page(doc, built_docs)
        (pages_dir / f"{doc['slug']}.html").write_text(page_html, encoding="utf-8")
        (pdfs_dir / f"{doc['slug']}.pdf").write_bytes(doc["source"].read_bytes())
        js_payload = "window.PAGE_DATA = " + js_dump(
            {
                "slug": doc["slug"],
                "title": doc["title"],
                "subtitle": doc["subtitle"],
                "pages": doc["pages"],
            }
        ) + ";"
        (data_dir / f"{doc['slug']}.js").write_text(js_payload, encoding="utf-8")


if __name__ == "__main__":
    main()
