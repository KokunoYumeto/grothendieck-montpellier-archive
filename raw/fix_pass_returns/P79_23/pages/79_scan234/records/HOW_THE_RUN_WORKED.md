# How the run worked: P79_23_79_234

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_23_79_234

Page: cote 79, scan 234. Written by tools/done.py from out/progress.log, 2026-12-02 08:35:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 9 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 11 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:39:35 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=22
2026-12-01 18:40:54 UTC  CROP  P02 P02_c01.jpg scan_box=245,324,357,392 size=700x425
2026-12-01 18:40:54 UTC  CROP  P03 P03_c01.jpg scan_box=1265,405,1324,474 size=599x700
2026-12-01 18:40:55 UTC  CROP  P03 P03_c02.jpg scan_box=1158,464,1307,539 size=700x352
2026-12-01 18:40:55 UTC  CROP  P04 P04_c01.jpg scan_box=631,579,960,642 size=700x134
2026-12-01 18:40:55 UTC  CROP  P05 P05_c01.jpg scan_box=447,669,507,725 size=700x653
2026-12-01 18:40:56 UTC  CROP  P07 P07_c01.jpg scan_box=676,653,735,719 size=626x700
2026-12-01 18:40:56 UTC  CROP  P08 P08_c01.jpg scan_box=647,723,725,789 size=700x592
2026-12-01 18:40:57 UTC  CROP  P09 P09_c01.jpg scan_box=785,706,858,778 size=700x690
2026-12-01 18:40:58 UTC  CROP  P10 P10_c01.jpg scan_box=589,826,955,1064 size=700x455
2026-12-01 18:40:58 UTC  CROP  P10 P10_c02.jpg scan_box=1103,791,1644,960 size=700x219
2026-12-01 18:40:59 UTC  CROP  P11 P11_c01.jpg scan_box=648,1137,896,1242 size=700x296
2026-12-01 18:40:59 UTC  CROP  P11 P11_c02.jpg scan_box=982,1110,1234,1208 size=700x272
2026-12-01 18:40:59 UTC  CROP  P12 P12_c01.jpg scan_box=967,1200,1053,1273 size=700x594
2026-12-01 18:41:00 UTC  CROP  P13 P13_c01.jpg scan_box=1368,1199,1421,1255 size=662x700
2026-12-01 18:41:31 UTC  CROP  P14 P14_c01.jpg scan_box=257,1356,490,1463 size=700x321
2026-12-01 18:41:32 UTC  CROP  P15 P15_c01.jpg scan_box=609,1309,864,1429 size=700x329
2026-12-01 18:41:33 UTC  CROP  P16 P16_c01.jpg scan_box=695,1423,785,1503 size=700x622
2026-12-01 18:41:33 UTC  CROP  P17 P17_c01.jpg scan_box=683,1539,869,1644 size=700x395
2026-12-01 18:41:34 UTC  CROP  P17 P17_c02.jpg scan_box=901,1512,1212,1615 size=700x232
2026-12-01 18:41:34 UTC  CROP  P17 P17_c03.jpg scan_box=646,1681,902,1843 size=700x443
2026-12-01 18:41:35 UTC  CROP  P18 P18_c01.jpg scan_box=598,1864,904,1938 size=700x169
2026-12-01 18:41:35 UTC  CROP  P19 P19_c01.jpg scan_box=1333,1776,1669,1885 size=700x227
2026-12-01 18:41:36 UTC  CROP  P20 P20_c01.jpg scan_box=974,1904,1275,1978 size=700x172
2026-12-01 18:41:37 UTC  CROP  P21 P21_c01.jpg scan_box=1118,1994,1394,2084 size=700x228
2026-12-01 18:41:37 UTC  CROP  P21 P21_c02.jpg scan_box=865,2154,1386,2318 size=700x220
2026-12-01 18:41:38 UTC  CROP  P22 P22_c01.jpg scan_box=311,2324,849,2415 size=700x118
2026-12-01 18:41:38 UTC  CROP  P23 P23_c01.jpg scan_box=1352,2090,1652,2353 size=700x614 on=G05
2026-12-01 18:41:38 UTC  CROP  P24 P24_c01.jpg scan_box=38,2130,554,2379 size=700x338
2026-12-01 18:43:02 UTC  READINGS  places=23 letters=43 seen_sha256=4dcbb16deb0ab21837535c65a8062e823b9d8d3cf67d4110848019b4bbaf6bc5
2026-12-02 07:58:24 UTC  CROP  P15 P15_c02.jpg scan_box=1269,1285,1441,1354 size=700x281
2026-12-02 08:01:04 UTC  APPLY  places=23 changed=13 page_sha256=8fe40881096d52a3685b6e83d5a97f24015a00de05939210eb581132862ee8d5 answers_sha256=cb78faf46dede439343a98859e009c2d5600093b2d6e1e2f86a81b94a435b378 unknown_commands=0
2026-12-02 08:01:04 UTC  DONE  all conditions hold
2026-12-02 08:35:34 UTC  DONE  all conditions hold
```
