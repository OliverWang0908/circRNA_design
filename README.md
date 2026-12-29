# circRNA Knowledgebase

A bilingual, static knowledgebase for exploring circular RNA databases and the computed sequence summaries in this project.

The site is built with plain HTML, CSS, JavaScript, and a generated JSON file. It does not require an account or external runtime dependencies. Serve the directory over HTTP for local preview:

```sh
python3 -m http.server 8000 --directory knowledgebase
```

`assets/data.json` is derived from the project's database EDA result summaries; it does not include raw sequence files. Data are source-specific and must not be treated as directly comparable without harmonization. See the site’s methodology section for scope and limitations.

To regenerate the public summary from the local EDA output:

```sh
python3 knowledgebase/scripts/build_data.py --results database_eda/results
```

The generated file includes database-level summaries only. TransCirc is intentionally excluded. The only BSJ intersections currently calculated are circAtlas versus FL-circAS for human and mouse; these are not full-length isoform intersections.
