# How the run worked: Q100_03_100_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_03_100_013

Page: cote 100, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 13:16:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:00:34 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=36
2026-12-02 13:02:21 UTC  CROP  P02 P02_c01.jpg scan_box=672,114,873,196 size=700x286
2026-12-02 13:02:21 UTC  CROP  P03 P03_c01.jpg scan_box=1314,114,1411,188 size=700x534
2026-12-02 13:02:21 UTC  CROP  P05 P05_c01.jpg scan_box=252,326,342,386 size=700x467
2026-12-02 13:02:21 UTC  CROP  P06 P06_c01.jpg scan_box=475,283,626,348 size=700x301
2026-12-02 13:02:21 UTC  CROP  P08 P08_c01.jpg scan_box=697,476,777,530 size=700x472
2026-12-02 13:02:22 UTC  CROP  P09 P09_c01.jpg scan_box=976,411,1196,515 size=700x331
2026-12-02 13:02:22 UTC  CROP  P11 P11_c01.jpg scan_box=829,521,974,605 size=700x406
2026-12-02 13:02:22 UTC  CROP  P14 P14_c01.jpg scan_box=681,724,867,846 size=700x459
2026-12-02 13:02:22 UTC  CROP  P20 P20_c01.jpg scan_box=555,931,725,1016 size=700x350
2026-12-02 13:02:22 UTC  CROP  P22 P22_c01.jpg scan_box=248,1062,715,1155 size=700x139
2026-12-02 13:02:23 UTC  CROP  P24 P24_c01.jpg scan_box=1006,1109,1142,1187 size=700x401
2026-12-02 13:02:23 UTC  CROP  P24 P24_c02.jpg scan_box=1374,1062,1678,1175 size=700x260
2026-12-02 13:02:24 UTC  CROP  P28 P28_c01.jpg scan_box=708,1508,1384,1624 size=700x120
2026-12-02 13:02:24 UTC  CROP  P32 P32_c01.jpg scan_box=1120,1686,1213,1799 size=576x700
2026-12-02 13:02:24 UTC  CROP  P34 P34_c01.jpg scan_box=956,1804,1305,1905 size=700x203
2026-12-02 13:02:24 UTC  CROP  P35 P35_c01.jpg scan_box=1353,1768,1547,1859 size=700x328
2026-12-02 13:02:24 UTC  CROP  P36 P36_c01.jpg scan_box=1289,2006,1431,2097 size=700x449
2026-12-02 13:02:25 UTC  CROP  P37 P37_c01.jpg scan_box=131,1345,436,1530 size=700x425 on=G03
2026-12-02 13:02:25 UTC  CROP  P38 P38_c01.jpg scan_box=64,2056,314,2205 size=700x417 on=G03
2026-12-02 13:03:14 UTC  CROP  P34 P34_c02.jpg scan_box=862,1840,1045,1930 size=700x344
2026-12-02 13:03:14 UTC  CROP  P36 P36_c02.jpg scan_box=1278,1953,1414,2042 size=700x458
2026-12-02 13:04:19 UTC  READINGS  places=18 letters=31 seen_sha256=3fd58bf4b5ee50f382cf6ae3f619b1997e71242f3b0a847ca0e890cf7693a479
2026-12-02 13:10:04 UTC  APPLY  places=18 changed=9 page_sha256=d2c2b95db238758df0208f96a31877435af510cac3723d12422e36c3d77c34a9 answers_sha256=0d75ad05635b863507749a39ab00a698539fd87801415c0f506166f646a72e2a unknown_commands=0
2026-12-02 13:10:04 UTC  DONE  all conditions hold
2026-12-02 13:13:26 UTC  APPLY  places=18 changed=9 page_sha256=d2c2b95db238758df0208f96a31877435af510cac3723d12422e36c3d77c34a9 answers_sha256=22ff6a882b1ce5d326b2188bb5d2efe297105dc43481efe58d80b3375fcb25fc unknown_commands=0
2026-12-02 13:13:26 UTC  DONE  all conditions hold
2026-12-02 13:16:19 UTC  DONE  all conditions hold
```
