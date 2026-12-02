# How the run worked: P84_07_84_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_07_84_039

Page: cote 84, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 08:33:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:24:04 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=25
2026-12-02 08:25:34 UTC  CROP  P01 P01_c01.jpg scan_box=1064,83,1267,142 size=700x203
2026-12-02 08:25:34 UTC  CROP  P02 P02_c01.jpg scan_box=621,159,801,267 size=700x420
2026-12-02 08:25:34 UTC  CROP  P02 P02_c02.jpg scan_box=893,145,1229,241 size=700x200
2026-12-02 08:25:34 UTC  CROP  P03 P03_c01.jpg scan_box=1011,247,1206,316 size=700x248
2026-12-02 08:25:34 UTC  CROP  P04 P04_c01.jpg scan_box=982,432,1170,494 size=700x231
2026-12-02 08:25:34 UTC  CROP  P05 P05_c01.jpg scan_box=508,516,700,599 size=700x303
2026-12-02 08:25:35 UTC  CROP  P06 P06_c01.jpg scan_box=681,476,958,571 size=700x240
2026-12-02 08:25:35 UTC  CROP  P07 P07_c01.jpg scan_box=1122,498,1391,598 size=700x260
2026-12-02 08:25:35 UTC  CROP  P12 P12_c01.jpg scan_box=878,991,1384,1080 size=700x123
2026-12-02 08:25:35 UTC  CROP  P13 P13_c01.jpg scan_box=583,1133,725,1229 size=700x473
2026-12-02 08:25:35 UTC  CROP  P13 P13_c02.jpg scan_box=1267,1072,1476,1171 size=700x332
2026-12-02 08:25:35 UTC  CROP  P14 P14_c01.jpg scan_box=692,1351,870,1420 size=700x271
2026-12-02 08:25:35 UTC  CROP  P20 P20_c01.jpg scan_box=593,1857,1078,1953 size=700x139
2026-12-02 08:25:36 UTC  CROP  P22 P22_c01.jpg scan_box=1159,1855,1377,1958 size=700x331
2026-12-02 08:25:36 UTC  CROP  P23 P23_c01.jpg scan_box=81,2058,444,2179 size=700x233
2026-12-02 08:25:36 UTC  CROP  P26 P26_c01.jpg scan_box=252,952,752,1568 size=568x700
2026-12-02 08:25:36 UTC  CROP  P26 P26_c02.jpg scan_box=12,1400,480,2004 size=542x700
2026-12-02 08:25:36 UTC  CROP  P27 P27_c01.jpg scan_box=260,1316,736,1904 size=567x700
2026-12-02 08:25:36 UTC  CROP  P27 P27_c02.jpg scan_box=8,1768,488,2336 size=592x700
2026-12-02 08:27:03 UTC  CROP  P15 P15_c01.jpg scan_box=222,1460,490,1584 size=700x324
2026-12-02 08:27:03 UTC  CROP  P17 P17_c01.jpg scan_box=212,1653,398,1775 size=700x459
2026-12-02 08:27:52 UTC  READINGS  places=17 letters=33 seen_sha256=055943ab6a71f2f7613fe9784e27ea9673234926f187235733b96754017a7899
2026-12-02 08:28:59 UTC  CROP  P26 P26_c03.jpg scan_box=504,960,740,1220 size=635x700
2026-12-02 08:32:07 UTC  CROP  X01 X01_c01.jpg scan_box=194,1995,362,2095 size=700x417 on=G05
2026-12-02 08:33:21 UTC  APPLY  places=17 changed=4 page_sha256=816733985563be83a6a680c8f8e7bc30ebf8611addb7da696108fa3be19d916a answers_sha256=4941979400cd4ec49e710d516f66f92901269f3b398fd29233fccfc9c10dccb0 unknown_commands=0
2026-12-02 08:33:21 UTC  DONE  all conditions hold
```
