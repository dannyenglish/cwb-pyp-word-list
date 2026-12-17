# Wordlist

A static, zero-build vocabulary site:

| Series | Structure |
| --- | --- |
| **Cambridge** | Starters · Movers · Flyers · KET · PET · FCE · IELTS Vocabulary (supplemental) |
| **Team Together** | Books 1–5, each with 9 numbered units; starters and supplements labeled separately |
| **Crest Science** | Grade 1 Star Awards · Grade 2 Star Awards Plus · Grade 3 Super Star Award · Grade 4 Super Star Awards Plus · Grade 5 Discovery Award |
| **ESL** | Grade 1–5 × Semester 1–2, each split into units (keeps 核心话题 / 句型 / 语法 per unit) |

Features: full-site search, per-list filtering, flashcard review, CSV export, print-friendly layout, and light pastel colors.

Everything is plain HTML/CSS/JS with JSON data files — no npm, no build step, perfect for GitHub Pages.

---

## 1. Preview locally

```bash
cd wordlist-site
python3 -m http.server 8000
# open http://localhost:8000
```

> Don't open `index.html` by double-clicking — browsers block `fetch()` on `file://`.

## 2. Publish on GitHub Pages

```bash
# from inside the wordlist-site folder
git init
git add .
git commit -m "Initial wordlist site"
git branch -M main
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```

Then on GitHub: **Settings → Pages → Build and deployment**
- Source: **Deploy from a branch**
- Branch: **main** / folder: **/ (root)**
- Save. The site goes live at `https://<your-username>.github.io/<repo-name>/` in about a minute.

The included `.nojekyll` file stops GitHub from running Jekyll over the folder — keep it.

**Want a root site** (`https://<your-username>.github.io/`)? Name the repo exactly `<your-username>.github.io` and push the same files.

**Custom domain**: Settings → Pages → Custom domain, then add a `CNAME` file containing your domain (e.g. `words.yourschool.com`) and point a CNAME DNS record at `<your-username>.github.io`. Tick *Enforce HTTPS* once the certificate is issued.

## 3. Adding words

### Option A — Word Studio (easiest)

1. Open `studio.html` on the site.
2. Pick the list, paste words one per line:

   ```
   apple | n. | 苹果 | I eat an apple every day.
   butterfly | n. | 蝴蝶
   harvest
   ```

   Fields are `word | part of speech | Chinese | example` — only the word is required.
   Separate with `|`, `｜` or a tab (paste straight from Excel/Sheets works).
3. Choose *append* or *replace*, optionally type a new group/unit name.
4. Click **导出 JSON**, then overwrite the matching file in `data/` and commit.

While you work, edits are cached in your browser so you can preview them on `index.html` immediately.

### Option B — edit the JSON directly

`data/` layout:

```
data/
├── manifest.json              ← sections + list of collections (this drives the sidebar)
├── cambridge/
│   ├── starters.json  movers.json  flyers.json  ket.json  pet.json  fce.json  ielts.json
├── team-together/
│   ├── book-1.json … book-5.json
├── crest-science/
│   ├── grade-1.json … grade-5.json
└── esl/
    └── esl-g1-s1.json … esl-g5-s2.json
```

Every list file has the same shape:

```json
{
  "id": "starters",
  "title": "Starters",
  "subtitle": "Pre A1 · Cambridge English Qualifications",
  "groups": [
    {
      "id": "animals",
      "title": "Animals",
      "words": [
        { "en": "cat", "pos": "n.", "zh": "猫", "ex": "I have a cat." }
      ]
    }
  ]
}
```

Add a group, add words, commit. `id` must be unique inside the file (it becomes the anchor used by the jump chips).

A group can also carry unit-level teaching notes — the site renders them above the word list, and they survive edits made in Word Studio:

```json
{
  "id": "unit-1",
  "title": "Unit 1 · Where were you born?",
  "note": "询问与回答出生地、居住地；世界地理常识",
  "patterns": ["Where were you born?", "I was born in …"],
  "grammar": "一般过去时（was/were, moved, visited）",
  "words": [{ "en": "a seaside city", "pos": "", "zh": "", "ex": "" }]
}
```

When a list has no `pos` / `zh` / `ex` anywhere (like the ESL lists), the site automatically renders the words as a compact multi-column list instead of a table — so it still looks right.

**Nested sections.** Cambridge / Team Together / Crest Science list their collections directly under `collections`. ESL needs an extra level (Grade → Semester), so its manifest entry uses `groups` instead:

```json
{
  "id": "esl",
  "title": "ESL",
  "groups": [
    { "title": "Grade 1", "collections": [ { "id": "esl-g1-s1", "title": "Grade 1 · Semester 1", "short": "Semester 1", "file": "data/esl/esl-g1-s1.json", "count": 116 } ] }
  ]
}
```

`short` is what the sidebar shows under the grade heading. Both shapes can coexist; add a grade by copying a `groups` entry.

### Option C — regenerate from the seed script

`tools/seed_data.py` holds Cambridge / Team Together / Crest Science and rewrites the whole `data/` tree. The ESL lists live next to it in `tools/esl_data.py` and are pulled in by the same command:

```bash
python3 tools/seed_data.py
```

Useful if you'd rather keep one big source of truth (or want to bulk-import a CSV — drop your parser in there).

## 4. Keyboard shortcuts

| Key | Action |
| --- | --- |
| `/` | focus search |
| `Enter` in search | search every list |
| `Esc` | clear focus from the search field |

## 5. About the content

Cambridge lists are organised against the published Cambridge English vocabulary ranges (Starters / Movers / Flyers / A2 Key / B1 Preliminary / B2 First). KET, PET and FCE here are starter sets — the official lists are much longer, so extend them from your own teaching material.

Team Together and Crest Science are copyrighted coursebooks. This site contains vocabulary data, not full coursebook pages; verify you have permission before publishing source-derived material.

Team Together unit names and ordering follow the nine numbered units in each supplied Pupil's Book. Starter, language booster, festival, and cross-curricular vocabulary is kept in separately labeled groups.

The ESL section is built from `ESL知识清单.docx` — Grade 1–5, Semester 1–2, 66 units, 581 entries. Each unit keeps its 核心话题 / 句型 / 语法 as unit metadata. Words are English-only (the source has no Chinese), so the 中文 column is hidden for those lists; add translations in Word Studio if you want them shown. Obvious typos in the source were corrected (`giraff`→`giraffe`, `solder`→`soldier`, `flish`→`fish`, `walk head`→`walk ahead`).

The IELTS collection contains 2,048 unique headwords: core B2 vocabulary from the site's FCE list plus an independently curated academic and topic set. It does not reproduce the supplied IELTS PDFs.

Placeholder names for Crest Science follow the ones you gave (Star Awards → Discovery Award). Rename freely in `data/manifest.json` and the grade JSON files.
