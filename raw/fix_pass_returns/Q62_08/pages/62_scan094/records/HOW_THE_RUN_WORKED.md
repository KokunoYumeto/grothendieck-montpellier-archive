# How the run worked: Q62_08_62_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_08_62_094

Page: cote 62, scan 94. Written by tools/done.py from out/progress.log, 2026-12-02 13:31:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:14:02 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=11
2026-12-02 13:15:23 UTC  CROP  P02 P02_c01.jpg scan_box=1089,217,1400,346 size=700x290
2026-12-02 13:15:23 UTC  CROP  P03 P03_c01.jpg scan_box=593,359,935,557 size=700x405
2026-12-02 13:15:23 UTC  CROP  P03 P03_c02.jpg scan_box=893,494,1148,574 size=700x220
2026-12-02 13:15:23 UTC  CROP  P04 P04_c01.jpg scan_box=597,839,1092,933 size=700x133
2026-12-02 13:15:24 UTC  CROP  P04 P04_c02.jpg scan_box=655,928,1123,1012 size=700x126
2026-12-02 13:15:24 UTC  CROP  P05 P05_c01.jpg scan_box=615,1126,1132,1264 size=700x187
2026-12-02 13:15:24 UTC  CROP  P05 P05_c02.jpg scan_box=1150,1148,1584,1284 size=700x219
2026-12-02 13:15:24 UTC  CROP  P05 P05_c03.jpg scan_box=1016,1258,1589,1484 size=700x276
2026-12-02 13:15:24 UTC  CROP  P06 P06_c01.jpg scan_box=437,1611,820,1708 size=700x177
2026-12-02 13:15:25 UTC  CROP  P07 P07_c01.jpg scan_box=251,1814,756,1988 size=700x241
2026-12-02 13:15:25 UTC  CROP  P08 P08_c01.jpg scan_box=975,1811,1339,1942 size=700x252
2026-12-02 13:15:25 UTC  CROP  P08 P08_c02.jpg scan_box=1375,1808,1663,1974 size=700x403
2026-12-02 13:15:25 UTC  CROP  P10 P10_c01.jpg scan_box=448,2060,782,2139 size=700x166
2026-12-02 13:15:25 UTC  CROP  X01 X01_c01.jpg scan_box=1235,1683,1614,1783 size=700x185 on=G04
2026-12-02 13:16:34 UTC  READINGS  places=8 letters=16 seen_sha256=b1240053d7cb5bce3ce71ef5e084e8a5c378b9aa1b83a678451deaf236dc877c
2026-12-02 13:19:12 UTC  APPLY  places=8 changed=4 page_sha256=1eae443f9e47c84a68e4af4e1102bcc4f0495e6cff2f608528a9216c01a19e0b answers_sha256=c9adfad7367a035f1b8936a9cebf95d6befea370274fb5e8c9154505eba42c24 unknown_commands=0
2026-12-02 13:19:13 UTC  DONE  all conditions hold
2026-12-02 13:31:39 UTC  DONE  all conditions hold
```
