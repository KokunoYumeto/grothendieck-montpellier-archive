# How the run worked: Q156x6_07_156-6_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_07_156-6_067

Page: cote 156-6, scan 67. Written by tools/done.py from out/progress.log, 2026-12-03 12:14:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 13 |
| open | 2 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 2 |
| PAGE | 1 |
| SKELETON | 8 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: P10 (none (G02 x0.61)), P20 (none (G03 x0.77)), P23 (none (G03 x0.77)), P31 (none (G04 x0.75)).

## The log

```
2026-12-03 12:07:14 UTC  PLACES  places=22 pictures=4 his=4 placed_by_map=31
2026-12-03 12:08:25 UTC  CROP  P01 P01_c01.jpg scan_box=271,71,696,204 size=700x219
2026-12-03 12:08:25 UTC  CROP  P02 P02_c01.jpg scan_box=715,50,1207,188 size=700x196
2026-12-03 12:08:25 UTC  CROP  P05 P05_c01.jpg scan_box=772,200,1085,320 size=700x268
2026-12-03 12:08:25 UTC  CROP  P06 P06_c01.jpg scan_box=1096,309,1251,382 size=700x330
2026-12-03 12:08:25 UTC  CROP  P07 P07_c01.jpg scan_box=650,363,828,433 size=700x275
2026-12-03 12:08:26 UTC  CROP  P08 P08_c01.jpg scan_box=1271,330,1620,422 size=700x185
2026-12-03 12:08:26 UTC  CROP  P09 P09_c01.jpg scan_box=424,430,630,508 size=700x265
2026-12-03 12:08:26 UTC  CROP  P12 P12_c01.jpg scan_box=551,508,685,585 size=700x402
2026-12-03 12:08:26 UTC  CROP  P13 P13_c01.jpg scan_box=1317,441,1593,542 size=700x256
2026-12-03 12:08:26 UTC  CROP  P15 P15_c01.jpg scan_box=711,636,1205,806 size=700x241
2026-12-03 12:08:26 UTC  CROP  P16 P16_c01.jpg scan_box=1260,662,1668,788 size=700x216
2026-12-03 12:08:26 UTC  CROP  P17 P17_c01.jpg scan_box=257,877,475,997 size=700x385
2026-12-03 12:08:27 UTC  CROP  P17 P17_c02.jpg scan_box=1011,816,1508,958 size=700x200
2026-12-03 12:08:27 UTC  CROP  P18 P18_c01.jpg scan_box=1086,987,1207,1140 size=554x700
2026-12-03 12:08:27 UTC  CROP  P19 P19_c01.jpg scan_box=226,1163,379,1284 size=700x554
2026-12-03 12:08:27 UTC  CROP  P21 P21_c01.jpg scan_box=630,1248,916,1336 size=700x215
2026-12-03 12:08:27 UTC  CROP  P22 P22_c01.jpg scan_box=545,1327,1012,1467 size=700x210
2026-12-03 12:08:27 UTC  CROP  P24 P24_c01.jpg scan_box=1161,1534,1292,1611 size=700x411
2026-12-03 12:08:27 UTC  CROP  P25 P25_c01.jpg scan_box=558,1701,667,1799 size=700x629
2026-12-03 12:08:27 UTC  CROP  P25 P25_c02.jpg scan_box=701,1646,1387,1780 size=700x137
2026-12-03 12:08:28 UTC  CROP  P25 P25_c03.jpg scan_box=936,1784,1058,1869 size=700x488
2026-12-03 12:08:28 UTC  CROP  P33 P33_c01.jpg scan_box=22,2232,231,2355 size=700x412 on=G04
2026-12-03 12:09:42 UTC  CROP  P30 P30_c01.jpg scan_box=959,2190,1156,2314 size=700x441 on=G04
2026-12-03 12:09:42 UTC  CROP  P25 P25_c04.jpg scan_box=611,1713,649,1762 size=543x700
2026-12-03 12:09:42 UTC  CROP  P05 P05_c02.jpg scan_box=268,227,447,321 size=700x368
2026-12-03 12:09:42 UTC  CROP  P16 P16_c02.jpg scan_box=1524,662,1668,788 size=700x612
2026-12-03 12:10:27 UTC  READINGS  places=22 letters=38 seen_sha256=1f9e1cda4a071219995eaeb453be5f1ef1c9cdff630b213efc0573cba87caf58
2026-12-03 12:12:07 UTC  CROP  P22 P22_c02.jpg scan_box=666,1342,764,1441 size=693x700
2026-12-03 12:12:07 UTC  CROP  P25 P25_c05.jpg scan_box=701,1808,796,1915 size=621x700
2026-12-03 12:12:07 UTC  CROP  P25 P25_c06.jpg scan_box=1040,1779,1184,1879 size=700x486
2026-12-03 12:14:06 UTC  APPLY  places=22 changed=16 page_sha256=05ea4dba95335c62feed422bfbbebe27c44dea7511c17d84aff7819d32cecb0f answers_sha256=e84eecdc669ab71aacb3f218f7edeb21f6b35381852c8f8f3a47725a16103c2b unknown_commands=0
2026-12-03 12:14:06 UTC  DONE  all conditions hold
```
