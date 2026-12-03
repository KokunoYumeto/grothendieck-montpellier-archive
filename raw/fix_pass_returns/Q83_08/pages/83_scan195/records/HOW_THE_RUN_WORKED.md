# How the run worked: Q83_08_83_195

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_08_83_195

Page: cote 83, scan 195. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:12 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=6
2026-12-03 15:22:51 UTC  CROP  P01 P01_c01.jpg scan_box=233,91,474,223 size=700x383 on=G01
2026-12-03 15:22:52 UTC  CROP  P01 P01_c02.jpg scan_box=201,308,566,392 size=700x161 on=G01
2026-12-03 15:22:52 UTC  CROP  P02 P02_c01.jpg scan_box=249,570,375,648 size=700x433 on=G01
2026-12-03 15:22:53 UTC  CROP  P03 P03_c01.jpg scan_box=696,623,829,714 size=700x479 on=G01
2026-12-03 15:22:53 UTC  CROP  P04 P04_c01.jpg scan_box=496,783,652,869 size=700x386 on=G01
2026-12-03 15:22:54 UTC  CROP  P05 P05_c01.jpg scan_box=824,809,1257,921 size=700x181 on=G01
2026-12-03 15:22:54 UTC  CROP  P05 P05_c02.jpg scan_box=167,1078,381,1214 size=700x445 on=G02
2026-12-03 15:22:54 UTC  CROP  P06 P06_c01.jpg scan_box=669,1079,977,1206 size=700x289 on=G02
2026-12-03 15:22:55 UTC  CROP  P07 P07_c01.jpg scan_box=391,1365,506,1480 size=700x700 on=G03
2026-12-03 15:22:55 UTC  CROP  P08 P08_c01.jpg scan_box=743,1360,951,1477 size=700x394 on=G02
2026-12-03 15:22:55 UTC  CROP  P09 P09_c01.jpg scan_box=417,1512,566,1571 size=700x277 on=G03
2026-12-03 15:22:56 UTC  CROP  P10 P10_c01.jpg scan_box=414,1602,826,1745 size=700x243 on=G03
2026-12-03 15:22:57 UTC  CROP  P11 P11_c01.jpg scan_box=150,1793,629,2276 size=694x700 on=G03
2026-12-03 15:22:57 UTC  CROP  P12 P12_c01.jpg scan_box=698,2052,774,2127 size=700x691 on=G03
2026-12-03 15:22:57 UTC  CROP  P13 P13_c01.jpg scan_box=844,1908,1085,2009 size=700x293 on=G03
2026-12-03 15:22:58 UTC  CROP  P14 P14_c01.jpg scan_box=1112,1987,1248,2079 size=700x474 on=G03
2026-12-03 15:22:58 UTC  CROP  P15 P15_c01.jpg scan_box=851,2100,1348,2212 size=700x158 on=G03
2026-12-03 15:24:55 UTC  READINGS  places=15 letters=30 seen_sha256=191dc5bbc127dde0101c37c950aa1d250faa572fa20222c7b890e7e39890d2a8
2026-12-03 15:27:25 UTC  CROP  P08 P08_c02.jpg scan_box=526,1357,743,1492 size=700x435 on=G02
2026-12-03 15:27:25 UTC  CROP  P09 P09_c02.jpg scan_box=614,1467,1150,1561 size=700x123 on=G03
2026-12-03 15:27:26 UTC  CROP  P11 P11_c02.jpg scan_box=150,2032,293,2105 size=700x357 on=G03
2026-12-03 15:29:13 UTC  APPLY  places=15 changed=5 page_sha256=3f335702bacc4e042fb7aaa05fe4fc50572c2628bf2b8120917db603c3661d13 answers_sha256=0e45e586d35e7f6fd751a8bb3f174aa8b4eed51c875dc8a91896be05ac8d157a unknown_commands=0
2026-12-03 15:29:13 UTC  DONE  all conditions hold
```
