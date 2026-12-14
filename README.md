# Shinogi — Nihonto Atlas 鎬

A dark, single-page study app for Japanese swords (nihontō), at **[shinogi.art](https://shinogi.art)**.

- **Home** (`#home`, or no hash): what kantei is, the five things to look at, the five traditions with a blade that redraws for each (and loads into Kantei), the eight sections, where to start, and where the information comes from. The **Shinogi** wordmark and `H` go back to it.

- **Kantei**:
  - Enter measurements (nagasa, sori, motohaba, sakihaba, kasane) and pick what you see in the sugata, jigane, hamon, bōshi, nakago and mei.
  - An animated blade redraws to match.
  - A kantei sheet reasons through period, tradition and school, and ranks 610 smiths across 78 schools.
- **Practice**: nyūsatsu-style guessing, graded atari / dōzen. Narrow it to one tradition or period; blades you miss come back for review.
- **Smiths & schools**: full school write-ups, smith notes, and dealer and auction search links.
- **Lineage**:
  - A teacher–student tree centred on any smith.
  - A timeline map of family lines and stylistic influences.
- **Market ledger and library tracker**: kept in your browser (localStorage); back up and restore them from Reference → Your data.
- **Printing**: Print on the Kantei toolbar adds the leading smith's full story, their school's write-up and story, every source with its address, and further reading. Smith and school cards have their own Print button for the same pack.
- **Links**: `#smith/<id>` and `#school/<id>` open a smith or school directly. **Share** on the Kantei toolbar copies a link that reopens your picks and measurements.
- **Keys**: `/` search, `1`–`8` sections, `H` home, `N` next practice blade, `?` the full list.
- **Reference**: periods, the Gokaden, a nengō converter, a mei reader, provinces, papers, care, a glossary, and study resources, including [Grey Doffin](https://japaneseswordbooksandtsuba.com).

Plain HTML. No build step. `index.html` loads `data/*.json`.

Run it locally with `python3 -m http.server` and open http://localhost:8000. Opening the file directly will not load the data.

After editing anything in `data/`, run `python3 tools/check_data.py`. It catches unknown schools, periods and feature codes, broken lineage links and duplicates. The `tools/add_*.py` scripts record where each batch of data came from.

> The smith, school and lineage data was compiled from general knowledge. Many attributions are traditional and debated. Check them against Fujishiro, Sesko, the Jūyō Zufu and NBTHK papers before relying on them.
