# How the run worked: Q84_17_84_119

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_17_84_119

Page: cote 84, scan 119. Written by tools/done.py from out/progress.log, 2026-12-02 12:00:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:22:07 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=25
2026-12-02 11:24:25 UTC  CROP  P01 P01_c01.jpg scan_box=737,69,815,120 size=700x458
2026-12-02 11:24:25 UTC  CROP  P02 P02_c01.jpg scan_box=1012,65,1182,127 size=700x255
2026-12-02 11:24:25 UTC  CROP  P03 P03_c01.jpg scan_box=217,143,378,226 size=700x361
2026-12-02 11:24:26 UTC  CROP  P03 P03_c02.jpg scan_box=449,152,606,201 size=700x218
2026-12-02 11:24:26 UTC  CROP  P04 P04_c01.jpg scan_box=832,487,1234,602 size=700x200
2026-12-02 11:24:26 UTC  CROP  P05 P05_c01.jpg scan_box=487,714,665,786 size=700x283
2026-12-02 11:24:26 UTC  CROP  P06 P06_c01.jpg scan_box=685,936,1031,1028 size=700x186
2026-12-02 11:24:26 UTC  CROP  P07 P07_c01.jpg scan_box=724,1141,850,1231 size=700x500
2026-12-02 11:24:26 UTC  CROP  P11 P11_c01.jpg scan_box=1106,1508,1401,1597 size=700x211
2026-12-02 11:24:27 UTC  CROP  P12 P12_c01.jpg scan_box=651,1628,1038,1712 size=700x152
2026-12-02 11:24:27 UTC  CROP  P13 P13_c01.jpg scan_box=607,2052,792,2126 size=700x280 on=G04
2026-12-02 11:24:27 UTC  CROP  P14 P14_c01.jpg scan_box=663,1687,879,1762 size=700x243
2026-12-02 11:24:27 UTC  CROP  P15 P15_c01.jpg scan_box=1140,1828,1404,1880 size=700x138 on=G05
2026-12-02 11:24:27 UTC  CROP  P16 P16_c01.jpg scan_box=494,1910,815,1992 size=700x179 on=G05
2026-12-02 11:24:28 UTC  CROP  P17 P17_c01.jpg scan_box=856,1898,1124,1972 size=700x193 on=G05
2026-12-02 11:24:28 UTC  CROP  P18 P18_c01.jpg scan_box=1154,1863,1465,1957 size=700x212 on=G05
2026-12-02 11:24:28 UTC  CROP  P19 P19_c01.jpg scan_box=795,1957,997,2041 size=700x291 on=G05
2026-12-02 11:24:28 UTC  CROP  P20 P20_c01.jpg scan_box=1214,1940,1412,2023 size=700x293 on=G05
2026-12-02 11:24:28 UTC  CROP  P21 P21_c01.jpg scan_box=1057,2048,1295,2138 size=700x265 on=G05
2026-12-02 11:24:28 UTC  CROP  P22 P22_c01.jpg scan_box=1105,2125,1272,2207 size=700x344 on=G05
2026-12-02 11:24:29 UTC  CROP  P25 P25_c01.jpg scan_box=1039,2246,1311,2329 size=700x214
2026-12-02 11:24:29 UTC  CROP  P25 P25_c02.jpg scan_box=1458,2242,1654,2336 size=700x336
2026-12-02 11:25:22 UTC  CROP  P13 P13_c02.jpg scan_box=590,1766,779,1834 size=700x252
2026-12-02 11:25:22 UTC  CROP  P25 P25_c03.jpg scan_box=1230,2258,1333,2327 size=700x469
2026-12-02 11:25:58 UTC  READINGS  places=21 letters=41 seen_sha256=30eba99c2dca12600d2cf655112b0eaefbb7fd4120a105f4a835f3be6772af25
2026-12-02 11:26:49 UTC  CROP  P05 P05_c02.jpg scan_box=757,713,879,790 size=700x442
2026-12-02 11:28:55 UTC  APPLY  places=21 changed=10 page_sha256=eda178aea94e2d6f473f3d36116a2310f9c3d326c24ed7ddb70aff94f8ea25f1 answers_sha256=a0fb5a2f56787c4781142e7dc64b6d0a8d6575be01835027545934298c04e346 unknown_commands=0
2026-12-02 11:28:55 UTC  DONE  all conditions hold
2026-12-02 12:00:09 UTC  DONE  all conditions hold
```
