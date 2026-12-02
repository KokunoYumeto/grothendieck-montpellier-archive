# How the run worked: Q93_09_93_190

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_09_93_190

Page: cote 93, scan 190. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 10 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 18 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:01:33 UTC  PLACES  places=26 pictures=4 his=0 placed_by_map=33
2026-12-02 12:02:30 UTC  CROP  P03 P03_c01.jpg scan_box=975,130,1313,205 size=700x155
2026-12-02 12:02:30 UTC  CROP  P04 P04_c01.jpg scan_box=471,222,574,287 size=700x442
2026-12-02 12:02:31 UTC  CROP  P07 P07_c01.jpg scan_box=306,379,503,452 size=700x259
2026-12-02 12:02:31 UTC  CROP  P10 P10_c01.jpg scan_box=828,531,1055,593 size=700x191
2026-12-02 12:02:32 UTC  CROP  P12 P12_c01.jpg scan_box=540,565,1189,646 size=700x87
2026-12-02 12:02:32 UTC  CROP  P13 P13_c01.jpg scan_box=845,623,968,678 size=700x313
2026-12-02 12:02:33 UTC  CROP  P14 P14_c01.jpg scan_box=1195,570,1416,656 size=700x272
2026-12-02 12:02:33 UTC  CROP  P15 P15_c01.jpg scan_box=1264,617,1355,661 size=700x338
2026-12-02 12:02:34 UTC  CROP  P16 P16_c01.jpg scan_box=322,710,473,799 size=700x413
2026-12-02 12:02:34 UTC  CROP  P17 P17_c01.jpg scan_box=662,705,790,777 size=700x394
2026-12-02 12:02:35 UTC  CROP  P19 P19_c01.jpg scan_box=613,853,769,956 size=700x462
2026-12-02 12:02:36 UTC  CROP  P21 P21_c01.jpg scan_box=406,1056,811,1139 size=700x143
2026-12-02 12:02:36 UTC  CROP  P22 P22_c01.jpg scan_box=1351,1015,1500,1089 size=700x348
2026-12-02 12:02:37 UTC  CROP  P23 P23_c01.jpg scan_box=1107,1042,1656,1216 size=700x222
2026-12-02 12:02:37 UTC  CROP  P24 P24_c01.jpg scan_box=983,1243,1279,1331 size=700x208
2026-12-02 12:02:38 UTC  CROP  P25 P25_c01.jpg scan_box=1142,1324,1343,1416 size=700x320
2026-12-02 12:02:39 UTC  CROP  P26 P26_c01.jpg scan_box=1531,1291,1657,1377 size=700x478
2026-12-02 12:02:39 UTC  CROP  P27 P27_c01.jpg scan_box=547,1489,885,1585 size=700x199
2026-12-02 12:02:40 UTC  CROP  P28 P28_c01.jpg scan_box=357,1599,486,1691 size=700x499
2026-12-02 12:02:40 UTC  CROP  P29 P29_c01.jpg scan_box=341,1687,591,1796 size=700x305
2026-12-02 12:02:41 UTC  CROP  P30 P30_c01.jpg scan_box=1280,1577,1410,1669 size=700x495
2026-12-02 12:02:41 UTC  CROP  P31 P31_c01.jpg scan_box=347,1769,597,1878 size=700x305
2026-12-02 12:02:42 UTC  CROP  P31 P31_c02.jpg scan_box=1441,1569,1662,1670 size=700x320
2026-12-02 12:02:42 UTC  CROP  P33 P33_c01.jpg scan_box=711,1877,951,1966 size=700x260
2026-12-02 12:02:43 UTC  CROP  P34 P34_c01.jpg scan_box=17,835,343,1164 size=694x700 on=G03
2026-12-02 12:02:43 UTC  CROP  P35 P35_c01.jpg scan_box=17,1170,304,1376 size=700x502 on=G03
2026-12-02 12:04:06 UTC  READINGS  places=26 letters=51 seen_sha256=8dde980ff18e756c3b6f4f5580784c59f1de02bfdf68e7c0f39008eef142fb5a
2026-12-02 12:04:57 UTC  CROP  P34 P34_c02.jpg scan_box=13,916,320,1029 size=700x258 on=G03
2026-12-02 12:04:57 UTC  CROP  P36 P36_c01.jpg scan_box=12,1170,289,1370 size=700x505 on=G03
2026-12-02 12:04:58 UTC  CROP  X01 X01_c01.jpg scan_box=1429,1569,1658,1662 size=700x284 on=G04
2026-12-02 12:06:13 UTC  APPLY  places=26 changed=7 page_sha256=c41211a393208fe3d0ac9e48ca8f52ef01f22c05422589f823700caa2aa6a15e answers_sha256=221eb4df704ef124bc472c790d76db0fc3fa41dee418ccde8232e99af694bdbd unknown_commands=0
2026-12-02 12:06:14 UTC  DONE  all conditions hold
2026-12-02 12:13:03 UTC  DONE  all conditions hold
```
