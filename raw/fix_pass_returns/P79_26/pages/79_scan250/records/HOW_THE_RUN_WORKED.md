# How the run worked: P79_26_79_250

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_26_79_250

Page: cote 79, scan 250. Written by tools/done.py from out/progress.log, 2026-12-02 08:29:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:21:54 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=21
2026-12-02 08:23:19 UTC  CROP  P01 P01_c01.jpg scan_box=293,45,551,121 size=700x206
2026-12-02 08:23:19 UTC  CROP  P02 P02_c01.jpg scan_box=616,142,922,256 size=700x261
2026-12-02 08:23:20 UTC  CROP  P02 P02_c02.jpg scan_box=1160,137,1533,248 size=700x208
2026-12-02 08:23:20 UTC  CROP  P04 P04_c01.jpg scan_box=552,348,931,465 size=700x216
2026-12-02 08:23:20 UTC  CROP  P04 P04_c02.jpg scan_box=838,449,1313,535 size=700x127
2026-12-02 08:23:20 UTC  CROP  P05 P05_c01.jpg scan_box=505,608,645,805 size=497x700
2026-12-02 08:23:21 UTC  CROP  P05 P05_c02.jpg scan_box=891,575,1077,708 size=700x501
2026-12-02 08:23:21 UTC  CROP  P05 P05_c03.jpg scan_box=1204,616,1593,803 size=700x337
2026-12-02 08:23:21 UTC  CROP  P06 P06_c01.jpg scan_box=536,895,1208,1021 size=700x131
2026-12-02 08:23:21 UTC  CROP  P06 P06_c02.jpg scan_box=494,1022,1420,1121 size=700x75
2026-12-02 08:23:21 UTC  CROP  P06 P06_c03.jpg scan_box=535,1110,1424,1225 size=700x91
2026-12-02 08:23:22 UTC  CROP  P07 P07_c01.jpg scan_box=548,1241,1331,1394 size=700x137
2026-12-02 08:23:22 UTC  CROP  P07 P07_c02.jpg scan_box=997,1378,1559,1459 size=700x101
2026-12-02 08:23:22 UTC  CROP  P08 P08_c01.jpg scan_box=892,1536,1458,1642 size=700x131
2026-12-02 08:23:22 UTC  CROP  P08 P08_c02.jpg scan_box=1278,1621,1607,1712 size=700x194
2026-12-02 08:23:22 UTC  CROP  P09 P09_c01.jpg scan_box=448,1713,619,1762 size=700x201
2026-12-02 08:23:22 UTC  CROP  P10 P10_c01.jpg scan_box=619,1684,1095,1768 size=700x124
2026-12-02 08:23:23 UTC  CROP  P11 P11_c01.jpg scan_box=947,1692,1104,1782 size=700x401
2026-12-02 08:23:23 UTC  CROP  P12 P12_c01.jpg scan_box=1118,1699,1224,1775 size=700x502
2026-12-02 08:23:23 UTC  CROP  P13 P13_c01.jpg scan_box=267,1725,776,1818 size=700x128
2026-12-02 08:23:23 UTC  CROP  P14 P14_c01.jpg scan_box=881,1729,1233,1825 size=700x191
2026-12-02 08:23:23 UTC  CROP  P15 P15_c01.jpg scan_box=675,1825,1312,1927 size=700x112
2026-12-02 08:23:23 UTC  CROP  P16 P16_c01.jpg scan_box=516,1914,785,2013 size=700x258
2026-12-02 08:23:24 UTC  CROP  P20 P20_c01.jpg scan_box=1334,2082,1645,2184 size=700x230
2026-12-02 08:23:24 UTC  CROP  P21 P21_c01.jpg scan_box=950,2221,1089,2308 size=700x438
2026-12-02 08:23:24 UTC  CROP  P22 P22_c01.jpg scan_box=20,202,250,379 size=700x539 on=G01
2026-12-02 08:24:28 UTC  CROP  P06 P06_c04.jpg scan_box=1023,1013,1428,1127 size=700x197
2026-12-02 08:25:21 UTC  READINGS  places=19 letters=37 seen_sha256=7de5aa901c7858e38ad495cc12923c5cd5889821b4a79f8112d4e9191a13f51a
2026-12-02 08:28:23 UTC  APPLY  places=19 changed=7 page_sha256=5c8666ae228925763b4d778eb3ac320a7463b960baddc4b1c8914194ec85aba5 answers_sha256=02bb3f000b99eccaaa3bdcf5358f12704718bd96f94d9fb906a6c7800778ea60 unknown_commands=1
2026-12-02 08:28:24 UTC  DONE  all conditions hold
2026-12-02 08:29:40 UTC  APPLY  places=19 changed=7 page_sha256=ffbe4d7b69df743190bc260f12a1541a8ea3aea63748a0f8f00f4e6c6f7d1dce answers_sha256=dfff9bde2dc98f9dfb7f5013bd28405be687e35e832a8f12bd3b6367b4a0ec09 unknown_commands=0
2026-12-02 08:29:41 UTC  DONE  all conditions hold
```
