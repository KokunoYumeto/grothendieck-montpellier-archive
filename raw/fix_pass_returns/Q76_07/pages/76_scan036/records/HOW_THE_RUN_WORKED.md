# How the run worked: Q76_07_76_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_07_76_036

Page: cote 76, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 12:20:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:45 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=41
2026-12-02 11:41:40 UTC  CROP  P01 P01_c01.jpg scan_box=15,50,114,114 size=700x453
2026-12-02 11:41:41 UTC  CROP  P02 P02_c01.jpg scan_box=247,97,488,169 size=700x209
2026-12-02 11:41:41 UTC  CROP  P03 P03_c01.jpg scan_box=537,99,644,173 size=700x484
2026-12-02 11:41:41 UTC  CROP  P05 P05_c01.jpg scan_box=1306,113,1458,197 size=700x387
2026-12-02 11:41:42 UTC  CROP  P06 P06_c01.jpg scan_box=828,206,901,279 size=700x700
2026-12-02 11:41:42 UTC  CROP  P09 P09_c01.jpg scan_box=636,339,911,508 size=700x430
2026-12-02 11:41:42 UTC  CROP  P11 P11_c01.jpg scan_box=820,527,987,592 size=700x272
2026-12-02 11:41:43 UTC  CROP  P13 P13_c01.jpg scan_box=1134,601,1302,677 size=700x317
2026-12-02 11:41:43 UTC  CROP  P14 P14_c01.jpg scan_box=298,617,556,690 size=700x198
2026-12-02 11:41:43 UTC  CROP  P15 P15_c01.jpg scan_box=385,666,608,741 size=700x235
2026-12-02 11:41:44 UTC  CROP  P17 P17_c01.jpg scan_box=1484,687,1600,752 size=700x392
2026-12-02 11:41:44 UTC  CROP  P21 P21_c01.jpg scan_box=1500,759,1591,823 size=700x492
2026-12-02 11:41:44 UTC  CROP  P23 P23_c01.jpg scan_box=342,909,512,973 size=700x264
2026-12-02 11:41:45 UTC  CROP  P24 P24_c01.jpg scan_box=873,1019,1665,1173 size=700x136
2026-12-02 11:41:45 UTC  CROP  P26 P26_c01.jpg scan_box=1508,1266,1651,1331 size=700x318
2026-12-02 11:41:45 UTC  CROP  P27 P27_c01.jpg scan_box=324,1234,467,1285 size=700x250
2026-12-02 11:41:45 UTC  CROP  P30 P30_c01.jpg scan_box=950,1299,1035,1366 size=700x552
2026-12-02 11:41:46 UTC  CROP  P31 P31_c01.jpg scan_box=413,1401,505,1471 size=700x533
2026-12-02 11:41:46 UTC  CROP  P34 P34_c01.jpg scan_box=1285,1410,1465,1486 size=700x296
2026-12-02 11:41:46 UTC  CROP  P35 P35_c01.jpg scan_box=427,1488,738,1559 size=700x160
2026-12-02 11:41:46 UTC  CROP  P39 P39_c01.jpg scan_box=821,2108,1051,2198 size=700x274
2026-12-02 11:41:46 UTC  CROP  P42 P42_c01.jpg scan_box=1156,16,1664,119 size=700x142 on=G01
2026-12-02 11:43:19 UTC  READINGS  places=23 letters=45 seen_sha256=46e451ec18e63368527fef020b280a628bd5ac8a120cdbe884ac3214ef2570ec
2026-12-02 11:44:33 UTC  CROP  P35 P35_c02.jpg scan_box=742,1486,1123,1560 size=700x136
2026-12-02 11:44:33 UTC  CROP  P41 P41_c01.jpg scan_box=771,2275,1470,2347 size=700x72 on=G07
2026-12-02 11:44:34 UTC  CROP  P36 P36_c01.jpg scan_box=235,1628,1533,1788 size=700x86 on=page.jpg
2026-12-02 11:46:46 UTC  APPLY  places=23 changed=8 page_sha256=f7424b0fb7c03bf8216ef6ac6ee61c86f00e5b5002bca255b5714ff087569a18 answers_sha256=8762856b3971ba4ea20b107a0ca4b4191d204d9da60329e3eaf5c0770424fb7c unknown_commands=0
2026-12-02 11:46:46 UTC  DONE  all conditions hold
2026-12-02 12:20:36 UTC  DONE  all conditions hold
```
