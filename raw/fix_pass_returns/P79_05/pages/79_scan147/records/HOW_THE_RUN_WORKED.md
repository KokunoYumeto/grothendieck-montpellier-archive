# How the run worked: P79_05_79_147

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_05_79_147

Page: cote 79, scan 147. Written by tools/done.py from out/progress.log, 2026-12-02 08:37:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| PLAIN | 2 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 20 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 19 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:17:46 UTC  PLACES  places=30 pictures=4 his=0 placed_by_map=45
2026-12-02 08:19:38 UTC  CROP  P01 P01_c01.jpg scan_box=578,67,743,160 size=700x395
2026-12-02 08:19:38 UTC  CROP  P04 P04_c01.jpg scan_box=1318,69,1496,142 size=700x287
2026-12-02 08:19:38 UTC  CROP  P05 P05_c01.jpg scan_box=1085,152,1181,215 size=700x459
2026-12-02 08:19:38 UTC  CROP  P08 P08_c01.jpg scan_box=1445,245,1647,320 size=700x260
2026-12-02 08:19:39 UTC  CROP  P10 P10_c01.jpg scan_box=278,441,594,542 size=700x224
2026-12-02 08:19:39 UTC  CROP  P11 P11_c01.jpg scan_box=591,595,990,694 size=700x174
2026-12-02 08:19:39 UTC  CROP  P11 P11_c02.jpg scan_box=1115,588,1518,668 size=700x139
2026-12-02 08:19:39 UTC  CROP  P12 P12_c01.jpg scan_box=405,732,768,801 size=700x133
2026-12-02 08:19:39 UTC  CROP  P13 P13_c01.jpg scan_box=837,709,1011,800 size=700x366
2026-12-02 08:19:39 UTC  CROP  P14 P14_c01.jpg scan_box=1148,709,1320,787 size=700x317
2026-12-02 08:19:40 UTC  CROP  P15 P15_c01.jpg scan_box=519,814,791,915 size=700x260
2026-12-02 08:19:40 UTC  CROP  P17 P17_c01.jpg scan_box=473,852,1117,952 size=700x109
2026-12-02 08:19:40 UTC  CROP  P19 P19_c01.jpg scan_box=848,897,1047,967 size=700x246
2026-12-02 08:19:40 UTC  CROP  P23 P23_c01.jpg scan_box=914,995,1091,1076 size=700x320
2026-12-02 08:19:40 UTC  CROP  P25 P25_c01.jpg scan_box=621,1169,934,1256 size=700x195
2026-12-02 08:19:40 UTC  CROP  P25 P25_c02.jpg scan_box=1088,1138,1282,1224 size=700x310
2026-12-02 08:19:40 UTC  CROP  P27 P27_c01.jpg scan_box=547,1419,986,1564 size=700x231
2026-12-02 08:19:41 UTC  CROP  P27 P27_c02.jpg scan_box=950,1409,1567,1541 size=700x150
2026-12-02 08:19:41 UTC  CROP  P29 P29_c01.jpg scan_box=934,1548,1111,1621 size=700x289
2026-12-02 08:19:41 UTC  CROP  P31 P31_c01.jpg scan_box=696,1677,928,1742 size=700x196
2026-12-02 08:19:41 UTC  CROP  P32 P32_c01.jpg scan_box=520,1679,902,1793 size=700x209
2026-12-02 08:19:41 UTC  CROP  P32 P32_c02.jpg scan_box=881,1639,1603,1739 size=700x97
2026-12-02 08:19:41 UTC  CROP  P33 P33_c01.jpg scan_box=649,1734,922,1843 size=700x279
2026-12-02 08:19:42 UTC  CROP  P35 P35_c01.jpg scan_box=662,1812,1099,1938 size=700x202
2026-12-02 08:19:42 UTC  CROP  P38 P38_c01.jpg scan_box=914,1910,1035,1985 size=700x434
2026-12-02 08:19:42 UTC  CROP  P39 P39_c01.jpg scan_box=237,2032,521,2133 size=700x249
2026-12-02 08:19:42 UTC  CROP  P40 P40_c01.jpg scan_box=549,2019,786,2083 size=700x189
2026-12-02 08:19:42 UTC  CROP  P42 P42_c01.jpg scan_box=1297,1939,1615,2044 size=700x231
2026-12-02 08:19:42 UTC  CROP  P43 P43_c01.jpg scan_box=868,2039,1559,2182 size=700x145
2026-12-02 08:21:24 UTC  CROP  P01 P01_c02.jpg scan_box=774,67,914,143 size=700x380
2026-12-02 08:21:24 UTC  CROP  P17 P17_c02.jpg scan_box=473,868,897,949 size=700x134
2026-12-02 08:21:24 UTC  CROP  P27 P27_c03.jpg scan_box=1002,1410,1299,1513 size=700x243
2026-12-02 08:22:18 UTC  READINGS  places=30 letters=60 seen_sha256=dd7a1773a122498a2b43ff72ed7dcd1c6ce5b5cd3eae1c889793071f6d27d2a9
2026-12-02 08:22:43 UTC  CROP  P05 P05_c02.jpg scan_box=1104,160,1168,215 size=700x602
2026-12-02 08:22:43 UTC  CROP  P45 P45_c01.jpg scan_box=1344,2192,1641,2266 size=700x174
2026-12-02 08:26:52 UTC  APPLY  places=30 changed=7 page_sha256=22c4e6ef1aa85b4dc875a52a6c955b60e88c212b9fece8f2f0af16d09caa2aeb answers_sha256=fb4c00a7e0fd30032131a52f33346e6eb2fcc4a96fed158b638db572e7025aff unknown_commands=0
2026-12-02 08:26:52 UTC  DONE  all conditions hold
2026-12-02 08:32:07 UTC  APPLY  places=30 changed=7 page_sha256=22c4e6ef1aa85b4dc875a52a6c955b60e88c212b9fece8f2f0af16d09caa2aeb answers_sha256=ea2aad2e51729c4a37d12f84dc34d66e0772294e2658cd9874b556077a666bc1 unknown_commands=0
2026-12-02 08:32:07 UTC  DONE  all conditions hold
2026-12-02 08:36:37 UTC  DONE  all conditions hold
2026-12-02 08:37:09 UTC  DONE  all conditions hold
```
