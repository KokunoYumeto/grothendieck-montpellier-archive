# How the run worked: Q14_04_14_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_04_14_063

Page: cote 14, scan 63. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:50:52 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=25
2026-12-02 11:52:28 UTC  CROP  P01 P01_c01.jpg scan_box=205,34,515,150 size=700x262
2026-12-02 11:52:28 UTC  CROP  P03 P03_c01.jpg scan_box=1189,61,1526,143 size=700x170
2026-12-02 11:52:28 UTC  CROP  P04 P04_c01.jpg scan_box=996,143,1314,233 size=700x198
2026-12-02 11:52:28 UTC  CROP  P04 P04_c02.jpg scan_box=1333,145,1677,243 size=700x199
2026-12-02 11:52:28 UTC  CROP  P05 P05_c01.jpg scan_box=1238,257,1357,339 size=700x482
2026-12-02 11:52:29 UTC  CROP  P06 P06_c01.jpg scan_box=1325,331,1471,412 size=700x388
2026-12-02 11:52:29 UTC  CROP  P07 P07_c01.jpg scan_box=232,440,574,540 size=700x205
2026-12-02 11:52:29 UTC  CROP  P10 P10_c01.jpg scan_box=1104,549,1458,622 size=700x144
2026-12-02 11:52:29 UTC  CROP  P11 P11_c01.jpg scan_box=224,872,580,977 size=700x206
2026-12-02 11:52:29 UTC  CROP  P12 P12_c01.jpg scan_box=228,961,560,1052 size=700x192
2026-12-02 11:52:30 UTC  CROP  P13 P13_c01.jpg scan_box=751,968,962,1051 size=700x275
2026-12-02 11:52:30 UTC  CROP  P15 P15_c01.jpg scan_box=501,1162,652,1262 size=700x464
2026-12-02 11:52:30 UTC  CROP  P16 P16_c01.jpg scan_box=1168,1119,1529,1220 size=700x196
2026-12-02 11:52:30 UTC  CROP  P18 P18_c01.jpg scan_box=1119,1249,1358,1332 size=700x243
2026-12-02 11:52:30 UTC  CROP  P19 P19_c01.jpg scan_box=414,1341,999,1467 size=700x151
2026-12-02 11:52:30 UTC  CROP  P20 P20_c01.jpg scan_box=1194,1302,1446,1385 size=700x231
2026-12-02 11:52:31 UTC  CROP  P21 P21_c01.jpg scan_box=1481,1294,1628,1380 size=700x410
2026-12-02 11:52:31 UTC  CROP  P22 P22_c01.jpg scan_box=246,1454,379,1521 size=700x353
2026-12-02 11:52:31 UTC  CROP  P23 P23_c01.jpg scan_box=551,1667,651,1812 size=483x700
2026-12-02 11:52:31 UTC  CROP  P23 P23_c02.jpg scan_box=1055,1648,1178,1791 size=602x700
2026-12-02 11:52:31 UTC  CROP  P23 P23_c03.jpg scan_box=724,1538,882,1609 size=700x315
2026-12-02 11:52:32 UTC  CROP  P24 P24_c01.jpg scan_box=327,1946,510,2023 size=700x295
2026-12-02 11:52:32 UTC  CROP  P25 P25_c01.jpg scan_box=1269,2001,1518,2095 size=700x264
2026-12-02 11:55:08 UTC  CROP  P23 P23_c04.jpg scan_box=774,1762,892,1836 size=700x439
2026-12-02 11:55:17 UTC  READINGS  places=20 letters=38 seen_sha256=66ddb3d8ef43ff77d2dd4c0cbfe6c3bdd9fb0a8268f95267e34e18d681a18d45
2026-12-02 11:58:52 UTC  APPLY  places=20 changed=8 page_sha256=09dec559aa52358886df6bf06e31b9b628f8275e517823c380f1c0a64a44694f answers_sha256=acac3fb2fd9268ce68a85b4d90a7c3eaec7194d77567c08d20243b8f27088513 unknown_commands=0
2026-12-02 11:58:52 UTC  DONE  all conditions hold
2026-12-02 12:19:08 UTC  DONE  all conditions hold
```
