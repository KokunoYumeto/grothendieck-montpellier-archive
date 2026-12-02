# How the run worked: Q19_01_19_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_01_19_006

Page: cote 19, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 10:05:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:47:19 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=24
2026-12-02 09:48:46 UTC  CROP  P01 P01_c01.jpg scan_box=522,44,615,117 size=700x549
2026-12-02 09:48:46 UTC  CROP  P02 P02_c01.jpg scan_box=407,267,808,378 size=700x194
2026-12-02 09:48:46 UTC  CROP  P03 P03_c01.jpg scan_box=240,420,314,492 size=700x681
2026-12-02 09:48:47 UTC  CROP  P04 P04_c01.jpg scan_box=236,467,795,555 size=700x110
2026-12-02 09:48:47 UTC  CROP  P05 P05_c01.jpg scan_box=619,531,977,633 size=700x199
2026-12-02 09:48:47 UTC  CROP  P05 P05_c02.jpg scan_box=225,655,515,735 size=700x193 on=G03
2026-12-02 09:48:47 UTC  CROP  P06 P06_c01.jpg scan_box=675,641,751,704 size=700x580
2026-12-02 09:48:47 UTC  CROP  P07 P07_c01.jpg scan_box=861,803,1045,990 size=689x700
2026-12-02 09:48:47 UTC  CROP  P07 P07_c02.jpg scan_box=1193,734,1359,973 size=486x700
2026-12-02 09:48:47 UTC  CROP  P09 P09_c01.jpg scan_box=1344,948,1490,1068 size=700x575
2026-12-02 09:48:48 UTC  CROP  P12 P12_c01.jpg scan_box=1251,1154,1665,1266 size=700x189
2026-12-02 09:48:48 UTC  CROP  P12 P12_c02.jpg scan_box=467,1186,1176,1342 size=700x154
2026-12-02 09:48:48 UTC  CROP  P15 P15_c01.jpg scan_box=1222,1324,1509,1458 size=700x327
2026-12-02 09:48:48 UTC  CROP  P16 P16_c01.jpg scan_box=371,1472,575,1567 size=700x326
2026-12-02 09:48:48 UTC  CROP  P17 P17_c01.jpg scan_box=660,1406,1047,1534 size=700x232
2026-12-02 09:48:48 UTC  CROP  P18 P18_c01.jpg scan_box=543,1622,628,1710 size=676x700
2026-12-02 09:48:48 UTC  CROP  P19 P19_c01.jpg scan_box=611,1585,695,1684 size=594x700
2026-12-02 09:48:49 UTC  CROP  P20 P20_c01.jpg scan_box=681,1618,802,1710 size=700x532
2026-12-02 09:48:49 UTC  CROP  P21 P21_c01.jpg scan_box=792,1580,888,1671 size=700x664
2026-12-02 09:48:49 UTC  CROP  P22 P22_c01.jpg scan_box=872,1606,952,1688 size=683x700
2026-12-02 09:48:49 UTC  CROP  P23 P23_c01.jpg scan_box=832,1596,1333,1789 size=700x270
2026-12-02 09:48:49 UTC  CROP  P24 P24_c01.jpg scan_box=487,1999,614,2073 size=700x408
2026-12-02 09:48:49 UTC  CROP  P25 P25_c01.jpg scan_box=1250,1912,1413,1998 size=700x369
2026-12-02 09:48:49 UTC  CROP  P26 P26_c01.jpg scan_box=1406,1988,1534,2077 size=700x487
2026-12-02 09:50:34 UTC  READINGS  places=23 letters=46 seen_sha256=8960a1f567de0d995fb2531c588e2c13d762f8b110b1be8918058cd69b49b69e
2026-12-02 09:52:11 UTC  CROP  P10 P10_c01.jpg scan_box=798,1059,945,1129 size=700x333
2026-12-02 09:52:11 UTC  CROP  P12 P12_c03.jpg scan_box=1255,1172,1315,1243 size=592x700
2026-12-02 09:54:09 UTC  APPLY  places=23 changed=5 page_sha256=cda185c789cb012c894552b9ff54cc1f06763be78239cfff938cb6a4293ad4db answers_sha256=d74236edfe2870a2f1988c43ffad53be01f89d221763b0f535dd9921e4fd8c80 unknown_commands=1
2026-12-02 09:54:09 UTC  DONE  all conditions hold
2026-12-02 09:55:41 UTC  APPLY  places=23 changed=5 page_sha256=94a5d0c51e1cc164f36e3d37aeac5a8df28568aefc4d135938323c7fad5ef413 answers_sha256=9b07040c24774766d52ba953d606e279650ed4dbbc9a00ee0636a7f1d3ba9f22 unknown_commands=0
2026-12-02 09:55:41 UTC  DONE  all conditions hold
2026-12-02 10:03:49 UTC  APPLY  places=23 changed=5 page_sha256=94a5d0c51e1cc164f36e3d37aeac5a8df28568aefc4d135938323c7fad5ef413 answers_sha256=59f929ce203885bbd93b32e08919ba46a779cfcd26250157e29171ee6d083c4c unknown_commands=0
2026-12-02 10:03:50 UTC  DONE  all conditions hold
2026-12-02 10:05:13 UTC  DONE  all conditions hold
```
