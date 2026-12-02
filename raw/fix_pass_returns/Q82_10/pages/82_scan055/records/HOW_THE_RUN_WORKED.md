# How the run worked: Q82_10_82_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_10_82_055

Page: cote 82, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 09:22:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:08:01 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=22
2026-12-02 09:09:09 UTC  CROP  P01 P01_c01.jpg scan_box=489,122,807,167 size=700x99
2026-12-02 09:09:10 UTC  CROP  P03 P03_c01.jpg scan_box=690,158,980,228 size=700x169
2026-12-02 09:09:10 UTC  CROP  P04 P04_c01.jpg scan_box=1073,223,1444,299 size=700x143
2026-12-02 09:09:11 UTC  CROP  P05 P05_c01.jpg scan_box=879,299,1157,390 size=700x229
2026-12-02 09:09:11 UTC  CROP  P06 P06_c01.jpg scan_box=323,536,438,607 size=700x432
2026-12-02 09:09:12 UTC  CROP  P07 P07_c01.jpg scan_box=1330,491,1598,573 size=700x214
2026-12-02 09:09:12 UTC  CROP  P08 P08_c01.jpg scan_box=1315,808,1505,883 size=700x276
2026-12-02 09:09:13 UTC  CROP  P10 P10_c01.jpg scan_box=481,1159,612,1240 size=700x433
2026-12-02 09:09:13 UTC  CROP  P11 P11_c01.jpg scan_box=538,1237,634,1366 size=521x700
2026-12-02 09:09:13 UTC  CROP  P11 P11_c02.jpg scan_box=503,1355,771,1481 size=700x329
2026-12-02 09:09:14 UTC  CROP  P12 P12_c01.jpg scan_box=1141,1597,1435,1730 size=700x317
2026-12-02 09:09:14 UTC  CROP  P13 P13_c01.jpg scan_box=612,1755,714,1841 size=700x590
2026-12-02 09:09:15 UTC  CROP  P14 P14_c01.jpg scan_box=1266,1731,1438,1812 size=700x330
2026-12-02 09:09:15 UTC  CROP  P16 P16_c01.jpg scan_box=298,1957,399,2102 size=488x700
2026-12-02 09:09:15 UTC  CROP  P17 P17_c01.jpg scan_box=912,1926,1290,2046 size=700x222
2026-12-02 09:09:16 UTC  CROP  P18 P18_c01.jpg scan_box=446,2013,841,2175 size=700x287
2026-12-02 09:09:16 UTC  CROP  P19 P19_c01.jpg scan_box=1328,2052,1623,2126 size=700x176
2026-12-02 09:09:17 UTC  CROP  P20 P20_c01.jpg scan_box=287,2147,527,2222 size=700x219
2026-12-02 09:09:17 UTC  CROP  P21 P21_c01.jpg scan_box=500,2124,872,2209 size=700x160
2026-12-02 09:09:18 UTC  CROP  P22 P22_c01.jpg scan_box=317,2190,999,2323 size=700x137
2026-12-02 09:09:18 UTC  CROP  P22 P22_c02.jpg scan_box=980,2151,1663,2249 size=700x100
2026-12-02 09:10:55 UTC  CROP  P02 P02_c01.jpg scan_box=1357,104,1664,182 size=700x178
2026-12-02 09:10:55 UTC  CROP  P21 P21_c02.jpg scan_box=971,1460,1295,1558 size=700x212 on=G03
2026-12-02 09:12:00 UTC  READINGS  places=19 letters=38 seen_sha256=8808a4ff9a65f523d9cb5a508a39dd8879604695b5fadc17377c958c72a7d7e7
2026-12-02 09:14:20 UTC  CROP  P21 P21_c03.jpg scan_box=305,1584,606,1673 size=700x207 on=G04
2026-12-02 09:16:24 UTC  CROP  X01 X01_c01.jpg scan_box=912,1450,1487,1565 size=700x140 on=G03
2026-12-02 09:16:24 UTC  CROP  X02 X02_c01.jpg scan_box=912,1560,1157,1653 size=700x266 on=G04
2026-12-02 09:18:29 UTC  APPLY  places=19 changed=6 page_sha256=608d9c84b6842e6ae2e416d5db7146645d0618e7c3da89620d7527dcc86eb1c5 answers_sha256=df60b0ef064e890ad66fd412f2a7a3b2af403d58bd6f89b9c359541c333a4d47 unknown_commands=0
2026-12-02 09:18:29 UTC  DONE  all conditions hold
2026-12-02 09:22:02 UTC  DONE  all conditions hold
```
