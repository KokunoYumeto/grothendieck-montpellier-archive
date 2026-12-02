# How the run worked: Q84_06_84_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_06_84_082

Page: cote 84, scan 82. Written by tools/done.py from out/progress.log, 2026-12-02 09:39:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:03:55 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=26
2026-12-02 09:04:59 UTC  CROP  P01 P01_c01.jpg scan_box=806,51,1140,129 size=700x163
2026-12-02 09:04:59 UTC  CROP  P04 P04_c01.jpg scan_box=598,300,778,377 size=700x299
2026-12-02 09:04:59 UTC  CROP  P05 P05_c01.jpg scan_box=986,305,1138,375 size=700x322
2026-12-02 09:04:59 UTC  CROP  P09 P09_c01.jpg scan_box=1340,451,1603,547 size=700x256
2026-12-02 09:05:00 UTC  CROP  P14 P14_c01.jpg scan_box=769,864,909,959 size=700x475
2026-12-02 09:05:00 UTC  CROP  P15 P15_c01.jpg scan_box=1193,883,1351,960 size=700x341
2026-12-02 09:05:00 UTC  CROP  P16 P16_c01.jpg scan_box=798,1068,939,1152 size=700x417
2026-12-02 09:05:00 UTC  CROP  P17 P17_c01.jpg scan_box=577,1164,769,1268 size=700x379
2026-12-02 09:05:00 UTC  CROP  P18 P18_c01.jpg scan_box=529,1230,1094,1383 size=700x190
2026-12-02 09:05:00 UTC  CROP  P19 P19_c01.jpg scan_box=434,1369,858,1461 size=700x152
2026-12-02 09:05:01 UTC  CROP  P21 P21_c01.jpg scan_box=630,1567,1216,1663 size=700x115
2026-12-02 09:05:01 UTC  CROP  P21 P21_c02.jpg scan_box=641,1655,1139,1740 size=700x119
2026-12-02 09:05:01 UTC  CROP  P22 P22_c01.jpg scan_box=240,1812,389,1886 size=700x348
2026-12-02 09:05:01 UTC  CROP  P24 P24_c01.jpg scan_box=1290,1880,1625,1949 size=700x144
2026-12-02 09:05:01 UTC  CROP  P25 P25_c01.jpg scan_box=1022,1971,1189,2090 size=700x499
2026-12-02 09:05:01 UTC  CROP  P25 P25_c02.jpg scan_box=1433,1964,1666,2087 size=700x370
2026-12-02 09:05:02 UTC  CROP  P26 P26_c01.jpg scan_box=424,2268,825,2340 size=700x126
2026-12-02 09:05:02 UTC  CROP  P26 P26_c02.jpg scan_box=994,2245,1383,2334 size=700x160
2026-12-02 09:06:37 UTC  READINGS  places=19 letters=36 seen_sha256=53fca8b6004de2c95cf56393fbe60b29b1b3b7554d6cf0f8363ee6e5ca0bc8a8
2026-12-02 09:07:42 UTC  CROP  P25 P25_c03.jpg scan_box=966,2077,1055,2137 size=700x472 on=G05
2026-12-02 09:07:42 UTC  CROP  P26 P26_c03.jpg scan_box=647,2268,811,2338 size=700x299
2026-12-02 09:07:42 UTC  CROP  X01 X01_c01.jpg scan_box=1198,1361,1308,1445 size=700x535 on=G03
2026-12-02 09:09:14 UTC  APPLY  places=19 changed=8 page_sha256=858749b7f510b537dfd7eaf1c91baa722b1ca3ee025d79b32e64512111b7443a answers_sha256=643bf6f00dec4df604ef7e80778083f2c9ed27789794143bf9ba7b89afbc48e5 unknown_commands=0
2026-12-02 09:09:14 UTC  DONE  all conditions hold
2026-12-02 09:39:59 UTC  DONE  all conditions hold
```
