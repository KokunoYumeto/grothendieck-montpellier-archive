# How the run worked: Q31_08_31_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_08_31_094

Page: cote 31, scan 94. Written by tools/done.py from out/progress.log, 2026-12-02 09:09:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| low | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:40:05 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=25
2026-12-02 08:41:15 UTC  CROP  P01 P01_c01.jpg scan_box=354,117,618,203 size=700x228
2026-12-02 08:41:15 UTC  CROP  P03 P03_c01.jpg scan_box=1139,125,1254,199 size=700x450
2026-12-02 08:41:15 UTC  CROP  P04 P04_c01.jpg scan_box=1388,136,1590,213 size=700x267
2026-12-02 08:41:15 UTC  CROP  P05 P05_c01.jpg scan_box=261,223,450,295 size=700x267
2026-12-02 08:41:15 UTC  CROP  P07 P07_c01.jpg scan_box=861,206,967,283 size=700x508
2026-12-02 08:41:15 UTC  CROP  P08 P08_c01.jpg scan_box=1178,194,1315,301 size=700x547
2026-12-02 08:41:15 UTC  CROP  P09 P09_c01.jpg scan_box=726,300,865,367 size=700x337
2026-12-02 08:41:16 UTC  CROP  P10 P10_c01.jpg scan_box=708,419,824,467 size=700x290
2026-12-02 08:41:16 UTC  CROP  P11 P11_c01.jpg scan_box=277,500,606,581 size=700x172
2026-12-02 08:41:16 UTC  CROP  P12 P12_c01.jpg scan_box=603,483,867,560 size=700x204
2026-12-02 08:41:16 UTC  CROP  P13 P13_c01.jpg scan_box=1137,565,1453,658 size=700x206
2026-12-02 08:41:16 UTC  CROP  P14 P14_c01.jpg scan_box=333,682,953,785 size=700x116
2026-12-02 08:41:16 UTC  CROP  P15 P15_c01.jpg scan_box=344,757,833,945 size=700x269
2026-12-02 08:41:17 UTC  CROP  P16 P16_c01.jpg scan_box=446,1153,569,1218 size=700x370
2026-12-02 08:41:17 UTC  CROP  P17 P17_c01.jpg scan_box=1122,1114,1283,1213 size=700x430
2026-12-02 08:41:17 UTC  CROP  P18 P18_c01.jpg scan_box=850,1331,953,1401 size=700x476
2026-12-02 08:41:17 UTC  CROP  P20 P20_c01.jpg scan_box=1099,1428,1358,1508 size=700x216
2026-12-02 08:41:17 UTC  CROP  P21 P21_c01.jpg scan_box=1402,1651,1560,1713 size=700x275
2026-12-02 08:41:17 UTC  CROP  P22 P22_c01.jpg scan_box=596,1865,714,1929 size=700x380
2026-12-02 08:41:17 UTC  CROP  P23 P23_c01.jpg scan_box=758,1846,844,1920 size=700x602
2026-12-02 08:41:18 UTC  CROP  P24 P24_c01.jpg scan_box=865,1843,963,1927 size=700x600
2026-12-02 08:41:18 UTC  CROP  P25 P25_c01.jpg scan_box=566,1952,692,2042 size=700x500
2026-12-02 08:41:18 UTC  CROP  P26 P26_c01.jpg scan_box=240,96,317,194 size=550x700 on=page.jpg
2026-12-02 08:42:21 UTC  READINGS  places=24 letters=48 seen_sha256=9cb93f1719427a810507af31858a80c2f008dcd328909d332eb3b543a32b5e32
2026-12-02 08:44:03 UTC  APPLY  places=24 changed=6 page_sha256=128866cdc90adf80c35ca87ee438f29f23c460a375c35518df324123f724a5e0 answers_sha256=531e931a23f015a7e26f21488afcd3802fc057132cc3a12efae07355371d562d unknown_commands=0
2026-12-02 08:44:03 UTC  DONE  all conditions hold
2026-12-02 09:09:19 UTC  DONE  all conditions hold
```
