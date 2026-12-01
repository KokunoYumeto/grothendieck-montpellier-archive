# How the run worked: FIXS10_34_072

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS10_34_072

Page: cote 34, scan 72. Written by tools/done.py from out/progress.log, 2026-12-01 15:21:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:08:21 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=0
2026-12-01 11:09:49 UTC  CROP  P01 P01_c01.jpg scan_box=247,38,480,137 size=700x297 on=page.jpg
2026-12-01 11:09:50 UTC  CROP  P02 P02_c01.jpg scan_box=930,34,1460,152 size=700x156 on=page.jpg
2026-12-01 11:09:52 UTC  CROP  P02 P02_c02.jpg scan_box=1086,49,1342,149 size=700x273 on=page.jpg
2026-12-01 11:09:54 UTC  CROP  P03 P03_c01.jpg scan_box=869,152,1029,259 size=700x468 on=page.jpg
2026-12-01 11:09:55 UTC  CROP  P04 P04_c01.jpg scan_box=1021,152,1235,251 size=700x324 on=page.jpg
2026-12-01 11:09:57 UTC  CROP  P05 P05_c01.jpg scan_box=758,247,930,339 size=700x374 on=page.jpg
2026-12-01 11:09:59 UTC  CROP  P06 P06_c01.jpg scan_box=846,236,1357,335 size=700x136 on=page.jpg
2026-12-01 11:10:00 UTC  CROP  P06 P06_c02.jpg scan_box=953,243,1132,328 size=700x332 on=page.jpg
2026-12-01 11:10:02 UTC  CROP  P07 P07_c01.jpg scan_box=505,342,570,433 size=500x700
2026-12-01 11:10:03 UTC  CROP  P08 P08_c01.jpg scan_box=1030,354,1111,404 size=700x432
2026-12-01 11:10:04 UTC  CROP  P09 P09_c01.jpg scan_box=570,421,695,504 size=700x465
2026-12-01 11:10:05 UTC  CROP  P10 P10_c01.jpg scan_box=870,393,985,498 size=700x639
2026-12-01 11:10:06 UTC  CROP  P11 P11_c01.jpg scan_box=585,584,788,677 size=700x321 on=G02
2026-12-01 11:10:07 UTC  CROP  P12 P12_c01.jpg scan_box=975,579,1254,677 size=700x246 on=G02
2026-12-01 11:10:08 UTC  CROP  P12 P12_c02.jpg scan_box=1057,578,1177,667 size=700x519 on=G02
2026-12-01 11:10:09 UTC  CROP  P13 P13_c01.jpg scan_box=412,703,503,775 size=700x554 on=G02
2026-12-01 11:10:10 UTC  CROP  P14 P14_c01.jpg scan_box=554,708,673,777 size=700x406 on=G02
2026-12-01 11:10:11 UTC  CROP  P15 P15_c01.jpg scan_box=1014,700,1234,773 size=700x232 on=G02
2026-12-01 11:10:12 UTC  CROP  P16 P16_c01.jpg scan_box=1311,688,1617,756 size=700x156 on=G02
2026-12-01 11:10:12 UTC  CROP  P17 P17_c01.jpg scan_box=611,779,896,869 size=700x221
2026-12-01 11:10:13 UTC  CROP  P17 P17_c02.jpg scan_box=899,780,1210,845 size=700x146
2026-12-01 11:10:14 UTC  CROP  P17 P17_c03.jpg scan_box=241,864,610,945 size=700x154
2026-12-01 15:08:57 UTC  PLACES  places=9 pictures=2 his=0 placed_by_map=8
2026-12-01 15:09:45 UTC  CROP  P24 P24_c01.jpg scan_box=19,1847,316,2107 size=700x613 on=page.jpg
2026-12-01 15:09:49 UTC  CROP  P24 P24_c02.jpg scan_box=22,1821,290,1951 size=700x340 on=page.jpg
2026-12-01 15:09:51 UTC  CROP  P24 P24_c03.jpg scan_box=30,1943,282,2088 size=700x403 on=page.jpg
2026-12-01 15:09:53 UTC  CROP  P16 P16_c02.jpg scan_box=1407,672,1621,775 size=700x337 on=G01
2026-12-01 15:10:38 UTC  CROP  P07 P07_c02.jpg scan_box=494,340,560,437 size=476x700
2026-12-01 15:10:39 UTC  CROP  P09 P09_c02.jpg scan_box=575,411,705,495 size=700x452
2026-12-01 15:10:41 UTC  CROP  P14 P14_c02.jpg scan_box=432,703,678,774 size=700x202 on=G01
2026-12-01 15:10:43 UTC  CROP  P15 P15_c02.jpg scan_box=1028,693,1321,779 size=700x205 on=G01
2026-12-01 15:10:45 UTC  CROP  P16 P16_c03.jpg scan_box=1310,697,1476,764 size=700x283 on=G01
2026-12-01 15:10:47 UTC  CROP  P24 P24_c04.jpg scan_box=34,1893,286,2054 size=700x447 on=page.jpg
2026-12-01 15:11:03 UTC  READINGS  places=9 letters=18 seen_sha256=7c8dd838fb8515b5ff99904cbdfe14582e957a7e796cc996173b5a5e5a507907
2026-12-01 15:12:06 UTC  APPLY  places=9 changed=3 page_sha256=52894757eb35dbadb95fbb11055004e3fc36431cc92301bcdad24fd6721dc0d1 answers_sha256=0829603fa1cc3dcbdf402411fb4cacb49673647e9b4a1906dde31130a94489f8 unknown_commands=0
2026-12-01 15:12:32 UTC  CROP  P04 P04_c02.jpg scan_box=956,137,1578,244 size=700x120 on=page.jpg
2026-12-01 15:13:01 UTC  APPLY  places=9 changed=3 page_sha256=1c48c2ec7a8a280a3dbfb944099524611c80c6dced909e410e3d6f51c8a5db2b answers_sha256=1567670fd3b1a97b33d9df3c685cf6d7a5c1ccee4699a68fe2a9bc058de076de unknown_commands=0
2026-12-01 15:13:05 UTC  DONE  all conditions hold
2026-12-01 15:21:32 UTC  DONE  all conditions hold
```
