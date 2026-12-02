# How the run worked: Q84_10_84_178

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_10_84_178

Page: cote 84, scan 178. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 14 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: P01 (none (G01 x0.66)).

## The log

```
2026-12-02 09:26:53 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=22
2026-12-02 09:28:02 UTC  CROP  P02 P02_c01.jpg scan_box=83,157,619,281 size=700x162
2026-12-02 09:28:03 UTC  CROP  P02 P02_c02.jpg scan_box=529,154,1139,363 size=700x240
2026-12-02 09:28:03 UTC  CROP  P03 P03_c01.jpg scan_box=82,520,662,629 size=700x132
2026-12-02 09:28:03 UTC  CROP  P03 P03_c02.jpg scan_box=603,465,1191,745 size=700x333
2026-12-02 09:28:03 UTC  CROP  P05 P05_c01.jpg scan_box=152,961,226,1052 size=569x700
2026-12-02 09:28:03 UTC  CROP  P08 P08_c01.jpg scan_box=1011,910,1112,971 size=700x423
2026-12-02 09:28:03 UTC  CROP  P09 P09_c01.jpg scan_box=1184,905,1309,957 size=700x291
2026-12-02 09:28:03 UTC  CROP  P10 P10_c01.jpg scan_box=1366,874,1562,936 size=700x221
2026-12-02 09:28:04 UTC  CROP  P11 P11_c01.jpg scan_box=429,1008,771,1083 size=700x154
2026-12-02 09:28:04 UTC  CROP  P12 P12_c01.jpg scan_box=1155,966,1441,1043 size=700x188
2026-12-02 09:28:04 UTC  CROP  P13 P13_c01.jpg scan_box=251,1063,739,1127 size=700x92
2026-12-02 09:28:04 UTC  CROP  P13 P13_c02.jpg scan_box=1369,961,1577,1023 size=700x209
2026-12-02 09:28:04 UTC  CROP  P14 P14_c01.jpg scan_box=271,1142,382,1201 size=700x372
2026-12-02 09:28:04 UTC  CROP  P15 P15_c01.jpg scan_box=426,1111,535,1174 size=700x405
2026-12-02 09:28:05 UTC  CROP  P16 P16_c01.jpg scan_box=146,1311,238,1397 size=700x654
2026-12-02 09:28:05 UTC  CROP  P17 P17_c01.jpg scan_box=286,1306,569,1408 size=700x252
2026-12-02 09:28:05 UTC  CROP  P18 P18_c01.jpg scan_box=635,1291,744,1362 size=700x456
2026-12-02 09:28:05 UTC  CROP  P19 P19_c01.jpg scan_box=811,1258,1067,1427 size=700x462
2026-12-02 09:28:05 UTC  CROP  P19 P19_c02.jpg scan_box=1172,1245,1573,1354 size=700x190
2026-12-02 09:28:05 UTC  CROP  P20 P20_c01.jpg scan_box=144,1497,222,1569 size=700x646
2026-12-02 09:28:05 UTC  CROP  P21 P21_c01.jpg scan_box=285,1495,630,1581 size=700x174
2026-12-02 09:28:06 UTC  CROP  P22 P22_c01.jpg scan_box=794,1445,1054,1556 size=700x299
2026-12-02 09:28:06 UTC  CROP  P22 P22_c02.jpg scan_box=1345,1421,1634,1514 size=700x225
2026-12-02 09:28:06 UTC  CROP  P23 P23_c01.jpg scan_box=707,1638,774,1707 size=680x700
2026-12-02 09:28:06 UTC  CROP  P24 P24_c01.jpg scan_box=713,1715,783,1768 size=700x530
2026-12-02 09:34:48 UTC  CROP  P04 P04_c01.jpg scan_box=633,793,1368,905 size=700x107 on=G02
2026-12-02 09:34:48 UTC  CROP  P19 P19_c03.jpg scan_box=882,1257,995,1342 size=700x527
2026-12-02 09:34:48 UTC  CROP  P21 P21_c02.jpg scan_box=534,1508,619,1588 size=700x659
2026-12-02 09:35:37 UTC  READINGS  places=22 letters=40 seen_sha256=9a346ed3dae969a05300a663e36ed935bceca5609dbeae4e15bd56b1e7bdfb73
2026-12-02 09:36:59 UTC  CROP  X01 X01_c01.jpg scan_box=1369,977,1437,1025 size=700x494 on=G02
2026-12-02 09:39:25 UTC  APPLY  places=22 changed=19 page_sha256=5db06596dbe70b29bd53758250a87a8d0c639be60c599bcb64b49c7584c64053 answers_sha256=49e3089854a8c600cbfbb1a850163225212a2ab32cbe06393146cf22c14c867b unknown_commands=0
2026-12-02 09:39:25 UTC  DONE  all conditions hold
2026-12-02 09:51:05 UTC  DONE  all conditions hold
2026-12-02 09:52:00 UTC  DONE  all conditions hold
```
