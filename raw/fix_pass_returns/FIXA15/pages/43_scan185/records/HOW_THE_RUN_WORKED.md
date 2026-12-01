# How the run worked: FIXA15_43_185

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA15_43_185

Page: cote 43, scan 185. Written by tools/done.py from out/progress.log, 2026-12-01 11:20:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:57:21 UTC  PLACES  places=9 pictures=2 his=0 placed_by_map=9
2026-12-01 10:57:37 UTC  CROP  P01 P01_c01.jpg scan_box=259,61,390,174 size=700x604
2026-12-01 10:57:37 UTC  CROP  P01 P01_c02.jpg scan_box=476,68,719,174 size=700x305
2026-12-01 10:57:37 UTC  CROP  P01 P01_c03.jpg scan_box=636,243,950,353 size=700x245
2026-12-01 10:57:37 UTC  CROP  P02 P02_c01.jpg scan_box=531,393,749,507 size=700x366
2026-12-01 10:57:37 UTC  CROP  P02 P02_c02.jpg scan_box=795,398,996,530 size=700x460
2026-12-01 10:57:37 UTC  CROP  P03 P03_c01.jpg scan_box=572,522,670,616 size=700x671
2026-12-01 10:57:46 UTC  CROP  P04 P04_c01.jpg scan_box=1201,51,1417,133 size=700x266
2026-12-01 10:57:46 UTC  CROP  P05 P05_c01.jpg scan_box=1213,193,1645,296 size=700x167
2026-12-01 10:57:46 UTC  CROP  P06 P06_c01.jpg scan_box=1244,306,1626,414 size=700x198
2026-12-01 10:57:46 UTC  CROP  P07 P07_c01.jpg scan_box=1322,443,1680,541 size=700x192
2026-12-01 10:57:46 UTC  CROP  P08 P08_c01.jpg scan_box=1237,549,1393,630 size=700x363 on=G02
2026-12-01 10:57:46 UTC  CROP  P09 P09_c01.jpg scan_box=1115,702,2122,893 size=700x133
2026-12-01 10:57:58 UTC  CROP  P09 P09_c02.jpg scan_box=371,876,1054,989 size=700x116
2026-12-01 10:57:58 UTC  CROP  P09 P09_c03.jpg scan_box=1180,912,2093,1024 size=700x86
2026-12-01 10:57:58 UTC  CROP  P09 P09_c04.jpg scan_box=474,1045,1689,1143 size=700x56
2026-12-01 10:57:59 UTC  CROP  P09 P09_c05.jpg scan_box=1431,794,2104,926 size=700x137
2026-12-01 10:57:59 UTC  CROP  P09 P09_c06.jpg scan_box=517,1144,1454,1264 size=700x90
2026-12-01 10:58:21 UTC  READINGS  places=9 letters=18 seen_sha256=499d9674cd5c002e056029d161c3f6ee7ad6ec45f461f956916ceb63f72dd043
2026-12-01 10:58:28 UTC  CROP  P09 P09_c07.jpg scan_box=383,687,1008,829 size=700x159
2026-12-01 10:58:28 UTC  CROP  P09 P09_c08.jpg scan_box=1431,800,1836,890 size=700x156
2026-12-01 10:58:29 UTC  CROP  P09 P09_c09.jpg scan_box=1837,809,2108,918 size=700x282
2026-12-01 10:58:29 UTC  CROP  P09 P09_c10.jpg scan_box=473,1040,1305,1144 size=700x88
2026-12-01 10:58:29 UTC  CROP  P09 P09_c11.jpg scan_box=1154,1144,2131,1241 size=700x69
2026-12-01 10:58:29 UTC  CROP  P01 P01_c04.jpg scan_box=473,121,563,154 size=700x257
2026-12-01 10:58:44 UTC  CROP  P08 P08_c02.jpg scan_box=1229,547,1677,646 size=700x155 on=G02
2026-12-01 10:59:19 UTC  APPLY  places=9 changed=5 page_sha256=96f185a26febc954f3ee9677097fe4279c01aef38fb9650e82ca4575dfbc32d8 answers_sha256=9aabcf3bc2f175c45272f199f8f1ba903368c0728c6b6a3a071a500ee6b03a3e unknown_commands=0
2026-12-01 10:59:27 UTC  DONE  all conditions hold
2026-12-01 11:20:11 UTC  DONE  all conditions hold
```
