# How the run worked: Q46_10_46_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_10_46_011

Page: cote 46, scan 11. Written by tools/done.py from out/progress.log, 2026-12-03 15:03:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:56:33 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=22
2026-12-03 14:57:39 UTC  CROP  P01 P01_c01.jpg scan_box=290,91,521,192 size=700x306
2026-12-03 14:57:39 UTC  CROP  P01 P01_c02.jpg scan_box=282,214,379,292 size=700x563
2026-12-03 14:57:39 UTC  CROP  P01 P01_c03.jpg scan_box=300,343,382,420 size=700x657
2026-12-03 14:57:40 UTC  CROP  P03 P03_c01.jpg scan_box=774,449,909,541 size=700x477
2026-12-03 14:57:40 UTC  CROP  P04 P04_c01.jpg scan_box=800,528,902,604 size=700x522
2026-12-03 14:57:40 UTC  CROP  P05 P05_c01.jpg scan_box=349,726,480,798 size=700x385
2026-12-03 14:57:40 UTC  CROP  P06 P06_c01.jpg scan_box=382,799,507,869 size=700x392
2026-12-03 14:57:40 UTC  CROP  P08 P08_c01.jpg scan_box=170,1102,237,1174 size=651x700
2026-12-03 14:57:41 UTC  CROP  P11 P11_c01.jpg scan_box=1176,1235,1436,1300 size=700x175
2026-12-03 14:57:41 UTC  CROP  P14 P14_c01.jpg scan_box=595,1493,964,1562 size=700x131
2026-12-03 14:57:41 UTC  CROP  P15 P15_c01.jpg scan_box=1354,1535,1510,1585 size=700x224
2026-12-03 14:57:41 UTC  CROP  P16 P16_c01.jpg scan_box=624,1665,862,1742 size=700x226
2026-12-03 14:57:41 UTC  CROP  P18 P18_c01.jpg scan_box=1155,1843,1276,1908 size=700x376
2026-12-03 14:57:41 UTC  CROP  P19 P19_c01.jpg scan_box=957,1912,1045,1978 size=700x525
2026-12-03 14:57:42 UTC  CROP  P20 P20_c01.jpg scan_box=1436,1888,1617,1964 size=700x294
2026-12-03 14:57:42 UTC  CROP  P21 P21_c01.jpg scan_box=1201,1971,1433,2042 size=700x214
2026-12-03 14:57:42 UTC  CROP  P22 P22_c01.jpg scan_box=1381,1968,1515,2022 size=700x282
2026-12-03 14:57:42 UTC  CROP  X01 X01_c01.jpg scan_box=1144,1006,1216,1062 size=700x544 on=G03
2026-12-03 14:58:42 UTC  CROP  P17 P17_c01.jpg scan_box=876,1673,1120,1730 size=700x164
2026-12-03 14:59:32 UTC  READINGS  places=16 letters=30 seen_sha256=c557a47fb6a8b0c4191db6eb4ae16e23ecb7b08e4ca4132116951f8c740c33a3
2026-12-03 15:03:15 UTC  APPLY  places=16 changed=8 page_sha256=3227001bc2748aaa4237727329775467c3fe6f8164f5f4cc628095fd1557bdeb answers_sha256=895ea0137122f9d2965c75e2ada6c6d53533f17517634673b9f567a6d7c82e4b unknown_commands=0
2026-12-03 15:03:15 UTC  DONE  all conditions hold
```
