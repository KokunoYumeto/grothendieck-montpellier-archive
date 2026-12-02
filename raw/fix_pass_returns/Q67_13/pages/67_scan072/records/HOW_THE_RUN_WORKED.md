# How the run worked: Q67_13_67_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_13_67_072

Page: cote 67, scan 72. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:13:25 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=28
2026-12-02 09:14:28 UTC  CROP  P01 P01_c01.jpg scan_box=1160,62,1542,169 size=700x196
2026-12-02 09:14:28 UTC  CROP  P02 P02_c01.jpg scan_box=486,152,600,229 size=700x473
2026-12-02 09:14:29 UTC  CROP  P04 P04_c01.jpg scan_box=1455,244,1657,321 size=700x267
2026-12-02 09:14:29 UTC  CROP  P05 P05_c01.jpg scan_box=530,392,661,445 size=700x283
2026-12-02 09:14:29 UTC  CROP  P06 P06_c01.jpg scan_box=1283,332,1634,430 size=700x195
2026-12-02 09:14:29 UTC  CROP  P07 P07_c01.jpg scan_box=330,575,433,646 size=700x483
2026-12-02 09:14:29 UTC  CROP  P09 P09_c01.jpg scan_box=586,568,860,645 size=700x197
2026-12-02 09:14:29 UTC  CROP  P10 P10_c01.jpg scan_box=330,780,546,865 size=700x275
2026-12-02 09:14:30 UTC  CROP  P11 P11_c01.jpg scan_box=801,800,1334,933 size=700x175
2026-12-02 09:14:30 UTC  CROP  P13 P13_c01.jpg scan_box=1402,1059,1650,1155 size=700x271
2026-12-02 09:14:30 UTC  CROP  P14 P14_c01.jpg scan_box=740,1187,1007,1318 size=700x343
2026-12-02 09:14:30 UTC  CROP  P15 P15_c01.jpg scan_box=1344,1200,1631,1317 size=700x285
2026-12-02 09:14:30 UTC  CROP  P17 P17_c01.jpg scan_box=1023,1412,1484,1539 size=700x193
2026-12-02 09:14:30 UTC  CROP  P18 P18_c01.jpg scan_box=414,1583,677,1683 size=700x266
2026-12-02 09:14:30 UTC  CROP  P22 P22_c01.jpg scan_box=593,1661,922,1760 size=700x211
2026-12-02 09:14:31 UTC  CROP  P23 P23_c01.jpg scan_box=1480,1644,1573,1725 size=700x610
2026-12-02 09:14:31 UTC  CROP  P24 P24_c01.jpg scan_box=1195,1753,1371,1849 size=700x382
2026-12-02 09:14:31 UTC  CROP  P25 P25_c01.jpg scan_box=888,1852,1252,1958 size=700x204
2026-12-02 09:14:31 UTC  CROP  P27 P27_c01.jpg scan_box=512,2225,609,2302 size=700x556
2026-12-02 09:15:44 UTC  READINGS  places=22 letters=42 seen_sha256=3e677f2c9786f3ac7670fbd560790944ba771d85ee0672be69921aa8b1064d11
2026-12-02 09:17:21 UTC  CROP  P20 P20_c01.jpg scan_box=1120,1548,1326,1673 size=700x425 on=G04
2026-12-02 09:17:22 UTC  CROP  P16 P16_c01.jpg scan_box=1423,1309,1664,1400 size=700x264
2026-12-02 09:17:22 UTC  CROP  P24 P24_c02.jpg scan_box=1363,1742,1656,1824 size=700x196
2026-12-02 09:19:06 UTC  APPLY  places=22 changed=11 page_sha256=b2159e16eaccd1b44f4dc9193dcd075a05d6b04f20b51e074b52085795b2e69d answers_sha256=afb3789b7a9075c0bc9c1dfa61b1b5d117e50a75653de60621afc37bde562aba unknown_commands=0
2026-12-02 09:19:06 UTC  DONE  all conditions hold
2026-12-02 09:43:20 UTC  APPLY  places=22 changed=11 page_sha256=b2159e16eaccd1b44f4dc9193dcd075a05d6b04f20b51e074b52085795b2e69d answers_sha256=68418e2808f95b2d0eaecf08223779ab10de6c208b5433ac0bd1100f60016449 unknown_commands=0
2026-12-02 09:43:20 UTC  DONE  all conditions hold
2026-12-02 09:48:02 UTC  DONE  all conditions hold
```
