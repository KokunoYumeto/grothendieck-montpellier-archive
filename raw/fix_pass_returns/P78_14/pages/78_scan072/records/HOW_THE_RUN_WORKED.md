# How the run worked: P78_14_78_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_14_78_072

Page: cote 78, scan 72. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 13 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:04:04 UTC  PLACES  places=23 pictures=3 his=0 placed_by_map=26
2026-12-02 08:05:59 UTC  CROP  P01 P01_c01.jpg scan_box=864,52,1006,135 size=700x409
2026-12-02 08:05:59 UTC  CROP  P03 P03_c01.jpg scan_box=235,243,317,346 size=557x700
2026-12-02 08:05:59 UTC  CROP  P04 P04_c01.jpg scan_box=499,237,670,335 size=700x401
2026-12-02 08:06:00 UTC  CROP  P05 P05_c01.jpg scan_box=342,343,510,440 size=700x404
2026-12-02 08:06:00 UTC  CROP  P06 P06_c01.jpg scan_box=1320,320,1486,395 size=700x316
2026-12-02 08:06:00 UTC  CROP  P08 P08_c01.jpg scan_box=908,400,1101,549 size=700x540
2026-12-02 08:06:00 UTC  CROP  P09 P09_c01.jpg scan_box=1133,399,1248,508 size=700x663
2026-12-02 08:06:00 UTC  CROP  P11 P11_c01.jpg scan_box=1224,509,1577,588 size=700x157
2026-12-02 08:06:00 UTC  CROP  P12 P12_c01.jpg scan_box=766,632,994,732 size=700x307
2026-12-02 08:06:01 UTC  CROP  P12 P12_c02.jpg scan_box=1377,596,1565,702 size=700x395
2026-12-02 08:06:01 UTC  CROP  P14 P14_c01.jpg scan_box=780,694,1087,846 size=700x347
2026-12-02 08:06:01 UTC  CROP  P16 P16_c01.jpg scan_box=727,950,1229,1123 size=700x241
2026-12-02 08:06:01 UTC  CROP  P18 P18_c01.jpg scan_box=654,1165,1100,1314 size=700x234
2026-12-02 08:06:01 UTC  CROP  P18 P18_c02.jpg scan_box=1112,1157,1459,1278 size=700x244
2026-12-02 08:06:01 UTC  CROP  P18 P18_c03.jpg scan_box=1114,1245,1505,1360 size=700x206
2026-12-02 08:06:02 UTC  CROP  P18 P18_c04.jpg scan_box=1483,1157,1676,1345 size=700x682
2026-12-02 08:06:02 UTC  CROP  P19 P19_c01.jpg scan_box=251,1427,511,1521 size=700x253
2026-12-02 08:06:02 UTC  CROP  P21 P21_c01.jpg scan_box=545,1631,813,1749 size=700x308
2026-12-02 08:06:02 UTC  CROP  P21 P21_c02.jpg scan_box=863,1528,1225,1748 size=700x425
2026-12-02 08:06:02 UTC  CROP  P21 P21_c03.jpg scan_box=1362,1572,1662,1697 size=700x292
2026-12-02 08:06:02 UTC  CROP  P22 P22_c01.jpg scan_box=650,1727,1066,1874 size=700x247
2026-12-02 08:06:02 UTC  CROP  P22 P22_c02.jpg scan_box=1070,1715,1478,1843 size=700x220
2026-12-02 08:06:03 UTC  CROP  P23 P23_c01.jpg scan_box=851,1834,954,2019 size=390x700
2026-12-02 08:06:03 UTC  CROP  P25 P25_c01.jpg scan_box=1012,1821,1199,2008 size=700x700
2026-12-02 08:06:03 UTC  CROP  P26 P26_c01.jpg scan_box=626,2023,847,2155 size=700x418
2026-12-02 08:06:03 UTC  CROP  P26 P26_c02.jpg scan_box=818,2015,1096,2143 size=700x322
2026-12-02 08:08:51 UTC  READINGS  places=23 letters=44 seen_sha256=3e7a155cc96475bc12b4d5c9a1c5f776dea27397b786cc1d6f04389e48a46f2a
2026-12-02 08:12:45 UTC  APPLY  places=23 changed=6 page_sha256=8e129f86ee303c300cfebf46ac18c4f62d34cca37ea9cc8086e66ee59bbec342 answers_sha256=e036e78917e67ca46a5abc2cf1171105152b731ec41e0a23ffc7959cc30f437f unknown_commands=0
2026-12-02 08:12:46 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:13:31 UTC  APPLY  places=23 changed=5 page_sha256=3556fd71b4b8c0fc81aa10d0b77158f928157f6de601c951c8de749adc926812 answers_sha256=8b92aa176ef598668764c229e0a3e72bb2d28612f603fff388388e1e1b5a598d unknown_commands=0
2026-12-02 08:13:31 UTC  DONE  all conditions hold
2026-12-02 08:28:43 UTC  APPLY  places=23 changed=5 page_sha256=3556fd71b4b8c0fc81aa10d0b77158f928157f6de601c951c8de749adc926812 answers_sha256=63c51328dbd05d83874d55a8dd299b7ae52a10392e358df151d838a2970d2a0d unknown_commands=0
2026-12-02 08:28:43 UTC  DONE  all conditions hold
2026-12-02 08:32:51 UTC  DONE  all conditions hold
```
