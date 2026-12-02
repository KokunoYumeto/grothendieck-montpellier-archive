# How the run worked: Q50_01_50_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q50_01_50_003

Page: cote 50, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:01 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=18
2026-12-02 11:42:43 UTC  CROP  P01 P01_c01.jpg scan_box=245,42,662,180 size=700x232
2026-12-02 11:42:43 UTC  CROP  P02 P02_c01.jpg scan_box=520,181,877,306 size=700x245
2026-12-02 11:42:43 UTC  CROP  P03 P03_c01.jpg scan_box=170,408,454,534 size=700x311 on=G02
2026-12-02 11:42:44 UTC  CROP  P03 P03_c02.jpg scan_box=780,304,944,422 size=700x504
2026-12-02 11:42:44 UTC  CROP  P04 P04_c01.jpg scan_box=218,575,434,670 size=700x308 on=G02
2026-12-02 11:42:44 UTC  CROP  P05 P05_c01.jpg scan_box=618,676,805,798 size=700x457
2026-12-02 11:42:44 UTC  CROP  P06 P06_c01.jpg scan_box=101,675,245,883 size=485x700
2026-12-02 11:42:44 UTC  CROP  P08 P08_c01.jpg scan_box=550,1145,665,1257 size=700x682
2026-12-02 11:42:44 UTC  CROP  P09 P09_c01.jpg scan_box=773,1148,935,1261 size=700x488
2026-12-02 11:42:45 UTC  CROP  P12 P12_c01.jpg scan_box=358,1407,637,1516 size=700x273
2026-12-02 11:42:45 UTC  CROP  P13 P13_c01.jpg scan_box=494,1534,626,1652 size=700x626
2026-12-02 11:42:45 UTC  CROP  P14 P14_c01.jpg scan_box=204,1678,409,1747 size=700x236
2026-12-02 11:42:45 UTC  CROP  P15 P15_c01.jpg scan_box=426,1669,571,1749 size=700x386
2026-12-02 11:42:45 UTC  CROP  P16 P16_c01.jpg scan_box=192,1749,423,1828 size=700x239
2026-12-02 11:42:46 UTC  CROP  P17 P17_c01.jpg scan_box=1016,1672,1308,1786 size=700x273
2026-12-02 11:43:55 UTC  READINGS  places=14 letters=28 seen_sha256=bfff6a01588cfe5945e41e156e2cca2b9974acec0cbc825a7b267e51cf8a1730
2026-12-02 11:46:06 UTC  CROP  P05 P05_c02.jpg scan_box=185,677,258,765 size=581x700 on=G02
2026-12-02 11:46:06 UTC  CROP  P16 P16_c02.jpg scan_box=195,1837,418,1897 size=700x188 on=G04
2026-12-02 11:48:36 UTC  APPLY  places=14 changed=3 page_sha256=a582bfc4ca2f87dd814650ea13dacfcbc4f0b5ea6f33aeddd71c46ebd81df32b answers_sha256=3bbe8e1664259f742b954250c01db7ddfdc5c1189d0cbf40773e60054fb08909 unknown_commands=0
2026-12-02 11:48:36 UTC  DONE  all conditions hold
2026-12-02 12:21:35 UTC  DONE  all conditions hold
```
