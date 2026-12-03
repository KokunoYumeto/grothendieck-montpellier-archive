# How the run worked: Q137_09_137_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_09_137_038

Page: cote 137, scan 38. Written by tools/done.py from out/progress.log, 2026-12-03 19:09:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:05:18 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=20
2026-12-03 19:06:03 UTC  CROP  P01 P01_c01.jpg scan_box=998,45,1321,137 size=700x199
2026-12-03 19:06:03 UTC  CROP  P02 P02_c01.jpg scan_box=285,137,370,214 size=700x634
2026-12-03 19:06:03 UTC  CROP  P03 P03_c01.jpg scan_box=646,156,935,217 size=700x148
2026-12-03 19:06:03 UTC  CROP  P04 P04_c01.jpg scan_box=297,307,392,385 size=700x575
2026-12-03 19:06:04 UTC  CROP  P05 P05_c01.jpg scan_box=441,312,581,386 size=700x370
2026-12-03 19:06:04 UTC  CROP  P06 P06_c01.jpg scan_box=1069,241,1530,386 size=700x220 on=page.jpg
2026-12-03 19:06:04 UTC  CROP  P08 P08_c01.jpg scan_box=1139,389,1511,464 size=700x141 on=page.jpg
2026-12-03 19:06:04 UTC  CROP  P09 P09_c01.jpg scan_box=359,696,451,771 size=700x571
2026-12-03 19:06:04 UTC  CROP  P10 P10_c01.jpg scan_box=361,738,708,858 size=700x242
2026-12-03 19:06:04 UTC  CROP  P12 P12_c01.jpg scan_box=794,867,1117,945 size=700x169
2026-12-03 19:06:04 UTC  CROP  P13 P13_c01.jpg scan_box=1144,857,1353,932 size=700x251
2026-12-03 19:06:05 UTC  CROP  P14 P14_c01.jpg scan_box=518,1092,851,1150 size=700x122
2026-12-03 19:06:05 UTC  CROP  P15 P15_c01.jpg scan_box=560,1376,1129,1517 size=700x173 on=page.jpg
2026-12-03 19:06:05 UTC  CROP  P15 P15_c02.jpg scan_box=1072,1372,1526,1514 size=700x219 on=page.jpg
2026-12-03 19:06:05 UTC  CROP  P16 P16_c01.jpg scan_box=512,1612,937,1725 size=700x186
2026-12-03 19:06:05 UTC  CROP  P16 P16_c02.jpg scan_box=488,1724,872,1820 size=700x175
2026-12-03 19:06:05 UTC  CROP  P16 P16_c03.jpg scan_box=954,1611,1356,1808 size=700x343
2026-12-03 19:06:05 UTC  CROP  P17 P17_c01.jpg scan_box=882,1826,1312,1908 size=700x133
2026-12-03 19:06:05 UTC  CROP  P18 P18_c01.jpg scan_box=789,1888,1131,1952 size=700x131
2026-12-03 19:06:06 UTC  CROP  P19 P19_c01.jpg scan_box=965,1915,1419,2002 size=700x134
2026-12-03 19:06:06 UTC  CROP  P20 P20_c01.jpg scan_box=731,2070,946,2126 size=700x182
2026-12-03 19:07:18 UTC  READINGS  places=18 letters=36 seen_sha256=c2eb7eacf101ae6817a99e60890e60247f4c7b1e78ba5dd3663f7b38d83b6a92
2026-12-03 19:08:16 UTC  CROP  X01 X01_c01.jpg scan_box=369,1823,861,1914 size=700x129 on=G04
2026-12-03 19:09:35 UTC  APPLY  places=18 changed=9 page_sha256=23f01234a7503f1453246124e3aba1d93b25c2b1f7a44714d4a2e109daf88bee answers_sha256=da4de0c8c7c0e64ef9090d4eea59f5e154b0e42f62d1c1d2bf3b1700bc142659 unknown_commands=0
2026-12-03 19:09:35 UTC  DONE  all conditions hold
```
