# How the run worked: Q94_04_94_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_04_94_020

Page: cote 94, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:37:48 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=22
2026-12-02 11:38:46 UTC  CROP  P01 P01_c01.jpg scan_box=467,101,652,177 size=700x288
2026-12-02 11:38:46 UTC  CROP  P01 P01_c02.jpg scan_box=878,97,1149,175 size=700x201
2026-12-02 11:38:46 UTC  CROP  P02 P02_c01.jpg scan_box=1047,194,1138,269 size=700x577
2026-12-02 11:38:47 UTC  CROP  P04 P04_c01.jpg scan_box=1346,294,1445,368 size=700x523
2026-12-02 11:38:47 UTC  CROP  P05 P05_c01.jpg scan_box=498,385,653,466 size=700x366
2026-12-02 11:38:47 UTC  CROP  P06 P06_c01.jpg scan_box=614,464,840,544 size=700x248
2026-12-02 11:38:47 UTC  CROP  P06 P06_c02.jpg scan_box=638,543,920,617 size=700x184
2026-12-02 11:38:47 UTC  CROP  P07 P07_c01.jpg scan_box=902,623,1221,707 size=700x184
2026-12-02 11:38:48 UTC  CROP  P08 P08_c01.jpg scan_box=1319,701,1618,801 size=700x234
2026-12-02 11:38:48 UTC  CROP  P09 P09_c01.jpg scan_box=602,792,1129,856 size=700x85
2026-12-02 11:38:48 UTC  CROP  P10 P10_c01.jpg scan_box=501,943,675,1036 size=700x374
2026-12-02 11:38:48 UTC  CROP  P11 P11_c01.jpg scan_box=709,937,1107,1008 size=700x125
2026-12-02 11:38:48 UTC  CROP  P13 P13_c01.jpg scan_box=565,1086,1098,1183 size=700x127
2026-12-02 11:38:49 UTC  CROP  P14 P14_c01.jpg scan_box=689,1288,1013,1361 size=700x158
2026-12-02 11:38:49 UTC  CROP  P15 P15_c01.jpg scan_box=725,1374,920,1461 size=700x312
2026-12-02 11:38:49 UTC  CROP  P16 P16_c01.jpg scan_box=942,1310,1292,1385 size=700x150
2026-12-02 11:38:49 UTC  CROP  P17 P17_c01.jpg scan_box=1411,1357,1589,1427 size=700x275
2026-12-02 11:38:49 UTC  CROP  P18 P18_c01.jpg scan_box=784,1751,882,1811 size=700x429
2026-12-02 11:38:49 UTC  CROP  P19 P19_c01.jpg scan_box=1232,1705,1494,1819 size=700x305
2026-12-02 11:38:50 UTC  CROP  P20 P20_c01.jpg scan_box=571,1864,1037,1930 size=700x99
2026-12-02 11:38:50 UTC  CROP  P21 P21_c01.jpg scan_box=1183,1841,1627,1948 size=700x169
2026-12-02 11:38:50 UTC  CROP  P22 P22_c01.jpg scan_box=309,1933,680,1983 size=700x94
2026-12-02 11:40:54 UTC  READINGS  places=20 letters=38 seen_sha256=09918494d675535ee4e3ea1864a15c13ce2eb06bb8cfb0e850dfdd8600e1892d
2026-12-02 11:41:59 UTC  CROP  P01 P01_c03.jpg scan_box=762,107,856,155 size=700x357
2026-12-02 11:41:59 UTC  CROP  P09 P09_c02.jpg scan_box=698,799,771,855 size=700x537
2026-12-02 11:41:59 UTC  CROP  P21 P21_c02.jpg scan_box=1191,1851,1334,1945 size=700x460
2026-12-02 11:44:33 UTC  APPLY  places=20 changed=5 page_sha256=80879a4dae15648b3b31cc944168eb3df7dad180ed7e9b6736d44d10dedac3eb answers_sha256=340670b9ddce0bdedcc443b659965798a8a2902e7a2556e01c2dae0ca0fd7042 unknown_commands=0
2026-12-02 11:44:33 UTC  DONE  all conditions hold
2026-12-02 12:05:55 UTC  DONE  all conditions hold
```
