# How the run worked: P79_07_79_155

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_07_79_155

Page: cote 79, scan 155. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 07:59:41 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=33
2026-12-02 08:01:07 UTC  CROP  P01 P01_c01.jpg scan_box=1505,33,1666,135 size=700x443
2026-12-02 08:01:07 UTC  CROP  P02 P02_c01.jpg scan_box=680,149,750,252 size=476x700
2026-12-02 08:01:07 UTC  CROP  P02 P02_c02.jpg scan_box=749,180,983,294 size=700x341
2026-12-02 08:01:07 UTC  CROP  P03 P03_c01.jpg scan_box=484,405,721,492 size=700x257
2026-12-02 08:01:07 UTC  CROP  P05 P05_c01.jpg scan_box=1206,541,1549,633 size=700x188
2026-12-02 08:01:08 UTC  CROP  P09 P09_c01.jpg scan_box=1223,708,1534,816 size=700x243
2026-12-02 08:01:08 UTC  CROP  P11 P11_c01.jpg scan_box=440,981,686,1061 size=700x228
2026-12-02 08:01:08 UTC  CROP  P12 P12_c01.jpg scan_box=711,946,1146,1028 size=700x132
2026-12-02 08:01:08 UTC  CROP  P13 P13_c01.jpg scan_box=1314,885,1440,970 size=700x472
2026-12-02 08:01:08 UTC  CROP  P21 P21_c01.jpg scan_box=288,1871,397,1960 size=700x572
2026-12-02 08:01:08 UTC  CROP  P23 P23_c01.jpg scan_box=642,1813,753,1897 size=700x530
2026-12-02 08:01:08 UTC  CROP  P24 P24_c01.jpg scan_box=946,1783,1077,1863 size=700x427
2026-12-02 08:01:08 UTC  CROP  P26 P26_c01.jpg scan_box=1359,1818,1659,1938 size=700x280
2026-12-02 08:01:09 UTC  CROP  P28 P28_c01.jpg scan_box=747,1930,1249,2064 size=700x187
2026-12-02 08:01:09 UTC  CROP  P30 P30_c01.jpg scan_box=1288,2024,1594,2128 size=700x238
2026-12-02 08:01:09 UTC  CROP  P32 P32_c01.jpg scan_box=966,2162,1082,2262 size=700x603
2026-12-02 08:01:09 UTC  CROP  P33 P33_c01.jpg scan_box=648,2245,912,2346 size=700x268
2026-12-02 08:01:09 UTC  CROP  P33 P33_c02.jpg scan_box=1320,2155,1657,2332 size=700x368
2026-12-02 08:01:09 UTC  CROP  P20 P20_c01.jpg scan_box=920,1499,1082,1594 size=700x410
2026-12-02 08:02:44 UTC  READINGS  places=18 letters=36 seen_sha256=f8182f68766cd929237684ae7ab865f98a2e17afe32f95c3359852e917b9bc3e
2026-12-02 08:04:50 UTC  APPLY  places=18 changed=3 page_sha256=aa83f9513e7f143c6011bb9c2755a192b3e4c42b17fadc10263318d59a0930fb answers_sha256=ffa5bfdeafda888e6a6d1e16513155031ca5dcbd4db5b809836dcde016359374 unknown_commands=0
2026-12-02 08:04:50 UTC  DONE  all conditions hold
2026-12-02 08:28:32 UTC  APPLY  places=18 changed=3 page_sha256=aa83f9513e7f143c6011bb9c2755a192b3e4c42b17fadc10263318d59a0930fb answers_sha256=fc0b02074b7d7aa278e24815ad5591560c7f8e1b8e4a97daf23a50494c59de10 unknown_commands=0
2026-12-02 08:28:32 UTC  DONE  all conditions hold
2026-12-02 08:32:37 UTC  DONE  all conditions hold
```
