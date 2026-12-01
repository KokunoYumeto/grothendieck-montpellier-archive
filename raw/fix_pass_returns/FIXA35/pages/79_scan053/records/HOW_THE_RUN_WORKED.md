# How the run worked: FIXA35_79_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA35_79_053

Page: cote 79, scan 53. Written by tools/done.py from out/progress.log, 2026-12-01 15:36:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:58:51 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=0
2026-12-01 11:00:20 UTC  CROP  P01 P01_c01.jpg scan_box=1149,75,1321,183 size=700x440
2026-12-01 11:00:22 UTC  CROP  P02 P02_c01.jpg scan_box=438,199,869,327 size=700x208 on=page.jpg
2026-12-01 11:00:29 UTC  CROP  P02 P02_c02.jpg scan_box=993,191,1416,435 size=700x404 on=page.jpg
2026-12-01 11:00:35 UTC  CROP  P03 P03_c01.jpg scan_box=283,450,798,620 size=700x231
2026-12-01 11:00:40 UTC  CROP  P04 P04_c01.jpg scan_box=988,466,1322,553 size=700x182
2026-12-01 11:00:44 UTC  CROP  P05 P05_c01.jpg scan_box=701,642,1276,830 size=700x229 on=page.jpg
2026-12-01 11:00:49 UTC  CROP  P05 P05_c02.jpg scan_box=466,821,1169,1025 size=700x203 on=page.jpg
2026-12-01 11:00:52 UTC  CROP  P06 P06_c01.jpg scan_box=550,1186,970,1381 size=700x325
2026-12-01 11:00:55 UTC  CROP  P06 P06_c02.jpg scan_box=1012,1268,1130,1353 size=700x504
2026-12-01 11:00:58 UTC  CROP  P07 P07_c01.jpg scan_box=640,1578,951,1701 size=700x277
2026-12-01 11:01:01 UTC  CROP  P08 P08_c01.jpg scan_box=1373,1515,1593,1585 size=700x223
2026-12-01 11:01:04 UTC  CROP  P11 P11_c01.jpg scan_box=1360,1594,1653,1704 size=700x263
2026-12-01 11:01:10 UTC  CROP  P12 P12_c01.jpg scan_box=881,1735,1236,1866 size=700x258
2026-12-01 11:01:20 UTC  CROP  P13 P13_c01.jpg scan_box=644,1916,974,2010 size=700x199
2026-12-01 11:01:25 UTC  CROP  P14 P14_c01.jpg scan_box=245,2057,596,2161 size=700x207
2026-12-01 11:01:33 UTC  CROP  P15 P15_c01.jpg scan_box=990,2098,1387,2307 size=700x369
2026-12-01 11:01:43 UTC  CROP  P16 P16_c01.jpg scan_box=1280,490,1679,925 size=642x700 on=page.jpg
2026-12-01 11:02:45 UTC  CROP  P05 P05_c03.jpg scan_box=1144,773,1671,1009 size=700x313 on=page.jpg
2026-12-01 11:02:45 UTC  CROP  P15 P15_c02.jpg scan_box=1174,2081,1641,2244 size=700x244
2026-12-01 11:02:46 UTC  CROP  P15 P15_c03.jpg scan_box=253,2132,906,2297 size=700x177
2026-12-01 11:02:46 UTC  CROP  P16 P16_c02.jpg scan_box=1363,765,1675,1069 size=700x682 on=page.jpg
2026-12-01 11:02:46 UTC  CROP  P10 P10_c01.jpg scan_box=877,1668,1187,1752 size=700x190
2026-12-01 11:05:22 UTC  READINGS  places=16 letters=28 seen_sha256=485e5198391e52ae7e40ee60f06e05f3136d97231476d692edf88bb3359f9062
2026-12-01 11:07:24 UTC  APPLY  places=16 changed=9 page_sha256=41bc81e3a06a6c14b28d506fb3fb53149ebc5539ef8ac1bee0ff9f751901ea69 answers_sha256=c940dd73fc490a4d060e59b95911330f2a910cca7b2e8226c4a39fc491803792 unknown_commands=0
2026-12-01 11:07:25 UTC  DONE  all conditions hold
2026-12-01 11:07:46 UTC  APPLY  places=16 changed=9 page_sha256=6948b9fff0639850214fb4bc71907f5c9dc899abcbabbb0ada7a51529bcf6864 answers_sha256=e496f30fc45a676d322b3c36bf366b9778d347a9339ecbb7cca0c6d4a3d9c533 unknown_commands=0
2026-12-01 11:07:46 UTC  DONE  all conditions hold
2026-12-01 15:36:58 UTC  DONE  all conditions hold
```
