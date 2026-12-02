# How the run worked: Q84_14_84_146

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_14_84_146

Page: cote 84, scan 146. Written by tools/done.py from out/progress.log, 2026-12-02 12:23:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:50 UTC  PLACES  places=13 pictures=2 his=0 placed_by_map=11
2026-12-02 11:43:19 UTC  CROP  P01 P01_c01.jpg scan_box=95,36,484,140 size=700x187 on=page.jpg
2026-12-02 11:43:19 UTC  CROP  P01 P01_c02.jpg scan_box=569,28,926,167 size=700x273
2026-12-02 11:43:19 UTC  CROP  P02 P02_c01.jpg scan_box=1119,24,1559,192 size=700x267 on=page.jpg
2026-12-02 11:43:19 UTC  CROP  P03 P03_c01.jpg scan_box=331,170,621,317 size=700x355
2026-12-02 11:43:20 UTC  CROP  P04 P04_c01.jpg scan_box=223,329,694,493 size=700x244
2026-12-02 11:43:20 UTC  CROP  P04 P04_c02.jpg scan_box=711,333,1148,493 size=700x256
2026-12-02 11:43:20 UTC  CROP  P05 P05_c01.jpg scan_box=837,580,1158,663 size=700x181
2026-12-02 11:43:20 UTC  CROP  P06 P06_c01.jpg scan_box=31,604,536,861 size=700x356 on=page.jpg
2026-12-02 11:43:20 UTC  CROP  P07 P07_c01.jpg scan_box=987,701,1060,841 size=365x700
2026-12-02 11:43:21 UTC  CROP  P08 P08_c01.jpg scan_box=674,701,1252,870 size=700x205
2026-12-02 11:43:21 UTC  CROP  P09 P09_c01.jpg scan_box=925,883,1244,971 size=700x193
2026-12-02 11:43:21 UTC  CROP  P10 P10_c01.jpg scan_box=167,853,637,1079 size=700x337
2026-12-02 11:43:21 UTC  CROP  P11 P11_c01.jpg scan_box=223,1065,881,1209 size=700x153
2026-12-02 11:43:22 UTC  CROP  P12 P12_c01.jpg scan_box=373,1196,616,1309 size=700x326
2026-12-02 11:43:22 UTC  CROP  P13 P13_c01.jpg scan_box=870,1100,1291,1212 size=700x186
2026-12-02 11:43:22 UTC  CROP  P13 P13_c02.jpg scan_box=904,1186,1640,1295 size=700x104
2026-12-02 11:44:00 UTC  CROP  P04 P04_c03.jpg scan_box=300,483,500,643 size=700x560
2026-12-02 11:44:00 UTC  CROP  P08 P08_c02.jpg scan_box=842,814,1398,928 size=700x144
2026-12-02 11:44:00 UTC  CROP  P13 P13_c03.jpg scan_box=1387,1147,1649,1246 size=700x265
2026-12-02 11:44:59 UTC  READINGS  places=13 letters=26 seen_sha256=4280d964d9362b099b4a5f4123500f618c437c756696d170059347655fbdc7c6
2026-12-02 11:46:18 UTC  CROP  P02 P02_c02.jpg scan_box=139,225,240,330 size=673x700 on=G01
2026-12-02 11:48:51 UTC  APPLY  places=13 changed=9 page_sha256=c94564487c7bc1192713e037d2b870f6699fbe181e8e0191b36443fe24c6c47c answers_sha256=35e3358de5c3ee224dd223482e0a9bd2e35f0da87728ee666fc623bbd96e9dbd unknown_commands=0
2026-12-02 11:48:51 UTC  DONE  all conditions hold
2026-12-02 12:23:30 UTC  DONE  all conditions hold
```
