# How the run worked: N34_09_34_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_09_34_098

Page: cote 34, scan 98. Written by tools/done.py from out/progress.log, 2026-12-01 18:02:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:44:05 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=14
2026-12-01 17:44:44 UTC  CROP  P03 P03_c01.jpg scan_box=908,115,973,158 size=700x463
2026-12-01 17:44:45 UTC  CROP  P04 P04_c01.jpg scan_box=673,213,841,314 size=700x421
2026-12-01 17:44:45 UTC  CROP  P08 P08_c01.jpg scan_box=556,647,744,706 size=700x220
2026-12-01 17:44:46 UTC  CROP  P09 P09_c01.jpg scan_box=267,745,599,801 size=700x118
2026-12-01 17:44:47 UTC  CROP  P09 P09_c02.jpg scan_box=1264,684,1483,748 size=700x205
2026-12-01 17:44:49 UTC  CROP  P12 P12_c01.jpg scan_box=1278,1086,1361,1149 size=700x531
2026-12-01 17:44:51 UTC  CROP  P17 P17_c01.jpg scan_box=1103,1641,1204,1703 size=700x430
2026-12-01 17:44:51 UTC  CROP  P21 P21_c01.jpg scan_box=939,1814,1209,1876 size=700x161
2026-12-01 17:44:52 UTC  CROP  P27 P27_c01.jpg scan_box=588,2034,707,2096 size=700x365
2026-12-01 17:44:53 UTC  CROP  P29 P29_c01.jpg scan_box=1389,2006,1633,2099 size=700x267
2026-12-01 17:45:38 UTC  READINGS  places=10 letters=19 seen_sha256=2decbd4fdcffe4b35bd8190999839b0c72401afbb2a015fe0affb3d5a0cd4647
2026-12-01 17:46:35 UTC  CROP  P04 P04_c02.jpg scan_box=272,383,514,478 size=700x275
2026-12-01 17:46:36 UTC  CROP  P29 P29_c02.jpg scan_box=1394,2010,1470,2095 size=626x700
2026-12-01 17:46:38 UTC  CROP  P07 P07_c01.jpg scan_box=264,657,406,730 size=700x360
2026-12-01 17:47:14 UTC  APPLY  places=10 changed=3 page_sha256=9d006000d000b58e6491df9a670ffc820b58f2444d7b21343768f35af2f1edf5 answers_sha256=7419c9943a590acf3e9e72197e2db095ea82d70e0eae451f0267f23febec873c unknown_commands=0
2026-12-01 17:47:15 UTC  DONE  all conditions hold
2026-12-01 18:02:30 UTC  DONE  all conditions hold
```
