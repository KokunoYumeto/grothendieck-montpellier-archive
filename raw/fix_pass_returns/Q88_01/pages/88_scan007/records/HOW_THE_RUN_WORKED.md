# How the run worked: Q88_01_88_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q88_01_88_007

Page: cote 88, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:00:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 5 |

Flags (out/flags.tsv): 7.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:48:30 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=24
2026-12-02 11:50:56 UTC  CROP  P02 P02_c01.jpg scan_box=692,20,993,135 size=700x267
2026-12-02 11:50:56 UTC  CROP  P03 P03_c01.jpg scan_box=1026,43,1195,165 size=700x505
2026-12-02 11:50:56 UTC  CROP  P04 P04_c01.jpg scan_box=460,181,579,283 size=700x600
2026-12-02 11:50:56 UTC  CROP  P06 P06_c01.jpg scan_box=1375,312,1529,399 size=700x395
2026-12-02 11:50:56 UTC  CROP  P07 P07_c01.jpg scan_box=831,402,1153,515 size=700x246
2026-12-02 11:50:57 UTC  CROP  P08 P08_c01.jpg scan_box=435,530,726,628 size=700x236
2026-12-02 11:50:57 UTC  CROP  P09 P09_c01.jpg scan_box=515,603,609,669 size=700x491
2026-12-02 11:50:57 UTC  CROP  P10 P10_c01.jpg scan_box=1124,696,1261,765 size=700x353
2026-12-02 11:50:57 UTC  CROP  P10 P10_c02.jpg scan_box=1369,692,1574,775 size=700x283
2026-12-02 11:50:57 UTC  CROP  P10 P10_c03.jpg scan_box=770,700,898,769 size=700x377
2026-12-02 11:50:57 UTC  CROP  P11 P11_c01.jpg scan_box=616,657,833,748 size=700x294
2026-12-02 11:50:58 UTC  CROP  P12 P12_c01.jpg scan_box=870,654,1019,732 size=700x366
2026-12-02 11:50:58 UTC  CROP  P13 P13_c01.jpg scan_box=1305,754,1480,832 size=700x312
2026-12-02 11:50:58 UTC  CROP  P14 P14_c01.jpg scan_box=692,831,873,904 size=700x282
2026-12-02 11:50:58 UTC  CROP  P15 P15_c01.jpg scan_box=938,890,1035,958 size=700x491
2026-12-02 11:50:58 UTC  CROP  P16 P16_c01.jpg scan_box=1046,888,1138,973 size=700x647
2026-12-02 11:50:58 UTC  CROP  P17 P17_c01.jpg scan_box=346,1042,505,1138 size=700x423
2026-12-02 11:50:59 UTC  CROP  P18 P18_c01.jpg scan_box=1192,1286,1381,1426 size=700x519
2026-12-02 11:50:59 UTC  CROP  P18 P18_c02.jpg scan_box=1344,1168,1606,1261 size=700x248
2026-12-02 11:50:59 UTC  CROP  P20 P20_c01.jpg scan_box=298,1557,792,1646 size=700x126
2026-12-02 11:50:59 UTC  CROP  P22 P22_c01.jpg scan_box=524,1675,823,1755 size=700x187
2026-12-02 11:50:59 UTC  CROP  P24 P24_c01.jpg scan_box=783,1856,1121,1995 size=700x288
2026-12-02 11:50:59 UTC  CROP  P24 P24_c02.jpg scan_box=788,2004,1318,2105 size=700x133
2026-12-02 11:51:00 UTC  CROP  P24 P24_c03.jpg scan_box=994,2095,1437,2206 size=700x175
2026-12-02 11:52:31 UTC  READINGS  places=19 letters=37 seen_sha256=bd3123d04c8cdc69842727ddce9d0d2286f372825679cbd248e34a5f2d588587
2026-12-02 11:56:31 UTC  APPLY  places=19 changed=4 page_sha256=3ad9ecc1b7c1dd3a98a3537d1f7b9bbce44d225a4b9d5816df97c307b7468d70 answers_sha256=fecb4fd009fbfaf6a4f1f395cd7b3f6979db162fc231e60afadadd7130cd1ec6 unknown_commands=0
2026-12-02 11:56:31 UTC  DONE  all conditions hold
2026-12-02 12:00:53 UTC  DONE  all conditions hold
```
