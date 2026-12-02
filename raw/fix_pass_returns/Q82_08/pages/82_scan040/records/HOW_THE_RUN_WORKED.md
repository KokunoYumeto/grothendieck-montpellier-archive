# How the run worked: Q82_08_82_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_08_82_040

Page: cote 82, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:32:54 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=26
2026-12-02 11:34:42 UTC  CROP  P01 P01_c01.jpg scan_box=394,59,585,165 size=700x388
2026-12-02 11:34:42 UTC  CROP  P01 P01_c02.jpg scan_box=581,56,807,150 size=700x291
2026-12-02 11:34:42 UTC  CROP  P05 P05_c01.jpg scan_box=585,407,820,490 size=700x247
2026-12-02 11:34:42 UTC  CROP  P06 P06_c01.jpg scan_box=1404,497,1649,592 size=700x271
2026-12-02 11:34:42 UTC  CROP  P07 P07_c01.jpg scan_box=524,631,603,680 size=700x434
2026-12-02 11:34:43 UTC  CROP  P09 P09_c01.jpg scan_box=311,714,412,830 size=609x700 on=G02
2026-12-02 11:34:43 UTC  CROP  P10 P10_c01.jpg scan_box=548,856,695,941 size=700x405
2026-12-02 11:34:43 UTC  CROP  P11 P11_c01.jpg scan_box=763,845,846,932 size=668x700
2026-12-02 11:34:43 UTC  CROP  P13 P13_c01.jpg scan_box=1321,835,1378,904 size=578x700
2026-12-02 11:34:44 UTC  CROP  P14 P14_c01.jpg scan_box=1413,784,1594,900 size=700x449
2026-12-02 11:34:44 UTC  CROP  P15 P15_c01.jpg scan_box=340,946,564,1071 size=700x391
2026-12-02 11:34:44 UTC  CROP  P18 P18_c01.jpg scan_box=839,1176,1107,1282 size=700x277
2026-12-02 11:34:44 UTC  CROP  P19 P19_c01.jpg scan_box=512,1451,844,1598 size=700x310
2026-12-02 11:34:44 UTC  CROP  P20 P20_c01.jpg scan_box=892,1537,1284,1665 size=700x229
2026-12-02 11:34:45 UTC  CROP  P22 P22_c01.jpg scan_box=545,1712,844,1799 size=700x204
2026-12-02 11:34:45 UTC  CROP  P22 P22_c02.jpg scan_box=957,1798,1331,1897 size=700x185
2026-12-02 11:34:45 UTC  CROP  P23 P23_c01.jpg scan_box=849,2010,1203,2100 size=700x178
2026-12-02 11:34:45 UTC  CROP  P24 P24_c01.jpg scan_box=658,2083,1018,2150 size=700x130
2026-12-02 11:34:45 UTC  CROP  P25 P25_c01.jpg scan_box=1363,2085,1566,2182 size=700x334
2026-12-02 11:36:16 UTC  READINGS  places=18 letters=36 seen_sha256=4b8abf325686bcdc0502165a96ebeec89c8309f6a148e296a9eeedc674bce611
2026-12-02 11:37:37 UTC  CROP  P07 P07_c02.jpg scan_box=571,631,630,675 size=700x522
2026-12-02 11:37:38 UTC  CROP  P19 P19_c02.jpg scan_box=1135,1305,1246,1401 size=700x605
2026-12-02 11:37:38 UTC  CROP  X01 X01_c01.jpg scan_box=1059,836,1178,950 size=700x671 on=G02
2026-12-02 11:39:32 UTC  APPLY  places=18 changed=3 page_sha256=f7e5583534898a134190a37b9610a7a090972db9efa7acaae4a43c8e2ee914eb answers_sha256=59d939474f12ebd4306e315ccf656e1a291f42d33a31120dfa17f2394eda7701 unknown_commands=1
2026-12-02 11:39:32 UTC  DONE  all conditions hold
2026-12-02 11:40:40 UTC  DONE  all conditions hold
2026-12-02 12:10:00 UTC  APPLY  places=18 changed=3 page_sha256=f7e5583534898a134190a37b9610a7a090972db9efa7acaae4a43c8e2ee914eb answers_sha256=95602d33deb6d5294df8748435f06ce2756e0e494bb7e78da50d3858584d5b5a unknown_commands=1
2026-12-02 12:10:00 UTC  DONE  all conditions hold
2026-12-02 12:10:32 UTC  DONE  all conditions hold
```
