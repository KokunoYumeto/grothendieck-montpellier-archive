# How the run worked: P79_33_79_287

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_33_79_287

Page: cote 79, scan 287. Written by tools/done.py from out/progress.log, 2026-12-02 08:18:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:43:42 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=11
2026-12-02 07:59:01 UTC  CROP  P01 P01_c01.jpg scan_box=350,45,633,163 size=700x292
2026-12-02 07:59:02 UTC  CROP  P02 P02_c01.jpg scan_box=264,533,685,684 size=700x251
2026-12-02 07:59:02 UTC  CROP  P02 P02_c02.jpg scan_box=365,314,530,428 size=700x484
2026-12-02 07:59:02 UTC  CROP  P03 P03_c01.jpg scan_box=744,304,1053,612 size=700x698
2026-12-02 07:59:02 UTC  CROP  P04 P04_c01.jpg scan_box=1004,538,1378,751 size=700x399 on=G01
2026-12-02 07:59:02 UTC  CROP  P05 P05_c01.jpg scan_box=504,698,698,806 size=700x390
2026-12-02 07:59:02 UTC  CROP  P06 P06_c01.jpg scan_box=306,954,574,1096 size=700x371
2026-12-02 07:59:02 UTC  CROP  P06 P06_c02.jpg scan_box=709,971,1060,1083 size=700x223
2026-12-02 07:59:03 UTC  CROP  P06 P06_c03.jpg scan_box=1065,948,1419,1128 size=700x356
2026-12-02 07:59:03 UTC  CROP  P07 P07_c01.jpg scan_box=491,1255,637,1379 size=700x595
2026-12-02 07:59:03 UTC  CROP  P07 P07_c02.jpg scan_box=762,1175,849,1262 size=700x700
2026-12-02 07:59:03 UTC  CROP  P08 P08_c01.jpg scan_box=402,1411,772,1521 size=700x208
2026-12-02 07:59:03 UTC  CROP  P09 P09_c01.jpg scan_box=744,1592,864,1802 size=400x700
2026-12-02 07:59:03 UTC  CROP  P10 P10_c01.jpg scan_box=1032,1498,1410,1624 size=700x233
2026-12-02 07:59:03 UTC  CROP  P10 P10_c02.jpg scan_box=1228,1611,1652,1744 size=700x220
2026-12-02 07:59:04 UTC  CROP  P10 P10_c03.jpg scan_box=1005,1789,1429,1898 size=700x180
2026-12-02 07:59:04 UTC  CROP  P11 P11_c01.jpg scan_box=225,1958,560,2076 size=700x247
2026-12-02 07:59:04 UTC  CROP  P11 P11_c02.jpg scan_box=583,2089,1010,2251 size=700x266
2026-12-02 08:00:40 UTC  READINGS  places=11 letters=22 seen_sha256=faa13c8b752e1452f612161eabd2381e08cf224674fa29e7801b2544604467cc
2026-12-02 08:03:24 UTC  CROP  P10 P10_c04.jpg scan_box=1036,1932,1206,2045 size=700x465
2026-12-02 08:04:54 UTC  APPLY  places=11 changed=9 page_sha256=ac38d5b119c1e4fe530a6a6bfd1946c66441f2dd5702c0ebaaec35706d00c7c6 answers_sha256=fa194631d201e2368d9fc494adb61a333e629998ce7945b531bb5e78008d3472 unknown_commands=0
2026-12-02 08:04:54 UTC  DONE  all conditions hold
2026-12-02 08:16:49 UTC  DONE  all conditions hold
2026-12-02 08:18:00 UTC  DONE  all conditions hold
```
