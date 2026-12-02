# How the run worked: Q131_04_131_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_04_131_033

Page: cote 131, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 09:37:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:35 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=26
2026-12-02 09:12:15 UTC  CROP  P05 P05_c01.jpg scan_box=322,498,658,567 size=700x144
2026-12-02 09:12:15 UTC  CROP  P06 P06_c01.jpg scan_box=634,591,744,671 size=700x509
2026-12-02 09:12:15 UTC  CROP  P08 P08_c01.jpg scan_box=497,682,595,763 size=700x579
2026-12-02 09:12:15 UTC  CROP  P09 P09_c01.jpg scan_box=514,803,770,877 size=700x202
2026-12-02 09:12:16 UTC  CROP  P10 P10_c01.jpg scan_box=847,753,1066,878 size=700x400
2026-12-02 09:12:16 UTC  CROP  P11 P11_c01.jpg scan_box=759,1083,1096,1193 size=700x228
2026-12-02 09:12:16 UTC  CROP  P12 P12_c01.jpg scan_box=569,1224,696,1289 size=700x358
2026-12-02 09:12:16 UTC  CROP  P13 P13_c01.jpg scan_box=424,1290,502,1365 size=700x673
2026-12-02 09:12:16 UTC  CROP  P14 P14_c01.jpg scan_box=662,1291,748,1360 size=700x562
2026-12-02 09:12:16 UTC  CROP  P17 P17_c01.jpg scan_box=716,1443,812,1558 size=584x700
2026-12-02 09:12:17 UTC  CROP  P19 P19_c01.jpg scan_box=411,1583,526,1668 size=700x517
2026-12-02 09:12:17 UTC  CROP  P20 P20_c01.jpg scan_box=769,1585,858,1653 size=700x535
2026-12-02 09:12:17 UTC  CROP  P21 P21_c01.jpg scan_box=1086,1635,1296,1728 size=700x310
2026-12-02 09:12:17 UTC  CROP  P22 P22_c01.jpg scan_box=1277,1697,1398,1759 size=700x359
2026-12-02 09:12:17 UTC  CROP  P23 P23_c01.jpg scan_box=594,1773,944,1877 size=700x208
2026-12-02 09:12:17 UTC  CROP  P24 P24_c01.jpg scan_box=1378,1737,1561,1864 size=700x486
2026-12-02 09:12:17 UTC  CROP  P26 P26_c01.jpg scan_box=441,2034,905,2146 size=700x169 on=page.jpg
2026-12-02 09:12:18 UTC  CROP  P26 P26_c02.jpg scan_box=901,2061,1315,2146 size=700x144 on=page.jpg
2026-12-02 09:12:18 UTC  CROP  P27 P27_c01.jpg scan_box=19,249,453,598 size=700x563
2026-12-02 09:12:18 UTC  CROP  P27 P27_c02.jpg scan_box=30,471,441,766 size=700x502
2026-12-02 09:12:18 UTC  CROP  X01 X01_c01.jpg scan_box=743,170,1013,264 size=700x244 on=G01
2026-12-02 09:12:18 UTC  CROP  X02 X02_c01.jpg scan_box=1268,166,1600,281 size=700x242 on=G01
2026-12-02 09:13:49 UTC  READINGS  places=19 letters=38 seen_sha256=6c90844ef9f843eb39517e1f63b8ad6776f39b848c280f4f9c3525bac11132c4
2026-12-02 09:17:06 UTC  APPLY  places=19 changed=10 page_sha256=9a7cf17343462859c5d5898c65bd590dfad0b20a1f3118c8134e68621b29ea5a answers_sha256=1a72c29c9c5197e3f8ed364f927c187f247a8d8cdedb3e77723bcb35ecf48dc0 unknown_commands=0
2026-12-02 09:17:07 UTC  DONE  all conditions hold
2026-12-02 09:24:02 UTC  APPLY  places=19 changed=10 page_sha256=498b9b541493ccefe8fb64e10ace1b7c45621cdef2a26d75aaffe0fddb94c1af answers_sha256=6d3ced33f963e88c81cff76ca85c9ab4ba8dc50d5b1e16187bc9e9dc0b66b337 unknown_commands=0
2026-12-02 09:24:03 UTC  DONE  all conditions hold
2026-12-02 09:35:41 UTC  CROP  X03 X03_c01.jpg scan_box=1320,1745,1552,1859 size=700x344 on=G04
2026-12-02 09:36:34 UTC  APPLY  places=19 changed=10 page_sha256=127c6a23af15d391ee5318614f86a6da12a25563300faa90bcf1bb72a0354fc6 answers_sha256=7190bb3cac1bd5f590f379da9f96d53c799bb9f1a8da0045d49aef5a806e8bcb unknown_commands=0
2026-12-02 09:36:34 UTC  DONE  all conditions hold
2026-12-02 09:37:05 UTC  DONE  all conditions hold
```
