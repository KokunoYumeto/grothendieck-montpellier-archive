# How the run worked: P79_07_79_157

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_07_79_157

Page: cote 79, scan 157. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:54 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=31
2026-12-02 08:12:53 UTC  CROP  P01 P01_c01.jpg scan_box=702,48,892,140 size=700x339
2026-12-02 08:12:53 UTC  CROP  P02 P02_c01.jpg scan_box=1337,153,1528,234 size=700x297
2026-12-02 08:12:53 UTC  CROP  P02 P02_c02.jpg scan_box=795,300,1274,438 size=700x202
2026-12-02 08:12:53 UTC  CROP  P09 P09_c01.jpg scan_box=633,707,707,798 size=569x700
2026-12-02 08:12:54 UTC  CROP  P11 P11_c01.jpg scan_box=825,820,1318,922 size=700x145
2026-12-02 08:12:54 UTC  CROP  P12 P12_c01.jpg scan_box=450,928,686,1044 size=700x344
2026-12-02 08:12:54 UTC  CROP  P13 P13_c01.jpg scan_box=718,893,940,971 size=700x246
2026-12-02 08:12:54 UTC  CROP  P13 P13_c02.jpg scan_box=1100,888,1396,955 size=700x158
2026-12-02 08:12:54 UTC  CROP  P15 P15_c01.jpg scan_box=292,1025,443,1146 size=700x561
2026-12-02 08:12:54 UTC  CROP  P15 P15_c02.jpg scan_box=562,1022,893,1136 size=700x241
2026-12-02 08:12:54 UTC  CROP  P18 P18_c01.jpg scan_box=310,1245,410,1324 size=700x553
2026-12-02 08:12:55 UTC  CROP  P19 P19_c01.jpg scan_box=1199,1162,1261,1255 size=467x700
2026-12-02 08:12:55 UTC  CROP  P20 P20_c01.jpg scan_box=304,1341,380,1416 size=700x691
2026-12-02 08:12:55 UTC  CROP  P22 P22_c01.jpg scan_box=607,1578,936,1700 size=700x260
2026-12-02 08:12:55 UTC  CROP  P25 P25_c01.jpg scan_box=902,2010,970,2082 size=661x700
2026-12-02 08:12:55 UTC  CROP  P26 P26_c01.jpg scan_box=1202,1968,1470,2070 size=700x266
2026-12-02 08:12:55 UTC  CROP  P29 P29_c01.jpg scan_box=1064,2170,1469,2238 size=700x118
2026-12-02 08:12:55 UTC  CROP  P30 P30_c01.jpg scan_box=317,2249,581,2338 size=700x236
2026-12-02 08:12:56 UTC  CROP  P31 P31_c01.jpg scan_box=1444,2193,1581,2280 size=700x445
2026-12-02 08:14:32 UTC  READINGS  places=16 letters=32 seen_sha256=7bb564ae9d06c4cb7eb1ce6dcb9be52728dc06ca5fc6b0aeba18c191d514a740
2026-12-02 08:18:37 UTC  APPLY  places=16 changed=6 page_sha256=ff4a01fb63b2ffb598e41bc73d6494f3c6cf10f3b17b00987b319f8f52314fe0 answers_sha256=a7075ca22d1ccf20b418d65fb1567ab82b0768a3a2bb6617d0cbe0f397981579 unknown_commands=0
2026-12-02 08:18:37 UTC  DONE  all conditions hold
2026-12-02 08:28:32 UTC  APPLY  places=16 changed=6 page_sha256=ff4a01fb63b2ffb598e41bc73d6494f3c6cf10f3b17b00987b319f8f52314fe0 answers_sha256=8dffd64840505492180f4981c3cd1fe85c3ed15c7626c99e6c50f6d0c4d7dbd3 unknown_commands=0
2026-12-02 08:28:32 UTC  DONE  all conditions hold
2026-12-02 08:32:35 UTC  DONE  all conditions hold
2026-12-02 08:32:37 UTC  DONE  all conditions hold
```
