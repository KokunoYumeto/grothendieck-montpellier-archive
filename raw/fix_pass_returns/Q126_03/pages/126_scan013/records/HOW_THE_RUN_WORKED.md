# How the run worked: Q126_03_126_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_03_126_013

Page: cote 126, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:48 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=10
2026-12-02 11:40:45 UTC  CROP  P01 P01_c01.jpg scan_box=685,850,830,939 size=700x430 on=G02
2026-12-02 11:40:45 UTC  CROP  P02 P02_c01.jpg scan_box=436,1207,609,1300 size=700x376 on=page.jpg
2026-12-02 11:40:45 UTC  CROP  P03 P03_c01.jpg scan_box=429,1291,1077,1499 size=700x225 on=page.jpg
2026-12-02 11:40:46 UTC  CROP  P05 P05_c01.jpg scan_box=651,1495,1085,1591 size=700x155 on=page.jpg
2026-12-02 11:40:46 UTC  CROP  P05 P05_c02.jpg scan_box=1065,1487,1295,1583 size=700x292 on=page.jpg
2026-12-02 11:40:46 UTC  CROP  P06 P06_c01.jpg scan_box=391,149,682,238 size=700x214 on=G01
2026-12-02 11:40:46 UTC  CROP  P07 P07_c01.jpg scan_box=1154,148,1237,214 size=700x557 on=G01
2026-12-02 11:40:46 UTC  CROP  P08 P08_c01.jpg scan_box=1042,219,1581,303 size=700x109 on=G01
2026-12-02 11:40:46 UTC  CROP  P09 P09_c01.jpg scan_box=963,540,1228,608 size=700x180 on=G02
2026-12-02 11:40:47 UTC  CROP  P10 P10_c01.jpg scan_box=395,1851,1059,2023 size=700x181
2026-12-02 11:40:47 UTC  CROP  X01 X01_c01.jpg scan_box=1400,169,1481,209 size=700x346 on=G01
2026-12-02 11:41:38 UTC  READINGS  places=8 letters=15 seen_sha256=d3ed90192cd6f03272bb6292f1cd1f3858e94df0f213ebaf01916851732d182d
2026-12-02 11:43:42 UTC  APPLY  places=8 changed=7 page_sha256=3ab2c4cc1d119fba7d13a1cb62cb8bb73eeb9ada7d2d6f58548cffcbd05d8382 answers_sha256=67d54339cb12609a76e8680b474a876857e681d82f97339dc477437fb24ad600 unknown_commands=0
2026-12-02 11:43:42 UTC  DONE  all conditions hold
2026-12-02 12:01:53 UTC  DONE  all conditions hold
```
