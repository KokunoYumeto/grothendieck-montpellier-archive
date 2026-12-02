# How the run worked: Q67_08_67_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_08_67_049

Page: cote 67, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 13:12:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:00:09 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=18
2026-12-02 13:01:58 UTC  CROP  P01 P01_c01.jpg scan_box=160,93,794,242 size=700x165
2026-12-02 13:01:58 UTC  CROP  P02 P02_c01.jpg scan_box=1010,426,1143,500 size=700x389
2026-12-02 13:01:58 UTC  CROP  P03 P03_c01.jpg scan_box=1231,513,1308,606 size=580x700
2026-12-02 13:01:59 UTC  CROP  P04 P04_c01.jpg scan_box=816,585,1504,719 size=700x136 on=page.jpg
2026-12-02 13:01:59 UTC  CROP  P05 P05_c01.jpg scan_box=247,800,462,895 size=700x309
2026-12-02 13:01:59 UTC  CROP  P06 P06_c01.jpg scan_box=1276,800,1380,883 size=700x559
2026-12-02 13:01:59 UTC  CROP  P07 P07_c01.jpg scan_box=210,888,348,996 size=700x548
2026-12-02 13:01:59 UTC  CROP  P08 P08_c01.jpg scan_box=545,883,887,1031 size=700x303
2026-12-02 13:02:00 UTC  CROP  P08 P08_c02.jpg scan_box=670,969,776,1030 size=700x403
2026-12-02 13:02:00 UTC  CROP  P09 P09_c01.jpg scan_box=149,994,540,1113 size=700x213
2026-12-02 13:02:00 UTC  CROP  P10 P10_c01.jpg scan_box=769,1033,888,1128 size=700x559
2026-12-02 13:02:00 UTC  CROP  P12 P12_c01.jpg scan_box=760,1115,989,1213 size=700x300
2026-12-02 13:02:00 UTC  CROP  P13 P13_c01.jpg scan_box=343,1219,534,1316 size=700x355
2026-12-02 13:02:00 UTC  CROP  P14 P14_c01.jpg scan_box=456,1421,777,1527 size=700x231
2026-12-02 13:02:01 UTC  CROP  P16 P16_c01.jpg scan_box=375,1784,514,1885 size=700x509
2026-12-02 13:02:01 UTC  CROP  P17 P17_c01.jpg scan_box=834,1832,1016,1894 size=700x238
2026-12-02 13:02:01 UTC  CROP  P18 P18_c01.jpg scan_box=1188,1820,1448,1906 size=700x232
2026-12-02 13:02:01 UTC  CROP  P18 P18_c02.jpg scan_box=256,1888,377,1969 size=700x469
2026-12-02 13:04:20 UTC  READINGS  places=16 letters=28 seen_sha256=58beca2b7d142a4d3067f391e592162129d499b90e443311cd42244f8d1f1b76
2026-12-02 13:06:48 UTC  CROP  X01 X01_c01.jpg scan_box=211,1127,344,1207 size=700x421 on=G03
2026-12-02 13:06:49 UTC  CROP  X02 X02_c01.jpg scan_box=1112,1017,1221,1104 size=700x559 on=G03
2026-12-02 13:09:10 UTC  APPLY  places=16 changed=8 page_sha256=b4c221a0329a459f700de1f45cffb0e29b028430509bf3d90eb601f26de32091 answers_sha256=2e66c34efb2e87a48051264bbf4d31622e10641882d3769e3ff8b4ebd3f8ef1c unknown_commands=0
2026-12-02 13:09:11 UTC  DONE  all conditions hold
2026-12-02 13:12:06 UTC  DONE  all conditions hold
```
