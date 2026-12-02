# How the run worked: Q134x2_19_134-2_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_19_134-2_015

Page: cote 134-2, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 13:24:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: X01 (none (G05 x1.00)).

## The log

```
2026-12-02 12:52:03 UTC  PLACES  places=18 pictures=12 his=0 placed_by_map=31
2026-12-02 12:53:23 UTC  CROP  P01 P01_c01.jpg scan_box=819,147,874,201 size=700x687
2026-12-02 12:53:23 UTC  CROP  P02 P02_c01.jpg scan_box=531,299,573,357 size=507x700
2026-12-02 12:53:24 UTC  CROP  P04 P04_c01.jpg scan_box=295,822,450,883 size=700x275
2026-12-02 12:53:24 UTC  CROP  P08 P08_c01.jpg scan_box=201,1244,330,1303 size=700x320
2026-12-02 12:53:24 UTC  CROP  P10 P10_c01.jpg scan_box=663,1358,722,1410 size=700x617
2026-12-02 12:53:24 UTC  CROP  P11 P11_c01.jpg scan_box=199,1517,669,1565 size=700x71
2026-12-02 12:53:25 UTC  CROP  P12 P12_c01.jpg scan_box=451,1732,569,1781 size=700x291
2026-12-02 12:53:25 UTC  CROP  P13 P13_c01.jpg scan_box=1176,1953,1294,1998 size=700x267
2026-12-02 12:53:25 UTC  CROP  P15 P15_c01.jpg scan_box=1467,1993,1506,2058 size=420x700
2026-12-02 12:53:26 UTC  CROP  P16 P16_c01.jpg scan_box=1535,1996,1586,2055 size=605x700
2026-12-02 12:53:26 UTC  CROP  P18 P18_c01.jpg scan_box=417,2096,492,2159 size=700x588
2026-12-02 12:53:26 UTC  CROP  P20 P20_c01.jpg scan_box=1371,2268,1428,2317 size=700x602
2026-12-02 12:53:27 UTC  CROP  P23 P23_c01.jpg scan_box=795,2532,1053,2587 size=700x149
2026-12-02 12:53:27 UTC  CROP  P24 P24_c01.jpg scan_box=1229,2535,1406,2586 size=700x202
2026-12-02 12:53:27 UTC  CROP  P27 P27_c01.jpg scan_box=716,2734,855,2790 size=700x282
2026-12-02 12:53:27 UTC  CROP  P29 P29_c01.jpg scan_box=569,2776,635,2851 size=616x700
2026-12-02 12:53:28 UTC  CROP  P31 P31_c01.jpg scan_box=1606,2801,1671,2861 size=700x646
2026-12-02 12:53:28 UTC  CROP  P34 P34_c01.jpg scan_box=772,27,877,108 size=700x540 on=page.jpg
2026-12-02 12:55:14 UTC  CROP  P34 P34_c02.jpg scan_box=126,872,199,976 size=491x700 on=page.jpg
2026-12-02 12:55:46 UTC  READINGS  places=18 letters=18 seen_sha256=63afd052e3a7a1495b96efc2eed97b7364e0477842ece4bc36a2e26e03c264f5
2026-12-02 12:58:35 UTC  CROP  P34 P34_c03.jpg scan_box=772,705,859,786 size=700x652 on=page.jpg
2026-12-02 13:00:22 UTC  APPLY  places=18 changed=18 page_sha256=b0b25bdcedf2817ba7dd0da7c1a4ef2d942af4459b136fdcb521155bd4618f05 answers_sha256=5ea8f80f5c22f47f6d930340e03045f549f4b14cae50d9d14b1c1ed019987e54 unknown_commands=0
2026-12-02 13:00:22 UTC  DONE  all conditions hold
2026-12-02 13:24:50 UTC  DONE  all conditions hold
```
