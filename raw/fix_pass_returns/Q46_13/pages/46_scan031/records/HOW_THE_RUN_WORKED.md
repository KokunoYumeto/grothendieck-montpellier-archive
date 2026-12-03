# How the run worked: Q46_13_46_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_13_46_031

Page: cote 46, scan 31. Written by tools/done.py from out/progress.log, 2026-12-03 14:31:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:23:02 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=14
2026-12-03 14:24:19 UTC  CROP  P01 P01_c01.jpg scan_box=278,94,407,179 size=700x461
2026-12-03 14:24:19 UTC  CROP  P02 P02_c01.jpg scan_box=1115,94,1337,186 size=700x290
2026-12-03 14:24:20 UTC  CROP  P05 P05_c01.jpg scan_box=702,468,972,560 size=700x239
2026-12-03 14:24:20 UTC  CROP  P06 P06_c01.jpg scan_box=724,668,974,767 size=700x277
2026-12-03 14:24:20 UTC  CROP  P07 P07_c01.jpg scan_box=279,827,373,875 size=700x357
2026-12-03 14:24:20 UTC  CROP  P08 P08_c01.jpg scan_box=526,897,680,1005 size=700x491 on=G03
2026-12-03 14:24:20 UTC  CROP  P08 P08_c02.jpg scan_box=737,892,1097,997 size=700x204 on=G03
2026-12-03 14:24:20 UTC  CROP  P09 P09_c01.jpg scan_box=534,1150,1108,1383 size=700x284
2026-12-03 14:24:20 UTC  CROP  P10 P10_c01.jpg scan_box=507,1757,1000,1847 size=700x128
2026-12-03 14:24:20 UTC  CROP  P11 P11_c01.jpg scan_box=633,1835,1031,1900 size=700x114
2026-12-03 14:24:21 UTC  CROP  P13 P13_c01.jpg scan_box=882,1889,1270,1955 size=700x119
2026-12-03 14:24:21 UTC  CROP  P14 P14_c01.jpg scan_box=823,1921,1051,2028 size=700x329
2026-12-03 14:24:21 UTC  CROP  P14 P14_c02.jpg scan_box=978,2006,1231,2121 size=700x318
2026-12-03 14:24:21 UTC  CROP  X01 X01_c01.jpg scan_box=436,268,988,369 size=700x128 on=G01
2026-12-03 14:24:21 UTC  CROP  X02 X02_c01.jpg scan_box=419,368,797,441 size=700x135 on=G01
2026-12-03 14:24:21 UTC  CROP  X03 X03_c01.jpg scan_box=96,548,334,734 size=700x547 on=G02
2026-12-03 14:26:18 UTC  READINGS  places=11 letters=21 seen_sha256=c2691cd0735d1b05d49efb773f93def33a7bed25ae24eb5fd644aa356cc5526d
2026-12-03 14:28:49 UTC  CROP  X04 X04_c01.jpg scan_box=25,1924,274,2103 size=700x503 on=G04
2026-12-03 14:31:55 UTC  APPLY  places=11 changed=13 page_sha256=fbac558f5b0a5b27a074b2b3954028cde87b29da2c6836952be19f7067891924 answers_sha256=93c26f5cef9b83a2c82bb3458f9d1cbadfa6dd9776d669e899729a8ec828c1f1 unknown_commands=0
2026-12-03 14:31:55 UTC  DONE  all conditions hold
```
