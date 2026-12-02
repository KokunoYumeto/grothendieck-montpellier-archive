# How the run worked: Q67_11_67_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_11_67_061

Page: cote 67, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:35:22 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=20
2026-12-02 11:37:03 UTC  CROP  P01 P01_c01.jpg scan_box=705,31,769,100 size=649x700 on=page.jpg
2026-12-02 11:37:04 UTC  CROP  P03 P03_c01.jpg scan_box=1086,158,1140,223 size=582x700
2026-12-02 11:37:04 UTC  CROP  P04 P04_c01.jpg scan_box=1235,165,1334,226 size=700x431
2026-12-02 11:37:04 UTC  CROP  P05 P05_c01.jpg scan_box=322,267,616,333 size=700x157
2026-12-02 11:37:04 UTC  CROP  P06 P06_c01.jpg scan_box=1398,215,1617,279 size=700x205
2026-12-02 11:37:04 UTC  CROP  P07 P07_c01.jpg scan_box=324,361,604,446 size=700x212
2026-12-02 11:37:04 UTC  CROP  P08 P08_c01.jpg scan_box=729,514,1134,640 size=700x218
2026-12-02 11:37:05 UTC  CROP  P11 P11_c01.jpg scan_box=416,850,819,970 size=700x208
2026-12-02 11:37:05 UTC  CROP  P12 P12_c01.jpg scan_box=251,1198,403,1315 size=700x539
2026-12-02 11:37:05 UTC  CROP  P13 P13_c01.jpg scan_box=766,1338,933,1417 size=700x331
2026-12-02 11:37:05 UTC  CROP  P14 P14_c01.jpg scan_box=459,1500,624,1572 size=700x305
2026-12-02 11:37:05 UTC  CROP  P15 P15_c01.jpg scan_box=727,1670,824,1723 size=700x382
2026-12-02 11:37:06 UTC  CROP  P16 P16_c01.jpg scan_box=1213,1711,1553,1797 size=700x177
2026-12-02 11:37:06 UTC  CROP  P17 P17_c01.jpg scan_box=1244,1870,1483,1951 size=700x237
2026-12-02 11:37:06 UTC  CROP  P18 P18_c01.jpg scan_box=800,1945,1073,2064 size=700x305
2026-12-02 11:37:06 UTC  CROP  P19 P19_c01.jpg scan_box=260,2123,493,2233 size=700x330
2026-12-02 11:37:06 UTC  CROP  P20 P20_c01.jpg scan_box=1404,2203,1647,2296 size=700x268
2026-12-02 11:37:06 UTC  CROP  P21 P21_c01.jpg scan_box=34,176,462,656 size=624x700
2026-12-02 11:37:07 UTC  CROP  P21 P21_c02.jpg scan_box=9,473,468,891 size=700x637
2026-12-02 11:39:05 UTC  READINGS  places=18 letters=36 seen_sha256=2f33ad485a9c8d0e365248b2f639c10952f13d454db1cc8ffb1d0b6e37b2638b
2026-12-02 11:40:33 UTC  CROP  P14 P14_c02.jpg scan_box=191,1500,608,1597 size=700x163
2026-12-02 11:40:33 UTC  CROP  X01 X01_c01.jpg scan_box=269,860,429,957 size=700x424 on=G02
2026-12-02 11:43:57 UTC  APPLY  places=18 changed=10 page_sha256=f55f0288bee9c936e8475b3956a48d8f7a376711b686abbdf2c32cacebbe125a answers_sha256=943809ecd4b617eb9d161e207fc5a3a8a54e5366ea6f8c954d21d19459161c55 unknown_commands=0
2026-12-02 11:43:57 UTC  DONE  all conditions hold
2026-12-02 12:19:38 UTC  DONE  all conditions hold
```
