# How the run worked: Q126_05_126_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_05_126_027

Page: cote 126, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:39:49 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=42
2026-12-02 08:41:37 UTC  CROP  P01 P01_c01.jpg scan_box=529,143,591,204 size=700x689
2026-12-02 08:41:38 UTC  CROP  P02 P02_c01.jpg scan_box=315,212,477,261 size=700x212
2026-12-02 08:41:38 UTC  CROP  P04 P04_c01.jpg scan_box=986,210,1147,259 size=700x213
2026-12-02 08:41:38 UTC  CROP  P06 P06_c01.jpg scan_box=1550,196,1748,311 size=700x407
2026-12-02 08:41:38 UTC  CROP  P07 P07_c01.jpg scan_box=479,326,937,399 size=700x112
2026-12-02 08:41:38 UTC  CROP  P08 P08_c01.jpg scan_box=930,320,1158,398 size=700x239
2026-12-02 08:41:38 UTC  CROP  P09 P09_c01.jpg scan_box=1079,321,1518,376 size=700x88
2026-12-02 08:41:38 UTC  CROP  P10 P10_c01.jpg scan_box=1263,358,1505,398 size=700x116
2026-12-02 08:41:39 UTC  CROP  P12 P12_c01.jpg scan_box=269,435,637,515 size=700x152
2026-12-02 08:41:39 UTC  CROP  P14 P14_c01.jpg scan_box=1381,550,1679,621 size=700x167
2026-12-02 08:41:39 UTC  CROP  P15 P15_c01.jpg scan_box=1668,539,1738,605 size=700x660
2026-12-02 08:41:39 UTC  CROP  P16 P16_c01.jpg scan_box=232,628,592,708 size=700x156
2026-12-02 08:41:39 UTC  CROP  P19 P19_c01.jpg scan_box=676,784,797,848 size=700x370
2026-12-02 08:41:39 UTC  CROP  P20 P20_c01.jpg scan_box=964,763,1196,835 size=700x217
2026-12-02 08:41:39 UTC  CROP  P22 P22_c01.jpg scan_box=733,821,858,891 size=700x392
2026-12-02 08:41:40 UTC  CROP  P23 P23_c01.jpg scan_box=1272,807,1658,883 size=700x138
2026-12-02 08:41:40 UTC  CROP  P25 P25_c01.jpg scan_box=983,869,1062,941 size=700x638
2026-12-02 08:41:40 UTC  CROP  P26 P26_c01.jpg scan_box=542,952,648,1047 size=700x627
2026-12-02 08:41:40 UTC  CROP  P27 P27_c01.jpg scan_box=1058,941,1154,1030 size=700x649
2026-12-02 08:41:40 UTC  CROP  P28 P28_c01.jpg scan_box=373,1056,473,1118 size=700x434
2026-12-02 08:41:40 UTC  CROP  P30 P30_c01.jpg scan_box=1518,1123,1633,1203 size=700x487
2026-12-02 08:41:40 UTC  CROP  P30 P30_c02.jpg scan_box=596,1223,735,1313 size=700x453
2026-12-02 08:41:41 UTC  CROP  P32 P32_c01.jpg scan_box=1477,1234,1643,1304 size=700x295
2026-12-02 08:41:41 UTC  CROP  P33 P33_c01.jpg scan_box=1127,1349,1334,1420 size=700x240
2026-12-02 08:41:41 UTC  CROP  P34 P34_c01.jpg scan_box=1388,1331,1475,1419 size=692x700
2026-12-02 08:41:41 UTC  CROP  P35 P35_c01.jpg scan_box=683,1441,779,1534 size=700x678
2026-12-02 08:41:41 UTC  CROP  P36 P36_c01.jpg scan_box=1286,1445,1377,1533 size=700x677
2026-12-02 08:41:41 UTC  CROP  P38 P38_c01.jpg scan_box=1200,1644,1449,1702 size=700x163 on=G05
2026-12-02 08:41:42 UTC  CROP  P39 P39_c01.jpg scan_box=464,1733,991,1804 size=700x94
2026-12-02 08:41:42 UTC  CROP  P40 P40_c01.jpg scan_box=447,1882,603,1963 size=700x363
2026-12-02 08:41:42 UTC  CROP  P41 P41_c01.jpg scan_box=845,1952,967,2038 size=700x493
2026-12-02 08:41:42 UTC  CROP  P41 P41_c02.jpg scan_box=1071,1942,1194,2029 size=700x495
2026-12-02 08:43:26 UTC  CROP  P13 P13_c01.jpg scan_box=1160,434,1250,519 size=700x661
2026-12-02 08:43:27 UTC  READINGS  places=29 letters=56 seen_sha256=1055307582a758e93d512b0601366fbbbe2892ec1536b06a69a3388dd0c81cef
2026-12-02 08:44:59 UTC  CROP  P30 P30_c03.jpg scan_box=422,1257,546,1312 size=700x310
2026-12-02 08:46:49 UTC  APPLY  places=29 changed=7 page_sha256=63196ef2bdc400128e7875077948db4d99f71517cb0028afce3138af9baad920 answers_sha256=f9619bb1832dddd50d42aed6f805227b10947440305ea4c868e4da3d7e840144 unknown_commands=0
2026-12-02 08:46:49 UTC  DONE  all conditions hold
2026-12-02 09:11:53 UTC  APPLY  places=29 changed=7 page_sha256=63196ef2bdc400128e7875077948db4d99f71517cb0028afce3138af9baad920 answers_sha256=f9619bb1832dddd50d42aed6f805227b10947440305ea4c868e4da3d7e840144 unknown_commands=0
2026-12-02 09:11:53 UTC  DONE  all conditions hold
2026-12-02 09:16:49 UTC  DONE  all conditions hold
```
