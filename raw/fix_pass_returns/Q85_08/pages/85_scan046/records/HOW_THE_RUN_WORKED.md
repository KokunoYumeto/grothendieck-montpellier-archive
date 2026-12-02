# How the run worked: Q85_08_85_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_08_85_046

Page: cote 85, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:07:19 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=24
2026-12-02 12:09:06 UTC  CROP  P02 P02_c01.jpg scan_box=648,115,907,209 size=700x254
2026-12-02 12:09:06 UTC  CROP  P03 P03_c01.jpg scan_box=919,144,1152,221 size=700x231
2026-12-02 12:09:06 UTC  CROP  P05 P05_c01.jpg scan_box=1455,159,1548,239 size=700x602
2026-12-02 12:09:07 UTC  CROP  P06 P06_c01.jpg scan_box=361,214,483,306 size=700x528
2026-12-02 12:09:07 UTC  CROP  P08 P08_c01.jpg scan_box=1150,244,1360,297 size=700x177
2026-12-02 12:09:07 UTC  CROP  P12 P12_c01.jpg scan_box=644,452,832,517 size=700x242
2026-12-02 12:09:07 UTC  CROP  P12 P12_c02.jpg scan_box=1178,451,1320,543 size=700x454
2026-12-02 12:09:07 UTC  CROP  P13 P13_c01.jpg scan_box=1257,637,1380,700 size=700x359
2026-12-02 12:09:07 UTC  CROP  P14 P14_c01.jpg scan_box=468,693,682,752 size=700x193
2026-12-02 12:09:07 UTC  CROP  P15 P15_c01.jpg scan_box=466,919,682,999 size=700x259
2026-12-02 12:09:08 UTC  CROP  P16 P16_c01.jpg scan_box=729,1018,931,1094 size=700x263
2026-12-02 12:09:08 UTC  CROP  P18 P18_c01.jpg scan_box=1119,1216,1520,1283 size=700x117
2026-12-02 12:09:08 UTC  CROP  P19 P19_c01.jpg scan_box=1010,1271,1250,1349 size=700x228
2026-12-02 12:09:08 UTC  CROP  P23 P23_c01.jpg scan_box=562,1823,672,1903 size=700x509
2026-12-02 12:09:08 UTC  CROP  P24 P24_c01.jpg scan_box=1372,1903,1500,2000 size=700x530
2026-12-02 12:09:09 UTC  CROP  P24 P24_c02.jpg scan_box=1073,2094,1238,2191 size=700x412
2026-12-02 12:09:09 UTC  CROP  P24 P24_c03.jpg scan_box=1183,2242,1273,2331 size=700x692
2026-12-02 12:11:08 UTC  CROP  P24 P24_c04.jpg scan_box=976,2184,1194,2272 size=700x283
2026-12-02 12:11:54 UTC  READINGS  places=15 letters=27 seen_sha256=07a47895e98e02895e37e3ddeb9fcf7ea9479fc9b09d3c3cf67db818cb60f586
2026-12-02 12:14:27 UTC  CROP  X01 X01_c01.jpg scan_box=467,1698,571,1780 size=700x552 on=G04
2026-12-02 12:16:34 UTC  APPLY  places=15 changed=11 page_sha256=e46b7fd074bd484fae3b6810a303a3102a762ee6447844d6ae9982f930be8885 answers_sha256=5bab3a6129c072422369c0b99f7fe1d64cda2076e9a509ea9ceed92076cdae30 unknown_commands=0
2026-12-02 12:16:34 UTC  DONE  all conditions hold
2026-12-02 12:18:08 UTC  DONE  all conditions hold
```
