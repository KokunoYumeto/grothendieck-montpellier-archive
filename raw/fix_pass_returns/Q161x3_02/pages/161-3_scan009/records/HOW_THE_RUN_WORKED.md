# How the run worked: Q161x3_02_161-3_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_02_161-3_009

Page: cote 161-3, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:21:29 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=26
2026-12-02 08:23:47 UTC  CROP  P01 P01_c01.jpg scan_box=309,29,550,97 size=700x198
2026-12-02 08:23:47 UTC  CROP  P03 P03_c01.jpg scan_box=1264,47,1697,149 size=700x165
2026-12-02 08:23:47 UTC  CROP  P07 P07_c01.jpg scan_box=870,252,1146,321 size=700x175
2026-12-02 08:23:47 UTC  CROP  P08 P08_c01.jpg scan_box=1167,248,1368,341 size=700x324
2026-12-02 08:23:48 UTC  CROP  P09 P09_c01.jpg scan_box=194,360,289,414 size=700x398
2026-12-02 08:23:48 UTC  CROP  P10 P10_c01.jpg scan_box=594,357,737,421 size=700x313
2026-12-02 08:23:48 UTC  CROP  P11 P11_c01.jpg scan_box=924,349,1030,417 size=700x449
2026-12-02 08:23:48 UTC  CROP  P12 P12_c01.jpg scan_box=1327,341,1670,436 size=700x194
2026-12-02 08:23:48 UTC  CROP  P13 P13_c01.jpg scan_box=1046,407,1197,527 size=700x556
2026-12-02 08:23:48 UTC  CROP  P17 P17_c01.jpg scan_box=787,525,896,649 size=615x700
2026-12-02 08:23:49 UTC  CROP  P19 P19_c01.jpg scan_box=751,761,954,868 size=700x369
2026-12-02 08:23:49 UTC  CROP  P21 P21_c01.jpg scan_box=640,1168,863,1267 size=700x311
2026-12-02 08:23:49 UTC  CROP  P22 P22_c01.jpg scan_box=387,1413,583,1540 size=700x454
2026-12-02 08:23:49 UTC  CROP  P23 P23_c01.jpg scan_box=915,1588,1143,1696 size=700x332
2026-12-02 08:23:49 UTC  CROP  P24 P24_c01.jpg scan_box=1354,1627,1690,1740 size=700x235
2026-12-02 08:23:49 UTC  CROP  P24 P24_c02.jpg scan_box=1337,1717,1616,1858 size=700x354
2026-12-02 08:23:50 UTC  CROP  P25 P25_c01.jpg scan_box=469,1879,658,1976 size=700x359
2026-12-02 08:23:50 UTC  CROP  P26 P26_c01.jpg scan_box=812,1980,1151,2211 size=700x477
2026-12-02 08:23:51 UTC  CROP  P26 P26_c02.jpg scan_box=1136,1986,1444,2147 size=700x366
2026-12-02 08:23:51 UTC  CROP  P26 P26_c03.jpg scan_box=1526,1984,1717,2162 size=700x652
2026-12-02 08:25:01 UTC  READINGS  places=17 letters=34 seen_sha256=1e2416ebfa5c11aa04b0d172dc2951e5a07215b95009999eeea1f19398b1ae7a
2026-12-02 08:26:52 UTC  CROP  X01 X01_c01.jpg scan_box=1498,152,1651,243 size=700x416 on=G01
2026-12-02 08:26:52 UTC  CROP  P19 P19_c02.jpg scan_box=501,659,585,739 size=700x667
2026-12-02 08:28:49 UTC  APPLY  places=17 changed=4 page_sha256=0e4125e0b334c08f43fdb0cf6e0a8fab5bf4279de4757580c956972c2a16da5c answers_sha256=da5b656b405b9e040b69bc399910b125d41983298c90448809a546988d1e7454 unknown_commands=0
2026-12-02 08:28:49 UTC  DONE  all conditions hold
2026-12-02 09:03:28 UTC  APPLY  places=17 changed=4 page_sha256=0e4125e0b334c08f43fdb0cf6e0a8fab5bf4279de4757580c956972c2a16da5c answers_sha256=89f52c9df57efc6fa094ad024e72e803c9eb8c1c2bf1c54d19b0df141e7c9c7f unknown_commands=0
2026-12-02 09:03:28 UTC  DONE  all conditions hold
2026-12-02 09:05:44 UTC  DONE  all conditions hold
```
