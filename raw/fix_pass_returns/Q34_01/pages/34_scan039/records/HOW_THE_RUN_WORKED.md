# How the run worked: Q34_01_34_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_01_34_039

Page: cote 34, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:22 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=38
2026-12-02 08:24:57 UTC  CROP  P01 P01_c01.jpg scan_box=243,82,980,236 size=700x146
2026-12-02 08:24:57 UTC  CROP  P01 P01_c02.jpg scan_box=928,299,1655,435 size=700x131
2026-12-02 08:24:57 UTC  CROP  P02 P02_c01.jpg scan_box=352,670,600,738 size=700x192
2026-12-02 08:24:57 UTC  CROP  P03 P03_c01.jpg scan_box=1219,637,1622,712 size=700x130
2026-12-02 08:24:57 UTC  CROP  P04 P04_c01.jpg scan_box=712,698,1258,783 size=700x109
2026-12-02 08:24:57 UTC  CROP  P05 P05_c01.jpg scan_box=297,820,493,882 size=700x221
2026-12-02 08:24:58 UTC  CROP  P06 P06_c01.jpg scan_box=457,785,991,862 size=700x101
2026-12-02 08:24:58 UTC  CROP  P07 P07_c01.jpg scan_box=663,861,748,935 size=700x609
2026-12-02 08:24:58 UTC  CROP  P11 P11_c01.jpg scan_box=536,1040,630,1092 size=700x387
2026-12-02 08:24:58 UTC  CROP  P12 P12_c01.jpg scan_box=1314,1017,1412,1084 size=700x479
2026-12-02 08:24:58 UTC  CROP  P13 P13_c01.jpg scan_box=977,1072,1417,1154 size=700x130
2026-12-02 08:24:58 UTC  CROP  P14 P14_c01.jpg scan_box=679,1196,773,1280 size=700x626
2026-12-02 08:24:59 UTC  CROP  P15 P15_c01.jpg scan_box=885,1203,952,1275 size=651x700
2026-12-02 08:24:59 UTC  CROP  P16 P16_c01.jpg scan_box=1214,1205,1438,1283 size=700x244
2026-12-02 08:24:59 UTC  CROP  P19 P19_c01.jpg scan_box=1041,1284,1328,1357 size=700x178
2026-12-02 08:24:59 UTC  CROP  P20 P20_c01.jpg scan_box=666,1381,1024,1452 size=700x139
2026-12-02 08:24:59 UTC  CROP  P22 P22_c01.jpg scan_box=280,1556,712,1628 size=700x117
2026-12-02 08:24:59 UTC  CROP  P23 P23_c01.jpg scan_box=1119,1536,1201,1600 size=700x546
2026-12-02 08:25:00 UTC  CROP  P27 P27_c01.jpg scan_box=628,1650,824,1739 size=700x318
2026-12-02 08:25:00 UTC  CROP  P29 P29_c01.jpg scan_box=1034,1733,1301,1801 size=700x178
2026-12-02 08:25:00 UTC  CROP  P30 P30_c01.jpg scan_box=294,1821,539,1893 size=700x206
2026-12-02 08:25:00 UTC  CROP  P33 P33_c01.jpg scan_box=651,1867,985,1950 size=700x174
2026-12-02 08:25:00 UTC  CROP  P34 P34_c01.jpg scan_box=1096,1856,1293,1929 size=700x259
2026-12-02 08:25:00 UTC  CROP  P36 P36_c01.jpg scan_box=1121,1918,1318,1979 size=700x217
2026-12-02 08:25:01 UTC  CROP  P38 P38_c01.jpg scan_box=600,2056,723,2116 size=700x341
2026-12-02 08:25:01 UTC  CROP  P39 P39_c01.jpg scan_box=19,35,268,602 size=307x700 on=G01
2026-12-02 08:25:01 UTC  CROP  P40 P40_c01.jpg scan_box=30,1999,319,2146 size=700x356 on=G05
2026-12-02 08:25:01 UTC  CROP  P40 P40_c02.jpg scan_box=289,2078,775,2146 size=700x98 on=G05
2026-12-02 08:26:50 UTC  READINGS  places=28 letters=54 seen_sha256=43b895bf1a3fe634327fc9e3ebcd5f597474a0c32fe075cf6cf922dd63e18393
2026-12-02 08:28:58 UTC  CROP  P01 P01_c03.jpg scan_box=247,34,790,162 size=700x165
2026-12-02 08:28:58 UTC  CROP  X01 X01_c01.jpg scan_box=922,844,1106,936 size=700x350 on=G03
2026-12-02 08:28:58 UTC  CROP  X01 X01_c02.jpg scan_box=1140,850,1350,936 size=700x287 on=G03
2026-12-02 08:28:58 UTC  CROP  X02 X02_c01.jpg scan_box=357,671,460,740 size=700x469 on=G02
2026-12-02 08:30:59 UTC  APPLY-STOPPED  out/extra.tsv, row 2: the text under `before` stands 2 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 08:32:09 UTC  APPLY  places=28 changed=18 page_sha256=bbac59a0a51a053c8f32ca204dde9b9e48634ca47f3dd5301f0da6a4617a8262 answers_sha256=514143eb2ebc8abff7e62f5043bfe2af784462fcb02c4b503e99418c9e01bfe9 unknown_commands=0
2026-12-02 08:32:09 UTC  DONE  all conditions hold
2026-12-02 09:01:02 UTC  DONE  all conditions hold
```
