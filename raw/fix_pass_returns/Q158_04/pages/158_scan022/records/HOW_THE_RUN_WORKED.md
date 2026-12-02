# How the run worked: Q158_04_158_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_04_158_022

Page: cote 158, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:45:33 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=12
2026-12-02 12:46:10 UTC  CROP  P01 P01_c01.jpg scan_box=385,119,865,221 size=700x149
2026-12-02 12:46:10 UTC  CROP  P02 P02_c01.jpg scan_box=1170,453,1315,549 size=700x463
2026-12-02 12:46:11 UTC  CROP  P03 P03_c01.jpg scan_box=407,743,659,838 size=700x264
2026-12-02 12:46:11 UTC  CROP  P06 P06_c01.jpg scan_box=326,1115,973,1284 size=700x183
2026-12-02 12:46:12 UTC  CROP  P06 P06_c02.jpg scan_box=928,1034,1650,1196 size=700x157
2026-12-02 12:46:13 UTC  CROP  P07 P07_c01.jpg scan_box=1211,1422,1622,1525 size=700x175
2026-12-02 12:46:13 UTC  CROP  P08 P08_c01.jpg scan_box=1240,1731,1508,1882 size=700x394
2026-12-02 12:46:14 UTC  CROP  P08 P08_c02.jpg scan_box=1009,1907,1449,2037 size=700x207
2026-12-02 12:46:15 UTC  CROP  P13 P13_c01.jpg scan_box=241,1875,373,2025 size=616x700 on=G04
2026-12-02 12:47:00 UTC  READINGS  places=8 letters=16 seen_sha256=fb1e980df6151d0378638f86f09a46e8140d1042b0d58da5256edde9b04467f6
2026-12-02 12:48:29 UTC  CROP  P06 P06_c03.jpg scan_box=1417,1044,1649,1124 size=700x241
2026-12-02 12:48:30 UTC  CROP  P13 P13_c02.jpg scan_box=297,1139,914,1274 size=700x153 on=G03
2026-12-02 12:49:31 UTC  APPLY  places=8 changed=3 page_sha256=897639f9d5c45ab61fdc50731ee0b319474f610afa8621b72babc5cc01c952e3 answers_sha256=29722177b74bae3ea299216b1c26cf63490a5dcff9c576011f7b58aa0862fe95 unknown_commands=0
2026-12-02 12:49:32 UTC  DONE  all conditions hold
2026-12-02 12:59:05 UTC  DONE  all conditions hold
2026-12-02 13:01:24 UTC  DONE  all conditions hold
```
