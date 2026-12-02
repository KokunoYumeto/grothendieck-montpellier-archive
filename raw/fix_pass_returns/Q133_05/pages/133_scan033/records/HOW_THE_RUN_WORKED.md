# How the run worked: Q133_05_133_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_05_133_033

Page: cote 133, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 19:43:19 UTC.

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
| a letter | 11 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:38:07 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=30
2026-12-02 19:39:06 UTC  CROP  P01 P01_c01.jpg scan_box=192,9,842,62 size=700x57
2026-12-02 19:39:07 UTC  CROP  P03 P03_c01.jpg scan_box=585,89,1167,161 size=700x87
2026-12-02 19:39:07 UTC  CROP  P03 P03_c02.jpg scan_box=1148,90,1699,203 size=700x144
2026-12-02 19:39:08 UTC  CROP  P05 P05_c01.jpg scan_box=973,216,1233,314 size=700x264
2026-12-02 19:39:09 UTC  CROP  P06 P06_c01.jpg scan_box=456,328,563,446 size=635x700
2026-12-02 19:39:09 UTC  CROP  P07 P07_c01.jpg scan_box=1028,340,1208,419 size=700x307
2026-12-02 19:39:10 UTC  CROP  P14 P14_c01.jpg scan_box=917,607,1051,733 size=700x658
2026-12-02 19:39:11 UTC  CROP  P15 P15_c01.jpg scan_box=1116,637,1220,706 size=700x464
2026-12-02 19:39:11 UTC  CROP  P16 P16_c01.jpg scan_box=582,835,890,953 size=700x268
2026-12-02 19:39:12 UTC  CROP  P17 P17_c01.jpg scan_box=258,1102,618,1216 size=700x222
2026-12-02 19:39:12 UTC  CROP  P21 P21_c01.jpg scan_box=976,1468,1357,1641 size=700x318
2026-12-02 19:39:13 UTC  CROP  P22 P22_c01.jpg scan_box=712,1643,901,1722 size=700x293
2026-12-02 19:39:13 UTC  CROP  P23 P23_c01.jpg scan_box=1182,1587,1657,1728 size=700x208
2026-12-02 19:39:14 UTC  CROP  P24 P24_c01.jpg scan_box=244,1767,433,1866 size=700x367
2026-12-02 19:39:14 UTC  CROP  P28 P28_c01.jpg scan_box=485,1959,653,2057 size=700x408
2026-12-02 19:39:15 UTC  CROP  P29 P29_c01.jpg scan_box=810,1957,1069,2026 size=700x186
2026-12-02 19:40:38 UTC  CROP  P18 P18_c01.jpg scan_box=696,1310,886,1412 size=700x376
2026-12-02 19:40:39 UTC  CROP  P13 P13_c01.jpg scan_box=494,643,686,734 size=700x332
2026-12-02 19:40:39 UTC  CROP  P02 P02_c01.jpg scan_box=192,125,370,214 size=700x350
2026-12-02 19:41:20 UTC  READINGS  places=18 letters=36 seen_sha256=b6a656bba53e0cf8c177f2ddede536c5e98a54b4f50a499ba814a5507ee2985c
2026-12-02 19:43:19 UTC  APPLY  places=18 changed=8 page_sha256=c7df9325e8d9a22a6243ca06796935e4e8a0e902fed0e5e97c687d254ff37b79 answers_sha256=6dd409d70311bf603b32b30170de39e3f04c3266106705d907aa2fe8bac4a064 unknown_commands=0
2026-12-02 19:43:19 UTC  DONE  all conditions hold
```
