# How the run worked: Q122_01_122_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q122_01_122_011

Page: cote 122, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 13:39:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 5 |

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
2026-12-02 13:21:30 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=7
2026-12-02 13:24:43 UTC  CROP  P01 P01_c01.jpg scan_box=379,51,743,216 size=700x317
2026-12-02 13:24:43 UTC  CROP  P01 P01_c02.jpg scan_box=75,171,457,264 size=700x170
2026-12-02 13:24:43 UTC  CROP  P02 P02_c01.jpg scan_box=305,953,602,1114 size=700x379
2026-12-02 13:24:43 UTC  CROP  P02 P02_c02.jpg scan_box=749,1171,953,1327 size=700x535 on=G03
2026-12-02 13:24:43 UTC  CROP  P03 P03_c01.jpg scan_box=1220,820,1552,907 size=700x183
2026-12-02 13:24:44 UTC  CROP  P04 P04_c01.jpg scan_box=1190,917,1432,1247 size=513x700
2026-12-02 13:24:44 UTC  CROP  P05 P05_c01.jpg scan_box=1483,906,1939,1038 size=700x203
2026-12-02 13:24:44 UTC  CROP  P05 P05_c02.jpg scan_box=1489,1026,2101,1169 size=700x164
2026-12-02 13:24:44 UTC  CROP  P08 P08_c01.jpg scan_box=717,556,1185,808 size=700x377 on=G02
2026-12-02 13:24:44 UTC  CROP  P09 P09_c01.jpg scan_box=1280,198,2088,846 size=700x561 on=page.jpg
2026-12-02 13:24:45 UTC  CROP  P10 P10_c01.jpg scan_box=1855,800,2096,1483 size=247x700 on=page.jpg
2026-12-02 13:26:59 UTC  CROP  P01 P01_c03.jpg scan_box=343,133,466,258 size=689x700 on=G01
2026-12-02 13:26:59 UTC  CROP  P10 P10_c02.jpg scan_box=1916,1151,2088,1563 size=292x700 on=page.jpg
2026-12-02 13:29:13 UTC  READINGS  places=8 letters=16 seen_sha256=3b048073e01f8010196248c67af048b0aa73f534cba878b26540992e45eae253
2026-12-02 13:34:17 UTC  APPLY  places=8 changed=4 page_sha256=5adc9ea4ebd6ef879dd751a1653369fd9695f702607089812e6fabf0a2cd27f1 answers_sha256=a8dffded6e8020f37d13a6c964cf130bc0e31fc5768839204fb8e50bd2cc25d5 unknown_commands=0
2026-12-02 13:34:17 UTC  DONE  all conditions hold
2026-12-02 13:39:36 UTC  DONE  all conditions hold
```
