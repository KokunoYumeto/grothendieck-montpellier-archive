# How the run worked: Q84_20_84_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_20_84_107

Page: cote 84, scan 107. Written by tools/done.py from out/progress.log, 2026-12-02 11:57:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:23:40 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=19
2026-12-02 11:24:45 UTC  CROP  P01 P01_c01.jpg scan_box=699,35,927,133 size=700x301
2026-12-02 11:24:45 UTC  CROP  P02 P02_c01.jpg scan_box=1004,28,1295,247 size=700x527
2026-12-02 11:24:45 UTC  CROP  P03 P03_c01.jpg scan_box=355,171,589,281 size=700x329
2026-12-02 11:24:45 UTC  CROP  P04 P04_c01.jpg scan_box=655,274,805,447 size=607x700
2026-12-02 11:24:45 UTC  CROP  P05 P05_c01.jpg scan_box=373,443,483,534 size=700x579
2026-12-02 11:24:46 UTC  CROP  P08 P08_c01.jpg scan_box=1212,826,1424,910 size=700x277
2026-12-02 11:24:46 UTC  CROP  P11 P11_c01.jpg scan_box=934,920,1401,1005 size=700x127
2026-12-02 11:24:46 UTC  CROP  P12 P12_c01.jpg scan_box=1224,973,1303,1078 size=527x700
2026-12-02 11:24:46 UTC  CROP  P13 P13_c01.jpg scan_box=420,1392,651,1512 size=700x364
2026-12-02 11:24:46 UTC  CROP  P14 P14_c01.jpg scan_box=1041,1478,1311,1562 size=700x218
2026-12-02 11:24:47 UTC  CROP  P15 P15_c01.jpg scan_box=501,1779,932,1917 size=700x224
2026-12-02 11:24:47 UTC  CROP  P16 P16_c01.jpg scan_box=296,2015,867,2135 size=700x147
2026-12-02 11:24:47 UTC  CROP  P17 P17_c01.jpg scan_box=644,2165,883,2242 size=700x226
2026-12-02 11:24:47 UTC  CROP  P18 P18_c01.jpg scan_box=968,2139,1052,2220 size=700x675
2026-12-02 11:24:47 UTC  CROP  P19 P19_c01.jpg scan_box=1125,2228,1388,2345 size=700x311
2026-12-02 11:24:48 UTC  CROP  P19 P19_c02.jpg scan_box=723,2235,984,2319 size=700x225
2026-12-02 11:26:05 UTC  READINGS  places=15 letters=30 seen_sha256=d5b761bc1bcd74b2aee99dbbc7d2cdbed119199d9fc7efdb9d8535ac71ff77e0
2026-12-02 11:26:50 UTC  CROP  P11 P11_c02.jpg scan_box=1056,926,1304,998 size=700x203
2026-12-02 11:26:50 UTC  CROP  P19 P19_c03.jpg scan_box=606,2241,727,2344 size=700x596
2026-12-02 11:28:30 UTC  APPLY  places=15 changed=6 page_sha256=61ceea593fd0f84cfeafe5d1a4b90e410fd2188cd86e48201658dc2d2a8befeb answers_sha256=67b7cd8aa9a9302139b20eb05ff3126fd1c1cd848a208cfd12eb25a1e2482ba5 unknown_commands=0
2026-12-02 11:28:30 UTC  DONE  all conditions hold
2026-12-02 11:56:18 UTC  APPLY  places=15 changed=6 page_sha256=61ceea593fd0f84cfeafe5d1a4b90e410fd2188cd86e48201658dc2d2a8befeb answers_sha256=a2525d90c826264d08e2471eb4287b81cd87e14a425a7f0e9386c5ba53f92e39 unknown_commands=0
2026-12-02 11:56:19 UTC  DONE  all conditions hold
2026-12-02 11:57:12 UTC  DONE  all conditions hold
```
