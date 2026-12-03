# How the run worked: Q157x4_52_157-4_261

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_52_157-4_261

Page: cote 157-4, scan 261. Written by tools/done.py from out/progress.log, 2026-12-03 15:07:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:04:24 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=33
2026-12-03 15:05:17 UTC  CROP  P03 P03_c01.jpg scan_box=594,461,765,546 size=700x348
2026-12-03 15:05:17 UTC  CROP  P06 P06_c01.jpg scan_box=395,605,549,684 size=700x359
2026-12-03 15:05:18 UTC  CROP  P09 P09_c01.jpg scan_box=1387,558,1647,611 size=700x143
2026-12-03 15:05:18 UTC  CROP  P10 P10_c01.jpg scan_box=888,608,1017,692 size=700x456
2026-12-03 15:05:19 UTC  CROP  P11 P11_c01.jpg scan_box=1007,605,1129,686 size=700x465
2026-12-03 15:05:20 UTC  CROP  P16 P16_c01.jpg scan_box=334,1031,429,1115 size=700x619
2026-12-03 15:05:20 UTC  CROP  P17 P17_c01.jpg scan_box=423,1001,675,1103 size=700x283
2026-12-03 15:05:20 UTC  CROP  P22 P22_c01.jpg scan_box=581,1603,1046,1715 size=700x169
2026-12-03 15:05:21 UTC  CROP  P23 P23_c01.jpg scan_box=626,1705,734,1791 size=700x557
2026-12-03 15:05:21 UTC  CROP  P24 P24_c01.jpg scan_box=1064,1621,1512,1739 size=700x184
2026-12-03 15:05:22 UTC  CROP  P33 P33_c01.jpg scan_box=1430,2229,1602,2317 size=700x358
2026-12-03 15:06:05 UTC  READINGS  places=11 letters=11 seen_sha256=ed3812d4833df1b28b6180a516f0a36369018965585e9fab24f96ed7d3c19a53
2026-12-03 15:07:33 UTC  APPLY  places=11 changed=9 page_sha256=1ef9cd6dcd8bfb8e9e5917ccff6b8f8672722fa58a010a7a21506057b6c49fb0 answers_sha256=46aba061d46a065a3b2fc88de222cc047fc540cafb6c2ff39c871a4288a019d0 unknown_commands=0
2026-12-03 15:07:33 UTC  DONE  all conditions hold
```
