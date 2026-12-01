# How the run worked: FIXA63_83_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA63_83_061

Page: cote 83, scan 61. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:23:03 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=17
2026-12-01 15:23:19 UTC  CROP  P01 P01_c01.jpg scan_box=250,182,552,274 size=700x213
2026-12-01 15:23:19 UTC  CROP  P01 P01_c02.jpg scan_box=573,182,823,276 size=700x263
2026-12-01 15:23:19 UTC  CROP  P02 P02_c01.jpg scan_box=783,439,1372,562 size=700x146
2026-12-01 15:23:19 UTC  CROP  P04 P04_c01.jpg scan_box=638,582,844,700 size=700x401
2026-12-01 15:23:19 UTC  CROP  P05 P05_c01.jpg scan_box=1310,503,1639,644 size=700x300
2026-12-01 15:23:19 UTC  CROP  P06 P06_c01.jpg scan_box=240,707,583,809 size=700x208
2026-12-01 15:23:19 UTC  CROP  P08 P08_c01.jpg scan_box=1470,770,1604,881 size=700x580
2026-12-01 15:23:19 UTC  CROP  P09 P09_c01.jpg scan_box=1344,879,1658,999 size=700x268
2026-12-01 15:23:19 UTC  CROP  P12 P12_c01.jpg scan_box=1423,1097,1582,1206 size=700x480
2026-12-01 15:23:19 UTC  CROP  P12 P12_c02.jpg scan_box=184,1223,723,1345 size=700x158
2026-12-01 15:23:20 UTC  CROP  P13 P13_c01.jpg scan_box=617,1313,1166,1458 size=700x185
2026-12-01 15:23:20 UTC  CROP  P15 P15_c01.jpg scan_box=1435,1388,1647,1495 size=700x353
2026-12-01 15:23:20 UTC  CROP  P16 P16_c01.jpg scan_box=957,1516,1644,1628 size=700x114
2026-12-01 15:23:20 UTC  CROP  P17 P17_c01.jpg scan_box=808,1769,1072,1856 size=700x231
2026-12-01 15:23:20 UTC  CROP  P18 P18_c01.jpg scan_box=1486,1749,1642,1835 size=700x386
2026-12-01 15:23:20 UTC  CROP  P19 P19_c01.jpg scan_box=1003,1845,1220,1944 size=700x319
2026-12-01 15:23:20 UTC  CROP  P21 P21_c01.jpg scan_box=877,2035,1272,2152 size=700x207
2026-12-01 15:23:57 UTC  READINGS  places=17 letters=32 seen_sha256=09f0bedcf3845a6b084bced621f4658730dfd4f7bd543afd738f9578412c9c2a
2026-12-01 15:24:16 UTC  CROP  P04 P04_c02.jpg scan_box=782,607,850,664 size=700x587
2026-12-01 15:24:16 UTC  CROP  P05 P05_c02.jpg scan_box=1342,516,1416,597 size=640x700
2026-12-01 15:24:16 UTC  CROP  P16 P16_c02.jpg scan_box=962,1542,1140,1622 size=700x315
2026-12-01 15:24:16 UTC  CROP  P17 P17_c02.jpg scan_box=898,1761,1058,1843 size=700x359
2026-12-01 15:24:16 UTC  CROP  P18 P18_c02.jpg scan_box=1506,1753,1642,1835 size=700x422
2026-12-01 15:24:16 UTC  CROP  P20 P20_c01.jpg scan_box=211,2040,506,2129 size=700x211 on=G04
2026-12-01 15:24:16 UTC  CROP  P10 P10_c01.jpg scan_box=595,1132,898,1225 size=700x215
2026-12-01 15:25:22 UTC  APPLY  places=17 changed=8 page_sha256=03e5fbc75c962ec362a5f24685d1d2ac38ddb4a26e86fa2177394ac782acd405 answers_sha256=b6c700a4a7c9ede857b4ee0a9236a06a0a415e2213c124da2422787ae4ea026f unknown_commands=0
2026-12-01 15:25:23 UTC  DONE  all conditions hold
2026-12-01 15:43:01 UTC  DONE  all conditions hold
```
