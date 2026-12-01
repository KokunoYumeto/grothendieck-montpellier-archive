# How the run worked: FIXA40_79_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA40_79_105

Page: cote 79, scan 105. Written by tools/done.py from out/progress.log, 2026-12-01 15:46:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 15:11:05 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=13
2026-12-01 15:11:28 UTC  CROP  P01 P01_c01.jpg scan_box=527,276,808,448 size=700x428
2026-12-01 15:11:29 UTC  CROP  P01 P01_c02.jpg scan_box=943,269,1133,454 size=700x682
2026-12-01 15:11:32 UTC  CROP  P01 P01_c03.jpg scan_box=546,474,927,565 size=700x167
2026-12-01 15:11:35 UTC  CROP  P01 P01_c04.jpg scan_box=943,464,1297,561 size=700x192
2026-12-01 15:11:36 UTC  CROP  P02 P02_c01.jpg scan_box=1070,597,1424,677 size=700x158
2026-12-01 15:11:37 UTC  CROP  P03 P03_c01.jpg scan_box=500,945,823,1061 size=700x251
2026-12-01 15:11:38 UTC  CROP  P05 P05_c01.jpg scan_box=777,1408,905,1497 size=700x487
2026-12-01 15:11:38 UTC  CROP  P07 P07_c01.jpg scan_box=453,1670,654,1786 size=700x404
2026-12-01 15:11:39 UTC  CROP  P08 P08_c01.jpg scan_box=488,1744,1021,1868 size=700x163
2026-12-01 15:11:40 UTC  CROP  P09 P09_c01.jpg scan_box=977,1740,1316,1815 size=700x155
2026-12-01 15:11:41 UTC  CROP  P10 P10_c01.jpg scan_box=610,1800,874,1906 size=700x281
2026-12-01 15:11:42 UTC  CROP  P11 P11_c01.jpg scan_box=1162,1793,1624,1914 size=700x183
2026-12-01 15:11:44 UTC  CROP  P12 P12_c01.jpg scan_box=457,2005,647,2096 size=700x335
2026-12-01 15:11:46 UTC  CROP  P12 P12_c02.jpg scan_box=782,1963,1201,2067 size=700x174
2026-12-01 15:11:48 UTC  CROP  P12 P12_c03.jpg scan_box=1220,1934,1555,2035 size=700x211
2026-12-01 15:11:48 UTC  CROP  P12 P12_c04.jpg scan_box=485,2110,704,2243 size=700x425
2026-12-01 15:11:50 UTC  CROP  P13 P13_c01.jpg scan_box=503,2217,983,2287 size=700x102
2026-12-01 15:11:51 UTC  CROP  P14 P14_c01.jpg scan_box=116,552,326,687 size=700x450
2026-12-01 15:11:51 UTC  CROP  P15 P15_c01.jpg scan_box=22,1927,350,2123 size=700x418
2026-12-01 15:12:28 UTC  CROP  P07 P07_c02.jpg scan_box=666,1638,1236,1755 size=700x144
2026-12-01 15:12:31 UTC  CROP  P14 P14_c02.jpg scan_box=37,635,402,815 size=700x345
2026-12-01 15:12:32 UTC  CROP  P15 P15_c02.jpg scan_box=28,2047,371,2282 size=700x480
2026-12-01 15:12:34 UTC  READINGS  places=15 letters=30 seen_sha256=c11115e00cc63b471685d609624719d5d23412378cdd8710a4924241b5e3d906
2026-12-01 15:12:49 UTC  CROP  P01 P01_c05.jpg scan_box=1238,355,1339,424 size=700x478
2026-12-01 15:12:51 UTC  CROP  P01 P01_c06.jpg scan_box=1299,155,1641,250 size=700x194
2026-12-01 15:12:54 UTC  CROP  P04 P04_c01.jpg scan_box=1389,1070,1610,1164 size=700x298
2026-12-01 15:12:58 UTC  CROP  P13 P13_c02.jpg scan_box=661,2232,823,2289 size=700x246
2026-12-01 15:13:01 UTC  CROP  P15 P15_c03.jpg scan_box=28,2056,271,2234 size=700x513
2026-12-01 15:14:00 UTC  APPLY  places=15 changed=5 page_sha256=d0675b7843b906acbe2b20a96f3f077bdaeb3cc59339975e1f53d0bea8a04516 answers_sha256=3015424de9601e7ac11261494db2d741dde00380ed1a3d728b20a56a68340dd0 unknown_commands=0
2026-12-01 15:14:20 UTC  DONE  all conditions hold
2026-12-01 15:46:25 UTC  DONE  all conditions hold
```
