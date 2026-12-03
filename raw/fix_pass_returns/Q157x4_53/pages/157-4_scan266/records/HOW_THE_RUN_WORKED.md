# How the run worked: Q157x4_53_157-4_266

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_53_157-4_266

Page: cote 157-4, scan 266. Written by tools/done.py from out/progress.log, 2026-12-03 16:29:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:01:11 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=22
2026-12-03 16:02:47 UTC  CROP  P01 P01_c01.jpg scan_box=735,42,914,158 size=700x454
2026-12-03 16:02:47 UTC  CROP  P03 P03_c01.jpg scan_box=1292,158,1494,230 size=700x250
2026-12-03 16:02:48 UTC  CROP  P07 P07_c01.jpg scan_box=914,493,1089,581 size=700x352
2026-12-03 16:02:48 UTC  CROP  P08 P08_c01.jpg scan_box=1264,442,1457,545 size=700x374
2026-12-03 16:02:49 UTC  CROP  P09 P09_c01.jpg scan_box=767,595,864,683 size=700x635
2026-12-03 16:02:49 UTC  CROP  P10 P10_c01.jpg scan_box=919,546,1591,660 size=700x119
2026-12-03 16:02:50 UTC  CROP  P11 P11_c01.jpg scan_box=543,679,870,812 size=700x285
2026-12-03 16:02:50 UTC  CROP  P11 P11_c02.jpg scan_box=978,662,1322,785 size=700x250
2026-12-03 16:02:50 UTC  CROP  P12 P12_c01.jpg scan_box=247,1004,638,1146 size=700x254
2026-12-03 16:02:51 UTC  CROP  P12 P12_c02.jpg scan_box=650,947,1099,1099 size=700x237
2026-12-03 16:02:51 UTC  CROP  P13 P13_c01.jpg scan_box=286,1138,665,1266 size=700x236
2026-12-03 16:02:52 UTC  CROP  P13 P13_c02.jpg scan_box=811,1039,1363,1181 size=700x180
2026-12-03 16:02:52 UTC  CROP  P14 P14_c01.jpg scan_box=1025,1132,1388,1252 size=700x231 on=G03
2026-12-03 16:02:53 UTC  CROP  P18 P18_c01.jpg scan_box=658,1567,942,1695 size=700x315
2026-12-03 16:02:53 UTC  CROP  P20 P20_c01.jpg scan_box=763,1662,914,1752 size=700x417
2026-12-03 16:02:54 UTC  CROP  P21 P21_c01.jpg scan_box=665,1729,1165,1867 size=700x193
2026-12-03 16:02:54 UTC  CROP  P23 P23_c01.jpg scan_box=25,1312,286,1632 size=571x700
2026-12-03 16:05:12 UTC  CROP  P13 P13_c03.jpg scan_box=383,1128,509,1252 size=700x689
2026-12-03 16:05:52 UTC  READINGS  places=14 letters=14 seen_sha256=a7442bbff88aadc5d09eb5f9f5e6e906f1d48095764b20873bf172e11eeb881a
2026-12-03 16:08:44 UTC  CROP  X01 X01_c01.jpg scan_box=1038,419,1276,514 size=700x279 on=G01
2026-12-03 16:08:45 UTC  CROP  P12 P12_c03.jpg scan_box=530,1017,625,1108 size=700x671
2026-12-03 16:10:21 UTC  APPLY  places=14 changed=13 page_sha256=3431f89715f2deb7ce9558249deee40c844635ac2b389cfc5c369aa9c2c09c37 answers_sha256=210489614799aa3146468685498c30d85f5599611a158c5760c363efcf9fce7d unknown_commands=0
2026-12-03 16:10:21 UTC  DONE  all conditions hold
2026-12-03 16:25:22 UTC  APPLY  places=14 changed=13 page_sha256=3431f89715f2deb7ce9558249deee40c844635ac2b389cfc5c369aa9c2c09c37 answers_sha256=0ac5e2da3ffa3fd2282e59cf41d3cbdf97d8056f94d9379ef86a89c3c68ff960 unknown_commands=0
2026-12-03 16:25:22 UTC  DONE  all conditions hold
2026-12-03 16:29:23 UTC  DONE  all conditions hold
```
