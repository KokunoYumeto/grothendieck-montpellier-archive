# How the run worked: Q64_27_64_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_27_64_092

Page: cote 64, scan 92. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:55 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=17
2026-12-03 15:18:37 UTC  CROP  P02 P02_c01.jpg scan_box=554,147,768,282 size=700x442
2026-12-03 15:18:37 UTC  CROP  P04 P04_c01.jpg scan_box=1100,381,1186,532 size=399x700
2026-12-03 15:18:37 UTC  CROP  P05 P05_c01.jpg scan_box=647,542,1295,707 size=700x178
2026-12-03 15:18:37 UTC  CROP  P06 P06_c01.jpg scan_box=790,739,1058,899 size=700x418
2026-12-03 15:18:38 UTC  CROP  P06 P06_c02.jpg scan_box=1076,736,1306,892 size=700x475
2026-12-03 15:18:38 UTC  CROP  P07 P07_c01.jpg scan_box=927,967,1390,1112 size=700x219
2026-12-03 15:18:38 UTC  CROP  P10 P10_c01.jpg scan_box=709,1458,855,1557 size=700x475
2026-12-03 15:18:38 UTC  CROP  P11 P11_c01.jpg scan_box=654,1563,922,1715 size=700x397
2026-12-03 15:18:38 UTC  CROP  P11 P11_c02.jpg scan_box=972,1556,1552,1712 size=700x188
2026-12-03 15:18:38 UTC  CROP  P12 P12_c01.jpg scan_box=1113,1700,1523,1838 size=700x236
2026-12-03 15:18:39 UTC  CROP  P13 P13_c01.jpg scan_box=1076,1850,1331,1997 size=700x404
2026-12-03 15:18:39 UTC  CROP  P16 P16_c01.jpg scan_box=580,2177,1038,2297 size=700x183
2026-12-03 15:18:39 UTC  CROP  P17 P17_c01.jpg scan_box=1335,2231,1604,2337 size=700x276
2026-12-03 15:18:39 UTC  CROP  P18 P18_c01.jpg scan_box=1467,534,1657,697 size=700x601 on=G01
2026-12-03 15:18:39 UTC  CROP  P19 P19_c01.jpg scan_box=1427,732,1659,865 size=700x401 on=G02
2026-12-03 15:18:40 UTC  CROP  P20 P20_c01.jpg scan_box=1437,957,1659,1167 size=700x662 on=G02
2026-12-03 15:20:49 UTC  CROP  P05 P05_c02.jpg scan_box=1219,557,1332,703 size=542x700
2026-12-03 15:20:49 UTC  CROP  P20 P20_c02.jpg scan_box=1512,1084,1682,1184 size=700x412 on=G02
2026-12-03 15:21:16 UTC  READINGS  places=14 letters=24 seen_sha256=65b476603f424fd546e53f2b8820c81b1b75873a62d60db37c4f1cde45ce4d55
2026-12-03 15:24:35 UTC  APPLY  places=14 changed=9 page_sha256=d047ea7fba121d1f24e6d3e815f36330672de5a8c66c759903563f08efc58912 answers_sha256=ba7a3c7745834d612c502a6fd5928e17240dfe835be459a767a76e5f3077db0c unknown_commands=0
2026-12-03 15:24:35 UTC  DONE  all conditions hold
```
