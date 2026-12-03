# How the run worked: Q57_05_57_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_05_57_046

Page: cote 57, scan 46. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:09:30 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=34
2026-12-03 15:10:34 UTC  CROP  P01 P01_c01.jpg scan_box=521,30,595,81 size=700x482
2026-12-03 15:10:35 UTC  CROP  P02 P02_c01.jpg scan_box=829,19,1432,77 size=700x67
2026-12-03 15:10:35 UTC  CROP  P03 P03_c01.jpg scan_box=979,51,1325,114 size=700x127
2026-12-03 15:10:36 UTC  CROP  P06 P06_c01.jpg scan_box=961,94,1058,161 size=700x484
2026-12-03 15:10:36 UTC  CROP  P08 P08_c01.jpg scan_box=1497,113,1634,172 size=700x301
2026-12-03 15:10:37 UTC  CROP  P09 P09_c01.jpg scan_box=358,184,910,247 size=700x80
2026-12-03 15:10:37 UTC  CROP  P10 P10_c01.jpg scan_box=1013,280,1413,363 size=700x145
2026-12-03 15:10:38 UTC  CROP  P13 P13_c01.jpg scan_box=977,349,1115,434 size=700x431
2026-12-03 15:10:38 UTC  CROP  P14 P14_c01.jpg scan_box=386,458,473,534 size=700x611
2026-12-03 15:10:39 UTC  CROP  P15 P15_c01.jpg scan_box=1291,459,1422,540 size=700x433
2026-12-03 15:10:39 UTC  CROP  P16 P16_c01.jpg scan_box=367,548,575,634 size=700x289
2026-12-03 15:10:40 UTC  CROP  P19 P19_c01.jpg scan_box=787,782,943,848 size=700x296
2026-12-03 15:10:40 UTC  CROP  P22 P22_c01.jpg scan_box=405,866,725,975 size=700x238
2026-12-03 15:10:41 UTC  CROP  P22 P22_c02.jpg scan_box=1036,869,1300,981 size=700x297
2026-12-03 15:10:41 UTC  CROP  P25 P25_c01.jpg scan_box=403,1249,632,1347 size=700x300
2026-12-03 15:10:42 UTC  CROP  P26 P26_c01.jpg scan_box=597,1422,697,1486 size=700x448
2026-12-03 15:10:42 UTC  CROP  P28 P28_c01.jpg scan_box=1084,1463,1416,1556 size=700x196
2026-12-03 15:10:43 UTC  CROP  P29 P29_c01.jpg scan_box=1530,1505,1659,1586 size=700x440
2026-12-03 15:10:43 UTC  CROP  P33 P33_c01.jpg scan_box=1129,1750,1560,1836 size=700x140
2026-12-03 15:11:53 UTC  READINGS  places=18 letters=35 seen_sha256=d51983f9b10f26e3b2c7e5d1b6379ac440ad1550208e5b975a9c980a488a84ee
2026-12-03 15:13:01 UTC  CROP  P03 P03_c02.jpg scan_box=1129,58,1206,105 size=700x427
2026-12-03 15:13:02 UTC  CROP  P22 P22_c03.jpg scan_box=750,881,840,962 size=700x630
2026-12-03 15:14:05 UTC  APPLY  places=18 changed=8 page_sha256=113e421823a60701546ab5ecf808af16807071bc488c2955f506bad4724b8162 answers_sha256=9004ab39832cc1b8b33baa92e5e822996fb516cc55d34f9c91061c518858eef7 unknown_commands=0
2026-12-03 15:14:06 UTC  DONE  all conditions hold
2026-12-03 15:26:23 UTC  DONE  all conditions hold
```
