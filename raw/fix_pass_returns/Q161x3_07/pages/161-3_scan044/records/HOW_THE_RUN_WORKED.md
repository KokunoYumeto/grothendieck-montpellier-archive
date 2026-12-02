# How the run worked: Q161x3_07_161-3_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_07_161-3_044

Page: cote 161-3, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:45:14 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=20
2026-12-02 08:47:25 UTC  CROP  P01 P01_c01.jpg scan_box=1083,2068,1437,2225 size=700x310 on=page.jpg
2026-12-02 08:47:25 UTC  CROP  P02 P02_c01.jpg scan_box=441,1883,1041,2022 size=700x162 on=G06
2026-12-02 08:47:25 UTC  CROP  P03 P03_c01.jpg scan_box=1164,1778,1376,1862 size=700x277 on=G06
2026-12-02 08:47:26 UTC  CROP  P04 P04_c01.jpg scan_box=530,1471,1481,1660 size=700x139 on=page.jpg
2026-12-02 08:47:26 UTC  CROP  P04 P04_c02.jpg scan_box=526,1255,1484,1534 size=700x204 on=page.jpg
2026-12-02 08:47:26 UTC  CROP  P05 P05_c01.jpg scan_box=825,1096,1195,1256 size=700x303 on=G04
2026-12-02 08:47:26 UTC  CROP  P06 P06_c01.jpg scan_box=298,1021,601,1243 size=700x513 on=G04
2026-12-02 08:47:26 UTC  CROP  P06 P06_c02.jpg scan_box=712,970,1472,1072 size=700x94 on=G04
2026-12-02 08:47:26 UTC  CROP  P07 P07_c01.jpg scan_box=169,838,526,1009 size=700x335 on=G04
2026-12-02 08:47:26 UTC  CROP  P08 P08_c01.jpg scan_box=795,803,1333,950 size=700x191 on=G03
2026-12-02 08:47:27 UTC  CROP  P08 P08_c02.jpg scan_box=795,736,1009,828 size=700x301 on=G03
2026-12-02 08:47:27 UTC  CROP  P09 P09_c01.jpg scan_box=541,805,804,917 size=700x298 on=G03
2026-12-02 08:47:27 UTC  CROP  P10 P10_c01.jpg scan_box=543,808,810,901 size=700x244 on=G03
2026-12-02 08:47:27 UTC  CROP  P11 P11_c01.jpg scan_box=63,620,497,838 size=700x352 on=G03
2026-12-02 08:47:28 UTC  CROP  P12 P12_c01.jpg scan_box=948,350,1168,410 size=700x191 on=G02
2026-12-02 08:47:28 UTC  CROP  P13 P13_c01.jpg scan_box=725,346,957,436 size=700x272 on=G02
2026-12-02 08:47:28 UTC  CROP  P13 P13_c02.jpg scan_box=264,375,727,460 size=700x129 on=G02
2026-12-02 08:47:29 UTC  CROP  P14 P14_c01.jpg scan_box=593,263,915,344 size=700x176 on=G02
2026-12-02 08:47:29 UTC  CROP  P15 P15_c01.jpg scan_box=135,279,394,407 size=700x346 on=G01
2026-12-02 08:47:29 UTC  CROP  P16 P16_c01.jpg scan_box=588,198,1030,267 size=700x109 on=G02
2026-12-02 08:47:29 UTC  CROP  P17 P17_c01.jpg scan_box=767,144,902,214 size=700x363 on=G01
2026-12-02 08:47:29 UTC  CROP  P19 P19_c01.jpg scan_box=274,87,442,166 size=700x329 on=G01
2026-12-02 08:47:29 UTC  CROP  P20 P20_c01.jpg scan_box=869,13,1118,84 size=700x200 on=G01
2026-12-02 08:47:29 UTC  CROP  P20 P20_c02.jpg scan_box=596,36,814,81 size=700x144 on=G01
2026-12-02 08:47:30 UTC  CROP  P21 P21_c01.jpg scan_box=488,11,817,53 size=700x89 on=G01
2026-12-02 08:48:37 UTC  READINGS  places=21 letters=42 seen_sha256=9a727e40a1a69aeea599b0d52bf3f82daf7b12e4c4973180880fb8281bdd2d3e
2026-12-02 08:50:14 UTC  CROP  P10 P10_c02.jpg scan_box=61,616,502,851 size=700x373 on=G03
2026-12-02 08:50:14 UTC  CROP  P11 P11_c02.jpg scan_box=265,367,923,601 size=700x249 on=G02
2026-12-02 08:50:14 UTC  CROP  P17 P17_c02.jpg scan_box=278,156,436,223 size=700x297 on=G01
2026-12-02 08:50:14 UTC  CROP  X01 X01_c01.jpg scan_box=371,203,549,272 size=700x271 on=G01
2026-12-02 08:52:34 UTC  APPLY  places=21 changed=13 page_sha256=3aa5f8eb1483d661984a1a2f495ec0c908945073c6e0a8364ca33a589e464e99 answers_sha256=23b60747f4447114250aea7c6d555e2e7a887cb20877a99f9c77911780dda29d unknown_commands=0
2026-12-02 08:52:34 UTC  DONE  all conditions hold
2026-12-02 08:55:18 UTC  DONE  all conditions hold
```
