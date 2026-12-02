# How the run worked: Q14_15_14_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_15_14_109

Page: cote 14, scan 109. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:10 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=13
2026-12-02 12:41:36 UTC  CROP  P02 P02_c01.jpg scan_box=882,185,1246,260 size=700x144
2026-12-02 12:41:36 UTC  CROP  P05 P05_c01.jpg scan_box=1041,471,1367,534 size=700x135
2026-12-02 12:41:37 UTC  CROP  P07 P07_c01.jpg scan_box=1010,619,1376,705 size=700x164
2026-12-02 12:41:37 UTC  CROP  P08 P08_c01.jpg scan_box=1417,738,1565,801 size=700x298
2026-12-02 12:41:38 UTC  CROP  P09 P09_c01.jpg scan_box=1117,925,1376,1008 size=700x224
2026-12-02 12:41:38 UTC  CROP  P13 P13_c01.jpg scan_box=891,1310,1210,1412 size=700x224
2026-12-02 12:41:38 UTC  CROP  P13 P13_c02.jpg scan_box=1327,1300,1663,1400 size=700x208
2026-12-02 12:42:03 UTC  READINGS  places=6 letters=12 seen_sha256=813d1c93857e18b6db813bb8bdea4e23a453ea9d5e75fddd60ffd7ccb0fbb980
2026-12-02 12:42:24 UTC  CROP  P13 P13_c03.jpg scan_box=1110,1333,1222,1400 size=700x419
2026-12-02 12:42:54 UTC  CROP  P06 P06_c01.jpg scan_box=1426,467,1630,535 size=700x233
2026-12-02 12:43:38 UTC  APPLY  places=6 changed=5 page_sha256=8f168ca49a292d991b06d614f915a2d6b11c29e2b9061cd9cfe689d24c8100df answers_sha256=98178fe53f3e54b89493307ad6f690b4b6d2a48409e4f2be109694ef95d58e11 unknown_commands=0
2026-12-02 12:43:38 UTC  DONE  all conditions hold
2026-12-02 12:58:01 UTC  APPLY  places=6 changed=5 page_sha256=8f168ca49a292d991b06d614f915a2d6b11c29e2b9061cd9cfe689d24c8100df answers_sha256=6f3ec83de28d6df50fcaf4aaed1e4ac4605674ac76c42dd0966905623acf3408 unknown_commands=0
2026-12-02 12:58:01 UTC  DONE  all conditions hold
2026-12-02 12:58:55 UTC  DONE  all conditions hold
```
