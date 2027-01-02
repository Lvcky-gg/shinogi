# Browser checks

```
python3 tools/test/run.py              # sweep, links, behaviour, home, load, rank, axe  (about 2 minutes)
python3 tools/test/run.py links axe    # just these
python3 tools/test/run.py offline      # the service worker and photo cache (starts a local server)
```

Needs Chromium or Chrome on the PATH. Suites run side by side, up to eight browsers at once, and `sweep`, `links` and `axe` are split over several. Chrome will not open
a window narrower than 500px, so phone widths run in a frame of the real width. Each suite in `suites/` runs inside the app's own script, opens cards and
views, and reports back through the page title. The data files are served from memory, so no server is needed
(except for `offline`). It exits with 1 if anything fails, and prints what.

| suite | checks |
|---|---|
| split | every smith, school, comparison and named sword reads the same from the small files in `data/st/` as from `data/stories.json`; no page or card loads the big file; it steps in when a small one fails |
| sweep | every smith, school, feature, province, story, sword, fitting, smith comparison and cited school pair render without `undefined`, `NaN`, `[object` or `null`, with no page errors and no duplicate ids |
| links | every link inside every card (smith, school, feature, province, sword, fitting, citation, in-text) points at something that exists |
| home | the front page opens with no hash, from the brand and with H; counts fill in; the tradition picker redraws the blade, takes arrow keys and loads into Kantei with undo; the welcome-back line; its links and the section cards point at real things |
| behaviour | the Kantei print (leading smith, school, sources), links inside cards, Back, the trail, school stepping, the photo viewer, Esc, search, stars and notes, weak spots, Anki export, the year lookup, the blank worksheet, lineage zoom and path finder, the province map, today's blade, the school quiz, the fittings filter, opened marks |
| load | loading any smith or school into Kantei leads with that smith or school, using only its recorded points and no contradictory picks; the lead survives undo, a shared link and a saved session and lapses when a pick changes; every study preset leads with the smith or school it is named after |
| print | real PDFs: every section prints its content (none blank), the blank worksheet is one page, and every essay and story note on four long cards can be read on paper |
| rank | the kantei engine ranks each smith with their own points in its top five at least 85% of the time |
| axe | axe-core accessibility on every view and several cards, at 1300px and 390px |
| offline | photos are cached by the service worker and load with every outside host blocked |

`axe` downloads axe-core 4.10.2 (MPL-2.0) once into `.cache/`. Built pages go to `.out/`. Both are ignored by git.
Also run `python3 tools/check_data.py` for the data files themselves.
