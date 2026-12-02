# How the run worked: Q156x4s_02_156-4_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_02_156-4_023

Page: cote 156-4, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 16:29:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:03:25 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=34
2026-12-02 16:05:12 UTC  CROP  P06 P06_c01.jpg scan_box=505,643,623,712 size=700x409
2026-12-02 16:05:12 UTC  CROP  P07 P07_c01.jpg scan_box=1225,647,1395,712 size=700x268
2026-12-02 16:05:12 UTC  CROP  P08 P08_c01.jpg scan_box=517,733,823,842 size=700x249
2026-12-02 16:05:12 UTC  CROP  P08 P08_c02.jpg scan_box=1217,705,1589,841 size=700x256
2026-12-02 16:05:13 UTC  CROP  P09 P09_c01.jpg scan_box=298,847,453,927 size=700x361
2026-12-02 16:05:13 UTC  CROP  P14 P14_c01.jpg scan_box=683,1193,833,1304 size=700x518
2026-12-02 16:05:13 UTC  CROP  P22 P22_c01.jpg scan_box=1021,1618,1634,1684 size=700x75
2026-12-02 16:05:13 UTC  CROP  P23 P23_c01.jpg scan_box=284,1655,466,1781 size=700x485
2026-12-02 16:05:13 UTC  CROP  P24 P24_c01.jpg scan_box=885,1721,1599,1820 size=700x97
2026-12-02 16:05:14 UTC  CROP  P25 P25_c01.jpg scan_box=1190,1796,1566,1914 size=700x220
2026-12-02 16:05:14 UTC  CROP  P26 P26_c01.jpg scan_box=1179,1914,1546,2013 size=700x189
2026-12-02 16:05:14 UTC  CROP  P27 P27_c01.jpg scan_box=518,2049,701,2130 size=700x310
2026-12-02 16:05:14 UTC  CROP  P28 P28_c01.jpg scan_box=712,2011,1023,2123 size=700x252
2026-12-02 16:05:15 UTC  CROP  P29 P29_c01.jpg scan_box=1307,2011,1518,2116 size=700x348
2026-12-02 16:05:15 UTC  CROP  P30 P30_c01.jpg scan_box=445,2109,543,2209 size=686x700
2026-12-02 16:05:15 UTC  CROP  P31 P31_c01.jpg scan_box=558,2114,731,2200 size=700x348
2026-12-02 16:05:15 UTC  CROP  P32 P32_c01.jpg scan_box=991,2104,1216,2206 size=700x317
2026-12-02 16:05:15 UTC  CROP  P33 P33_c01.jpg scan_box=1275,2082,1505,2169 size=700x265
2026-12-02 16:05:16 UTC  CROP  P34 P34_c01.jpg scan_box=1203,2218,1636,2338 size=700x194
2026-12-02 16:05:16 UTC  CROP  P35 P35_c01.jpg scan_box=15,1893,302,2258 size=550x700 on=G05
2026-12-02 16:05:16 UTC  CROP  X01 X01_c01.jpg scan_box=282,2125,379,2204 size=700x570 on=G05
2026-12-02 16:23:46 UTC  READINGS  places=19 letters=30 seen_sha256=e067e92ca80c8bd3eaa9ff40b8ba42346cccc31094f90ec6eedee0e0ac868df8
2026-12-02 16:28:05 UTC  APPLY  places=19 changed=10 page_sha256=4945358928fa46d31177feea33c23adf7118b12ed89719e34d6ddc58b8f9584c answers_sha256=17c3b35954d66ae81af58324140472257e3260c69eef00cb799198031a0197a5 unknown_commands=0
2026-12-02 16:28:05 UTC  DONE  all conditions hold
2026-12-02 16:29:11 UTC  DONE  all conditions hold
```
