# How the run worked: Q85_04_85_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_04_85_021

Page: cote 85, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:48:07 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=31
2026-12-02 08:49:15 UTC  CROP  P04 P04_c01.jpg scan_box=743,227,1005,378 size=700x403
2026-12-02 08:49:15 UTC  CROP  P05 P05_c01.jpg scan_box=1202,249,1637,379 size=700x209
2026-12-02 08:49:15 UTC  CROP  P07 P07_c01.jpg scan_box=1262,430,1664,587 size=700x273
2026-12-02 08:49:16 UTC  CROP  P08 P08_c01.jpg scan_box=953,511,1278,594 size=700x179
2026-12-02 08:49:16 UTC  CROP  P09 P09_c01.jpg scan_box=921,701,1320,809 size=700x189
2026-12-02 08:49:16 UTC  CROP  P10 P10_c01.jpg scan_box=292,824,725,915 size=700x147
2026-12-02 08:49:16 UTC  CROP  P11 P11_c01.jpg scan_box=269,912,517,993 size=700x229
2026-12-02 08:49:16 UTC  CROP  P13 P13_c01.jpg scan_box=303,997,500,1083 size=700x306
2026-12-02 08:49:16 UTC  CROP  P14 P14_c01.jpg scan_box=686,967,872,1071 size=700x391
2026-12-02 08:49:16 UTC  CROP  P16 P16_c01.jpg scan_box=1194,978,1643,1074 size=700x150
2026-12-02 08:49:17 UTC  CROP  P19 P19_c01.jpg scan_box=886,1223,1635,1293 size=700x65
2026-12-02 08:49:17 UTC  CROP  P20 P20_c01.jpg scan_box=1305,1266,1587,1364 size=700x243
2026-12-02 08:49:17 UTC  CROP  P22 P22_c01.jpg scan_box=1157,1474,1591,1549 size=700x121
2026-12-02 08:49:17 UTC  CROP  P23 P23_c01.jpg scan_box=343,1577,781,1672 size=700x152
2026-12-02 08:49:17 UTC  CROP  P24 P24_c01.jpg scan_box=497,1771,684,1855 size=700x314
2026-12-02 08:49:17 UTC  CROP  P25 P25_c01.jpg scan_box=1212,1728,1576,1838 size=700x212
2026-12-02 08:49:18 UTC  CROP  P26 P26_c01.jpg scan_box=720,1871,920,1941 size=700x245
2026-12-02 08:49:18 UTC  CROP  P27 P27_c01.jpg scan_box=993,1852,1093,1922 size=700x490
2026-12-02 08:49:18 UTC  CROP  P30 P30_c01.jpg scan_box=1041,1956,1382,2076 size=700x246
2026-12-02 08:50:55 UTC  READINGS  places=22 letters=44 seen_sha256=4b3d939a06bb622daa96982cfbd07065d7c385e156d490816c09ac62d10e5279
2026-12-02 08:53:18 UTC  CROP  P07 P07_c02.jpg scan_box=882,451,1208,528 size=700x165
2026-12-02 08:53:18 UTC  CROP  P16 P16_c02.jpg scan_box=1298,977,1442,1064 size=700x423
2026-12-02 08:53:18 UTC  CROP  P19 P19_c02.jpg scan_box=1200,1157,1489,1231 size=700x179
2026-12-02 08:53:18 UTC  CROP  P25 P25_c02.jpg scan_box=314,1873,722,1948 size=700x129
2026-12-02 08:53:18 UTC  CROP  P31 P31_c01.jpg scan_box=1427,1959,1654,2061 size=700x315
2026-12-02 08:55:37 UTC  APPLY  places=22 changed=8 page_sha256=69f36c2467007dc57c54c24eabbffd9d83ba4c1ecc538556e68828a9f8b1fcd3 answers_sha256=eef4e3d322df2825a35f9f48244a4c3673c7c3406f6b218863a3ec5f9e1b1392 unknown_commands=0
2026-12-02 08:55:37 UTC  DONE  all conditions hold
2026-12-02 09:16:46 UTC  APPLY  places=22 changed=8 page_sha256=69f36c2467007dc57c54c24eabbffd9d83ba4c1ecc538556e68828a9f8b1fcd3 answers_sha256=eee43a0e734dcdcfbf74e35a57130a1b678817053823f8d220321f4b7fbfb155 unknown_commands=0
2026-12-02 09:16:46 UTC  DONE  all conditions hold
2026-12-02 09:19:41 UTC  DONE  all conditions hold
```
