# How the run worked: Q85_05_85_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_05_85_026

Page: cote 85, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 12:35:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:44 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=29
2026-12-02 11:46:16 UTC  CROP  P05 P05_c01.jpg scan_box=543,242,760,329 size=700x281
2026-12-02 11:46:16 UTC  CROP  P08 P08_c01.jpg scan_box=984,445,1659,587 size=700x147
2026-12-02 11:46:16 UTC  CROP  P08 P08_c02.jpg scan_box=357,512,819,576 size=700x97
2026-12-02 11:46:17 UTC  CROP  P09 P09_c01.jpg scan_box=1315,572,1466,634 size=700x287
2026-12-02 11:46:17 UTC  CROP  P10 P10_c01.jpg scan_box=485,702,579,778 size=700x566
2026-12-02 11:46:17 UTC  CROP  P11 P11_c01.jpg scan_box=531,809,659,881 size=700x394
2026-12-02 11:46:17 UTC  CROP  P17 P17_c01.jpg scan_box=650,1086,1005,1175 size=700x175
2026-12-02 11:46:17 UTC  CROP  P17 P17_c02.jpg scan_box=1261,1100,1576,1201 size=700x224
2026-12-02 11:46:18 UTC  CROP  P19 P19_c01.jpg scan_box=1318,1198,1645,1280 size=700x176
2026-12-02 11:46:18 UTC  CROP  P20 P20_c01.jpg scan_box=519,1325,609,1387 size=700x482
2026-12-02 11:46:18 UTC  CROP  P21 P21_c01.jpg scan_box=620,1414,734,1490 size=700x467
2026-12-02 11:46:18 UTC  CROP  P22 P22_c01.jpg scan_box=888,1644,1057,1729 size=700x352
2026-12-02 11:46:19 UTC  CROP  P23 P23_c01.jpg scan_box=700,1802,1268,1863 size=700x75
2026-12-02 11:46:19 UTC  CROP  P24 P24_c01.jpg scan_box=1199,1871,1515,1944 size=700x162 on=G06
2026-12-02 11:46:19 UTC  CROP  P25 P25_c01.jpg scan_box=276,1899,729,2036 size=700x212
2026-12-02 11:46:19 UTC  CROP  P26 P26_c01.jpg scan_box=594,1954,887,2006 size=700x124
2026-12-02 11:46:20 UTC  CROP  P28 P28_c01.jpg scan_box=470,2234,630,2292 size=700x254
2026-12-02 11:47:51 UTC  READINGS  places=16 letters=31 seen_sha256=31afb210eee5a001677ef08f190aa0e8655f7776eea361c07d16ca097173b178
2026-12-02 11:48:58 UTC  CROP  P30 P30_c01.jpg scan_box=986,455,1218,530 size=700x226 on=G02
2026-12-02 11:48:59 UTC  CROP  P30 P30_c02.jpg scan_box=1474,530,1660,599 size=700x260 on=G02
2026-12-02 11:50:00 UTC  CROP  P30 P30_c03.jpg scan_box=1428,149,1588,248 size=700x433 on=G01
2026-12-02 11:51:55 UTC  APPLY  places=16 changed=7 page_sha256=994bee733465c4117b356b38cef1c80de8b955d1191567ec23eb2ccd68dbfff7 answers_sha256=3fb2c8441deb9eb83fed27f07a4c9ddd519c350c12f915c889b0c07c8b956870 unknown_commands=0
2026-12-02 11:51:55 UTC  DONE  all conditions hold
2026-12-02 12:35:10 UTC  DONE  all conditions hold
```
