# How the run worked: Q46_09_46_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_09_46_006

Page: cote 46, scan 6. Written by tools/done.py from out/progress.log, 2026-12-03 15:03:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:00:16 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=21
2026-12-03 15:01:07 UTC  CROP  P01 P01_c01.jpg scan_box=1054,205,1294,278 size=700x213
2026-12-03 15:01:07 UTC  CROP  P03 P03_c01.jpg scan_box=333,286,575,364 size=700x226
2026-12-03 15:01:07 UTC  CROP  P04 P04_c01.jpg scan_box=1412,500,1527,578 size=700x475
2026-12-03 15:01:07 UTC  CROP  P09 P09_c01.jpg scan_box=690,917,960,1000 size=700x215
2026-12-03 15:01:07 UTC  CROP  P10 P10_c01.jpg scan_box=1011,882,1315,1043 size=700x371
2026-12-03 15:01:08 UTC  CROP  P10 P10_c02.jpg scan_box=1030,1038,1308,1142 size=700x262
2026-12-03 15:01:08 UTC  CROP  P12 P12_c01.jpg scan_box=384,1208,686,1318 size=700x255
2026-12-03 15:01:08 UTC  CROP  P14 P14_c01.jpg scan_box=598,1511,991,1623 size=700x199
2026-12-03 15:01:08 UTC  CROP  P15 P15_c01.jpg scan_box=1624,1612,1717,1679 size=700x504
2026-12-03 15:01:08 UTC  CROP  P17 P17_c01.jpg scan_box=1319,1879,1386,1952 size=642x700
2026-12-03 15:01:08 UTC  CROP  P19 P19_c01.jpg scan_box=1392,1999,1629,2065 size=700x195
2026-12-03 15:01:09 UTC  CROP  P21 P21_c01.jpg scan_box=1413,2170,1779,2264 size=700x180
2026-12-03 15:02:09 UTC  READINGS  places=13 letters=26 seen_sha256=b6492c3c6321d2473026e8e91557b61ec9a632be91c390b7ab75d1cf9056da6d
2026-12-03 15:02:26 UTC  CROP  P10 P10_c03.jpg scan_box=1043,1034,1193,1153 size=700x555 on=page.jpg
2026-12-03 15:02:26 UTC  CROP  X01 X01_c01.jpg scan_box=154,81,763,170 size=700x102 on=page.jpg
2026-12-03 15:03:45 UTC  APPLY  places=13 changed=5 page_sha256=6a804d0fda41d73b44dec2c1c8d59bdd8ce6ce7eda8173b4ff37198bdfd17b34 answers_sha256=971e04e842f82357c545eb16e66a1339b9f697e3ffe85fc2dfff729ff90037b9 unknown_commands=0
2026-12-03 15:03:45 UTC  DONE  all conditions hold
```
