# How the run worked: Q85_12_85_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_12_85_063

Page: cote 85, scan 63. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:30:08 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=34
2026-12-02 11:31:32 UTC  CROP  P02 P02_c01.jpg scan_box=874,92,1006,158 size=700x350
2026-12-02 11:31:32 UTC  CROP  P03 P03_c01.jpg scan_box=1203,99,1300,163 size=700x462
2026-12-02 11:31:33 UTC  CROP  P04 P04_c01.jpg scan_box=509,463,820,540 size=700x173
2026-12-02 11:31:33 UTC  CROP  P05 P05_c01.jpg scan_box=663,596,770,684 size=700x576
2026-12-02 11:31:33 UTC  CROP  P06 P06_c01.jpg scan_box=953,683,1021,753 size=680x700
2026-12-02 11:31:33 UTC  CROP  P07 P07_c01.jpg scan_box=767,762,946,887 size=700x489
2026-12-02 11:31:33 UTC  CROP  P09 P09_c01.jpg scan_box=1292,889,1394,962 size=700x501
2026-12-02 11:31:33 UTC  CROP  P14 P14_c01.jpg scan_box=296,1101,374,1182 size=674x700
2026-12-02 11:31:34 UTC  CROP  P15 P15_c01.jpg scan_box=586,1107,720,1182 size=700x392
2026-12-02 11:31:34 UTC  CROP  P16 P16_c01.jpg scan_box=1298,1091,1484,1180 size=700x335
2026-12-02 11:31:34 UTC  CROP  P17 P17_c01.jpg scan_box=612,1276,959,1400 size=700x250
2026-12-02 11:31:34 UTC  CROP  P17 P17_c02.jpg scan_box=952,1270,1534,1426 size=700x188
2026-12-02 11:31:34 UTC  CROP  P19 P19_c01.jpg scan_box=1098,1432,1331,1515 size=700x249
2026-12-02 11:31:34 UTC  CROP  P22 P22_c01.jpg scan_box=764,1631,997,1723 size=700x276
2026-12-02 11:31:35 UTC  CROP  P23 P23_c01.jpg scan_box=979,1698,1657,1799 size=700x104
2026-12-02 11:31:35 UTC  CROP  P25 P25_c01.jpg scan_box=656,1944,842,2022 size=700x294
2026-12-02 11:31:35 UTC  CROP  P26 P26_c01.jpg scan_box=958,1956,1120,2022 size=700x285
2026-12-02 11:31:35 UTC  CROP  P27 P27_c01.jpg scan_box=1102,1941,1486,2032 size=700x166
2026-12-02 11:31:35 UTC  CROP  P31 P31_c01.jpg scan_box=291,2044,1017,2135 size=700x88
2026-12-02 11:31:35 UTC  CROP  P33 P33_c01.jpg scan_box=1221,2086,1361,2153 size=700x335
2026-12-02 11:31:36 UTC  CROP  P34 P34_c01.jpg scan_box=641,2162,1065,2253 size=700x150
2026-12-02 11:33:52 UTC  READINGS  places=20 letters=39 seen_sha256=db268b84f3bc7ccbf84c16cb383739e802f0bcf2cc10e50a72de0cb3dbc574be
2026-12-02 11:35:55 UTC  CROP  P23 P23_c02.jpg scan_box=1368,1696,1629,1769 size=700x196
2026-12-02 11:37:59 UTC  APPLY  places=20 changed=13 page_sha256=1f5df56fd49a1d5e8a38b5583bcbd77d2666d3539ee3e850a31215c0b5592909 answers_sha256=fb3da391cc2142cb5c7de7fcc1c970e93228407577654e2eb6c73b0df2b94d68 unknown_commands=0
2026-12-02 11:37:59 UTC  DONE  all conditions hold
2026-12-02 12:08:20 UTC  DONE  all conditions hold
```
