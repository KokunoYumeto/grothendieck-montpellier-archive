# How the run worked: Q158_05_158_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_05_158_027

Page: cote 158, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 12:23:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:02:52 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=11
2026-12-02 12:04:04 UTC  CROP  P03 P03_c01.jpg scan_box=314,1104,752,1260 size=700x249
2026-12-02 12:04:04 UTC  CROP  P04 P04_c01.jpg scan_box=1003,1169,1408,1270 size=700x175
2026-12-02 12:04:05 UTC  CROP  P06 P06_c01.jpg scan_box=1252,1241,1623,1337 size=700x181
2026-12-02 12:04:05 UTC  CROP  P07 P07_c01.jpg scan_box=300,1438,691,1640 size=700x362
2026-12-02 12:04:05 UTC  CROP  P08 P08_c01.jpg scan_box=1028,1447,1477,1615 size=700x262
2026-12-02 12:04:05 UTC  CROP  P08 P08_c02.jpg scan_box=1419,1389,1669,1578 size=700x529
2026-12-02 12:04:06 UTC  CROP  P10 P10_c01.jpg scan_box=402,1730,646,1839 size=700x313
2026-12-02 12:04:06 UTC  CROP  P11 P11_c01.jpg scan_box=656,1746,901,1954 size=700x594 on=page.jpg
2026-12-02 12:04:06 UTC  CROP  P01 P01_c01.jpg scan_box=276,135,1033,264 size=700x119 on=page.jpg
2026-12-02 12:05:33 UTC  CROP  P06 P06_c02.jpg scan_box=1510,1253,1620,1341 size=700x560
2026-12-02 12:05:33 UTC  CROP  P09 P09_c01.jpg scan_box=570,1670,770,1732 size=700x217 on=G04
2026-12-02 12:06:17 UTC  READINGS  places=7 letters=14 seen_sha256=0d32906365535d09937749de7a5a7b59276a7318ef8a9a6e901423a7e73b0b65
2026-12-02 12:08:01 UTC  APPLY  places=7 changed=1 page_sha256=71ee4c6de26250089ff16ae4d467b1a81196ec9cfc5bca915cba6d05250f10e2 answers_sha256=84677ce35164affcbb3824f6c03b37a3ff2c9f278d418caed4212d39bcecbf10 unknown_commands=0
2026-12-02 12:08:01 UTC  DONE  all conditions hold
2026-12-02 12:23:14 UTC  DONE  all conditions hold
```
