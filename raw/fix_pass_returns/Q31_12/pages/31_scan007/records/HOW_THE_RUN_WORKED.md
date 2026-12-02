# How the run worked: Q31_12_31_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_12_31_007

Page: cote 31, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:54:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: P03 (none (G01 x0.85)).

## The log

```
2026-12-02 12:34:55 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=18
2026-12-02 12:35:54 UTC  CROP  P01 P01_c01.jpg scan_box=701,54,805,146 size=700x619
2026-12-02 12:35:54 UTC  CROP  P02 P02_c01.jpg scan_box=477,156,631,254 size=700x445
2026-12-02 12:35:54 UTC  CROP  P02 P02_c02.jpg scan_box=717,148,934,255 size=700x345
2026-12-02 12:35:54 UTC  CROP  P04 P04_c01.jpg scan_box=496,481,871,576 size=700x177
2026-12-02 12:35:55 UTC  CROP  P05 P05_c01.jpg scan_box=1099,496,1304,572 size=700x260
2026-12-02 12:35:55 UTC  CROP  P07 P07_c01.jpg scan_box=407,729,505,822 size=700x664
2026-12-02 12:35:55 UTC  CROP  P07 P07_c02.jpg scan_box=666,726,779,816 size=700x558
2026-12-02 12:35:55 UTC  CROP  P08 P08_c01.jpg scan_box=711,1065,1380,1167 size=700x107
2026-12-02 12:35:56 UTC  CROP  P10 P10_c01.jpg scan_box=850,1279,932,1347 size=700x580
2026-12-02 12:35:56 UTC  CROP  P13 P13_c01.jpg scan_box=917,1485,1152,1567 size=700x244
2026-12-02 12:35:56 UTC  CROP  P14 P14_c01.jpg scan_box=1069,1686,1214,1765 size=700x381
2026-12-02 12:35:56 UTC  CROP  P16 P16_c01.jpg scan_box=400,1969,717,2035 size=700x146
2026-12-02 12:35:57 UTC  CROP  P17 P17_c01.jpg scan_box=673,1999,906,2118 size=700x358
2026-12-02 12:35:57 UTC  CROP  P18 P18_c01.jpg scan_box=1290,1962,1605,2073 size=700x247
2026-12-02 12:37:21 UTC  READINGS  places=12 letters=24 seen_sha256=a5bf2b49ff09b600938ff90dee83f2632a632a72b85c5f08892fecfa457f40ba
2026-12-02 12:39:22 UTC  APPLY  places=12 changed=7 page_sha256=3a40a3be8db278f0d4c059553eb21fa6733d7cfcc5a1d73e5964daf58ee3e3d0 answers_sha256=ba3d0e8bdb117a91a3b903c99cfcbc0e058f5de14cb4185a921f0f201748ed2d unknown_commands=0
2026-12-02 12:39:22 UTC  DONE  all conditions hold
2026-12-02 12:54:00 UTC  DONE  all conditions hold
```
