# Meme Analysis Lenses — Plug and Play Feudalism

A browsable, searchable library of 30 analytical lenses for interpreting memes.

## Files

- **`index.html`** — the website. Double-click to open in any browser. No server needed.
- **`lenses.json`** — the source of truth. All lens data lives here. Edit this to add, change, or remove lenses. This is the file that will eventually seed the Supabase database.
- **`README.md`** — this file.

## How it works

The HTML page has the contents of `lenses.json` embedded inside a `<script type="application/json">` block. When you open the page, it parses that block and renders the archive.

If you edit `lenses.json` and want the page to reflect your changes without re-embedding, click **Load lenses.json** in the top right of the page and pick the file. The page will reload the data in place (only for that session).

For a permanent update (so anyone opening the file sees the new data), re-embed:

```bash
python3 -c "
import json
with open('lenses.json') as f: data = f.read()
with open('index.html') as f: html = f.read()
# Replace the contents of the lenses-data script tag
import re
html = re.sub(
    r'(<script type=\"application/json\" id=\"lenses-data\">)[\s\S]*?(</script>)',
    lambda m: m.group(1) + '\n' + data + '\n' + m.group(2),
    html
)
with open('index.html','w') as f: f.write(html)
print('Re-embedded.')
"
```

## The JSON schema

```jsonc
{
  "schema_version": "1.0",
  "project": "...",
  "description": "...",
  "categories": [
    { "id": "power-politics", "label": "Power & Politics" }
    // ...
  ],
  "lenses": [
    {
      "id": "geopolitical",                // slug, stable identifier
      "number": 1,                          // display order
      "name": "Geopolitical Lens",
      "categories": ["power-politics"],     // tags from categories[]
      "focus": "...",                       // one-line summary
      "foundational_texts": [
        {
          "title": "Imagined Communities",
          "author": "Benedict Anderson",
          "why_it_matters": "Nations as constructed narratives.",
          "description": {
            "summary": "...lead paragraph...",
            "key_facts": ["Author: ...", "First published: ..."],   // optional
            "sections": [
              { "heading": "Concept and argument", "body": "..." }, // heading optional
              { "body": "..." }
            ]
          },
          "sources": [
            { "label": "Wikipedia — Imagined Communities", "url": "https://en.wikipedia.org/wiki/Imagined_Communities", "type": "wikipedia" },
            { "label": "Wikipedia — Benedict Anderson", "url": "https://en.wikipedia.org/wiki/Benedict_Anderson", "type": "wikipedia_author" }
          ]
        }
      ],
      "application_to_memes": "...",        // nullable
      "installation_aesthetic": "...",      // nullable; appears in detail view as a stamp
      "related_lens_ids": ["postcolonial", "diaspora"]  // ids of related lenses
    }
  ]
}
```

The `description.sections[]` are JSON-friendly paragraphs that downstream prompt
generation can feed into Claude in chunks (summary alone for quick framing;
sections for deeper context). `key_facts` is good for one-shot prompts that want
a structured header. `sources` carries provenance — useful both for the website
(link-out) and for citing in any AI-generated outputs you build later.

## Supabase migration path

When you move this to Supabase, the JSON normalises cleanly into these tables:

| Table | Source field |
|---|---|
| `categories` | top-level `categories[]` |
| `lenses` | each lens (without nested arrays) |
| `lens_categories` (join) | each `lens.categories[]` |
| `texts` | each `foundational_texts[]` — dedup on `title + author` if you want a global text index. Carries `description` (JSONB) which holds `summary`, `key_facts[]`, `sections[]`. |
| `lens_texts` (join) | links lens → text, carries `why_it_matters` (it's contextual to the lens) |
| `lens_relations` (join) | each `lens.related_lens_ids[]` |
| `text_sources` | one row per source link: `text_id`, `label`, `url`, `type` (`wikipedia` / `wikipedia_author` / `publisher` / `archive` / `journal`) |

`why_it_matters` is stored on the join row, not the text row, because the same text (e.g. *The Stack* — appears in both Technofeudal and Infrastructure) is justified differently in each lens. `description` and `sources`, by contrast, belong to the text itself.

## What's searchable in the UI

- **Full-text search** across lens name, focus, application notes, installation aesthetic, and every text title/author/why-it-matters string.
- **Category chips** (multi-select, click to toggle).
- **Author dropdown** filters to lenses that include at least one text by that author.
- **Related lenses** appear at the bottom of each detail view as clickable pills.

URL hashes work — every lens detail view has a stable URL like `index.html#technofeudal` you can share.

## Hosting later

Drop the folder onto GitHub Pages, Netlify Drop, or any static host. Both files (`index.html` and `lenses.json`) ship together; the page works either way (embedded data is the default; `lenses.json` is the source of truth for migration).
