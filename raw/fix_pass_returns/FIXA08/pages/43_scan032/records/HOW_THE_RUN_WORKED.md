# How the run worked: FIXA08_43_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA08_43_032

Page: cote 43, scan 32. Written by tools/done.py from out/progress.log, 2026-12-01 11:23:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 11 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:57:59 UTC  PLACES  places=20 pictures=7 his=0 placed_by_map=0
2026-12-01 10:58:30 UTC  CROP  P02 P02_c01.jpg scan_box=728,180,863,261 size=700x420
2026-12-01 10:58:31 UTC  CROP  P04 P04_c01.jpg scan_box=569,340,1054,463 size=700x178
2026-12-01 10:58:31 UTC  CROP  P04 P04_c02.jpg scan_box=963,399,1293,498 size=700x210
2026-12-01 10:58:32 UTC  CROP  P05 P05_c01.jpg scan_box=997,487,1261,587 size=700x265
2026-12-01 10:58:32 UTC  CROP  P06 P06_c01.jpg scan_box=372,670,697,801 size=700x282
2026-12-01 10:58:33 UTC  CROP  P06 P06_c02.jpg scan_box=820,656,1051,777 size=700x367
2026-12-01 10:58:33 UTC  CROP  P06 P06_c03.jpg scan_box=1116,658,1540,796 size=700x228
2026-12-01 10:58:45 UTC  CROP  P07 P07_c01.jpg scan_box=962,822,1334,903 size=700x152
2026-12-01 10:58:46 UTC  CROP  P09 P09_c01.jpg scan_box=418,1147,756,1289 size=700x294
2026-12-01 10:58:46 UTC  CROP  P09 P09_c02.jpg scan_box=949,1132,1176,1247 size=700x355
2026-12-01 10:58:47 UTC  CROP  P09 P09_c03.jpg scan_box=1287,1129,1585,1272 size=700x336
2026-12-01 10:58:47 UTC  CROP  P11 P11_c01.jpg scan_box=636,1474,896,1593 size=700x320
2026-12-01 10:58:48 UTC  CROP  P11 P11_c02.jpg scan_box=1070,1464,1417,1596 size=700x266
2026-12-01 10:58:48 UTC  CROP  P14 P14_c01.jpg scan_box=728,1802,1057,2003 size=700x428
2026-12-01 10:59:03 UTC  CROP  P10 P10_c01.jpg scan_box=495,1347,1155,1461 size=700x121
2026-12-01 10:59:04 UTC  CROP  P13 P13_c01.jpg scan_box=357,1737,879,1830 size=700x125 on=G05
2026-12-01 10:59:04 UTC  CROP  P14 P14_c02.jpg scan_box=1015,1800,1354,1928 size=700x264
2026-12-01 10:59:05 UTC  CROP  P15 P15_c01.jpg scan_box=873,1981,1116,2092 size=700x320
2026-12-01 10:59:05 UTC  CROP  P16 P16_c01.jpg scan_box=384,2089,558,2164 size=700x302
2026-12-01 10:59:06 UTC  CROP  P17 P17_c01.jpg scan_box=972,2072,1192,2147 size=700x239
2026-12-01 10:59:06 UTC  CROP  P18 P18_c01.jpg scan_box=651,2153,784,2208 size=700x289
2026-12-01 10:59:18 UTC  CROP  P18 P18_c02.jpg scan_box=544,2142,923,2214 size=700x133
2026-12-01 10:59:19 UTC  CROP  P19 P19_c01.jpg scan_box=1135,2139,1281,2206 size=700x321
2026-12-01 10:59:19 UTC  CROP  P20 P20_c01.jpg scan_box=39,366,443,626 size=700x450 on=page.jpg
2026-12-01 10:59:20 UTC  CROP  P20 P20_c02.jpg scan_box=31,518,511,737 size=700x319 on=page.jpg
2026-12-01 10:59:20 UTC  CROP  P04 P04_c03.jpg scan_box=1376,349,1680,456 size=700x246
2026-12-01 10:59:48 UTC  READINGS  places=20 letters=36 seen_sha256=a6904b4d905d284160182515f504ebac9e05bb0810d3339b4f1fb13225d59ee2
2026-12-01 11:00:04 UTC  CROP  P10 P10_c02.jpg scan_box=504,1359,847,1443 size=700x171
2026-12-01 11:00:05 UTC  CROP  P10 P10_c03.jpg scan_box=887,1352,1157,1454 size=700x264
2026-12-01 11:00:05 UTC  CROP  P15 P15_c02.jpg scan_box=616,1976,1091,2077 size=700x149
2026-12-01 11:00:06 UTC  CROP  P20 P20_c03.jpg scan_box=47,466,503,701 size=700x361 on=page.jpg
2026-12-01 11:00:06 UTC  CROP  P14 P14_c03.jpg scan_box=720,1818,824,1917 size=700x666
2026-12-01 11:00:58 UTC  APPLY  places=20 changed=16 page_sha256=2beb9410542db281aea160b5a0f60972d4719af906b7c65b4cc8e64239bb35b0 answers_sha256=40e6ac747724973be23201e310bbf3e6bff7ba2882cb8566b597eb5d0418d910 unknown_commands=0
2026-12-01 11:01:09 UTC  APPLY  places=20 changed=16 page_sha256=685fba0a16a7204f56fb792cbaf4c86f4de18a51d9bb0453d1c2ed6e2c028272 answers_sha256=d209cffecf7b66d29d405e346e973d301d5dcd0973516fbc1f2743035f377a99 unknown_commands=0
2026-12-01 11:01:22 UTC  DONE  all conditions hold
2026-12-01 11:23:22 UTC  DONE  all conditions hold
```
