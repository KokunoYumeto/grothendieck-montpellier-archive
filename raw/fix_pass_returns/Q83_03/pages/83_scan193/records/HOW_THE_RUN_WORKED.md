# How the run worked: Q83_03_83_193

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_03_83_193

Page: cote 83, scan 193. Written by tools/done.py from out/progress.log, 2026-12-02 19:36:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:31:14 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=13
2026-12-02 19:32:18 UTC  CROP  P02 P02_c01.jpg scan_box=353,506,615,624 size=700x315
2026-12-02 19:32:18 UTC  CROP  P02 P02_c02.jpg scan_box=1063,474,1537,580 size=700x157
2026-12-02 19:32:19 UTC  CROP  P03 P03_c01.jpg scan_box=1367,816,1638,956 size=700x362 on=page.jpg
2026-12-02 19:32:20 UTC  CROP  P04 P04_c01.jpg scan_box=277,1148,495,1277 size=700x414
2026-12-02 19:32:20 UTC  CROP  P05 P05_c01.jpg scan_box=345,1258,832,1360 size=700x147
2026-12-02 19:32:21 UTC  CROP  P05 P05_c02.jpg scan_box=1052,1125,1582,1326 size=700x265
2026-12-02 19:32:22 UTC  CROP  P09 P09_c01.jpg scan_box=287,1681,764,1791 size=700x161
2026-12-02 19:32:22 UTC  CROP  P10 P10_c01.jpg scan_box=1010,1647,1618,1758 size=700x128
2026-12-02 19:32:23 UTC  CROP  P12 P12_c01.jpg scan_box=1344,2039,1467,2103 size=700x364
2026-12-02 19:32:24 UTC  CROP  P13 P13_c01.jpg scan_box=469,2144,821,2342 size=700x394
2026-12-02 19:32:25 UTC  CROP  P13 P13_c02.jpg scan_box=1138,2114,1680,2236 size=700x158
2026-12-02 19:32:25 UTC  CROP  P13 P13_c03.jpg scan_box=831,2204,1405,2341 size=700x167
2026-12-02 19:33:58 UTC  READINGS  places=8 letters=14 seen_sha256=05f60b8cb840b6e2f820396b347379aa55383a365ed676383fd1a607fc755201
2026-12-02 19:36:27 UTC  APPLY  places=8 changed=4 page_sha256=513c92c63e8c83772986b3b3f60b0d85c2eab25b461cff98a7fbac246dd3b7b4 answers_sha256=abf75a171255664338f567a917af54534c579071903cfbc633f55c0a78e32bd2 unknown_commands=0
2026-12-02 19:36:27 UTC  DONE  all conditions hold
```
