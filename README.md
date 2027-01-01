# Shinogi — Nihonto Atlas 鎬

A dark, single-page study app for Japanese swords (nihontō), at **[shinogi.art](https://shinogi.art)**.

- **Home** (`#home`, or no hash): what kantei is, the eight sections, the five things to look at, the five traditions with a blade that redraws for each (and loads into Kantei), and the limits of the sources. The **Shinogi** wordmark and `H` go back to it.

- **Kantei**:
  - **Guided** asks nine plain questions, one at a time, each answered with a small drawing. At the end it keeps narrowing with one yes/no question at a time. **Full list** has every feature and measurement. Both share the same picks.
  - Enter measurements (nagasa, sori, motohaba, sakihaba, kasane) and pick what you see in the sugata, jigane, hamon, bōshi, nakago and mei.
  - The features come one part of the blade at a time (shape, steel, hamon, bōshi, tang, mei), or all at once, with a few words of plain English beside each Japanese term (Hide English turns it off).
  - An animated blade redraws to match.
  - A kantei sheet reasons through period, tradition and school, and ranks 845 smiths across 79 schools.
- **Kata** (practice): one exercise at a time, in four tabs.
  - Name the smith: nyūsatsu-style voting, graded atari / dōzen. Type the name, or choose from four. Narrow it to one tradition or period; blades you miss come back for review.
  - Today’s blade, five quizzes (photos, look-alikes, schools, features, signatures), and spaced-repetition review.
- **Smiths & schools**: full school write-ups, smith notes, and dealer and auction search links.
- **Lineage**:
  - A teacher–student tree centred on any smith.
  - A timeline map of family lines and stylistic influences.
- **Market ledger and library tracker**: kept in your browser (localStorage); back up and restore them from Reference → Your data.
- **Printing**: Every section prints as it reads on screen, in light colours and without its controls. Print on the Kantei toolbar adds the leading smith's full story, their school's write-up and story, every source with its address, and further reading. Every card (smith, school, comparison, feature, named sword, province, fittings) has a Print button, and the browser's own Print prints the open card. Every print opens with a paper oshigata of the blade in question; the blank worksheet gets an outline to sketch on.
- **Links**: `#smith/<id>` and `#school/<id>` open a smith or school directly. **Share** on the Kantei toolbar copies a link that reopens your picks and measurements.
- **Keys**: `/` search, `1`–`8` sections, `H` home, `N` next Kata blade or question, `?` the full list.
- **Display settings** (the Aa button): dark or light theme (follows the device until you choose), text size, a quiet page (less clutter, no streaks, animations kept), easier reading, high contrast, reduced motion, scroll bars, and single-key shortcuts on or off. Text also follows the browser's own size setting, and the device's contrast and motion settings are respected.
- **A–Z lists** of schools and smiths come in pages, with a row of letters to jump by.
- **On phones** the sections sit in a menu at the bottom of the screen, long lists fold, photos on a card swipe, and a card closes with a pull down on its header.
- **Reference**, in seven topics (`#reference/blade`, `glossary`, `periods`, `mei`, `places`, `papers`, `more`): periods, the Gokaden, a nengō converter, a mei reader, provinces, papers, care, a glossary, and study resources, including [Grey Doffin](https://japaneseswordbooksandtsuba.com).

Plain HTML. No build step. `index.html` loads `data/*.json`.

Run it locally with `python3 -m http.server` and open http://localhost:8000. Opening the file directly will not load the data.

`data/stories.json` is the master for the stories. The page loads it in small pieces from `data/st/`, so after changing it run `python3 tools/split_stories.py`, and never edit `data/st/` by hand.

After editing anything in `data/`, run `python3 tools/check_data.py`. It catches unknown schools, periods and feature codes, broken lineage links and duplicates. The `tools/add_*.py` scripts record where each batch of data came from.

> The smith, school and lineage data was compiled from general knowledge. Many attributions are traditional and debated. Check them against Fujishiro, Sesko, the Jūyō Zufu and NBTHK papers before relying on them.
