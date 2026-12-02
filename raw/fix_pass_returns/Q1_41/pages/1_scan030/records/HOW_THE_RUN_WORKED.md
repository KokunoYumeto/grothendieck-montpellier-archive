# How the run worked: Q1_41_1_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_41_1_030

Page: cote 1, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:02:43 UTC  PLACES  places=13 pictures=4 his=3 placed_by_map=14
2026-12-02 09:03:49 UTC  CROP  P01 P01_c01.jpg scan_box=549,24,958,134 size=700x188
2026-12-02 09:03:49 UTC  CROP  P03 P03_c01.jpg scan_box=567,165,700,242 size=700x405
2026-12-02 09:03:50 UTC  CROP  P03 P03_c02.jpg scan_box=765,140,1003,269 size=700x379
2026-12-02 09:03:50 UTC  CROP  P04 P04_c01.jpg scan_box=1220,150,1549,271 size=700x257
2026-12-02 09:03:50 UTC  CROP  P06 P06_c01.jpg scan_box=501,633,836,850 size=700x453
2026-12-02 09:03:50 UTC  CROP  P06 P06_c02.jpg scan_box=1281,779,1623,860 size=700x166
2026-12-02 09:03:50 UTC  CROP  P07 P07_c01.jpg scan_box=640,896,839,969 size=700x257
2026-12-02 09:03:50 UTC  CROP  P09 P09_c01.jpg scan_box=693,1087,870,1144 size=700x225
2026-12-02 09:03:50 UTC  CROP  P10 P10_c01.jpg scan_box=1296,1087,1490,1160 size=700x263
2026-12-02 09:03:51 UTC  CROP  P11 P11_c01.jpg scan_box=1516,1089,1706,1178 size=700x328
2026-12-02 09:03:51 UTC  CROP  P12 P12_c01.jpg scan_box=1348,1177,1703,1248 size=700x140
2026-12-02 09:03:51 UTC  CROP  P13 P13_c01.jpg scan_box=548,1244,1245,1339 size=700x95
2026-12-02 09:03:51 UTC  CROP  P14 P14_c01.jpg scan_box=445,1593,1000,1843 size=700x315
2026-12-02 09:03:51 UTC  CROP  P14 P14_c02.jpg scan_box=989,1729,1706,1852 size=700x120
2026-12-02 09:04:55 UTC  CROP  P14 P14_c03.jpg scan_box=696,1664,859,1736 size=700x309
2026-12-02 09:04:55 UTC  CROP  P04 P04_c02.jpg scan_box=839,330,1411,480 size=700x184
2026-12-02 09:04:56 UTC  CROP  P14 P14_c04.jpg scan_box=676,1840,993,2012 size=700x380
2026-12-02 09:05:48 UTC  READINGS  places=13 letters=26 seen_sha256=864eb02396e3a7be44495d2021d1d3233a4844db26cb4e252cb6acc5cba8c43b
2026-12-02 09:07:04 UTC  CROP  P11 P11_c02.jpg scan_box=344,1191,657,1265 size=700x165
2026-12-02 09:08:47 UTC  APPLY  places=13 changed=5 page_sha256=4d3b5fa85e0a0b070506c34b425771264e94740400fc03a225cc55972014f692 answers_sha256=0814be7b63db9388b11163758b34e09b6846e1156201c27860730e1a2337b7b5 unknown_commands=0
2026-12-02 09:08:47 UTC  DONE  all conditions hold
2026-12-02 09:32:08 UTC  DONE  all conditions hold
```
