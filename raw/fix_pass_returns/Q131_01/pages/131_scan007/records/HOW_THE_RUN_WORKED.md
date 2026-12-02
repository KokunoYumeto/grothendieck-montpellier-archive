# How the run worked: Q131_01_131_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_01_131_007

Page: cote 131, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 13 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 23 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:35:07 UTC  PLACES  places=34 pictures=5 his=0 placed_by_map=46
2026-12-02 08:36:44 UTC  CROP  P02 P02_c01.jpg scan_box=246,187,333,278 size=669x700
2026-12-02 08:36:44 UTC  CROP  P03 P03_c01.jpg scan_box=469,189,765,264 size=700x177
2026-12-02 08:36:44 UTC  CROP  P06 P06_c01.jpg scan_box=1363,137,1510,236 size=700x471
2026-12-02 08:36:44 UTC  CROP  P08 P08_c01.jpg scan_box=1022,266,1156,350 size=700x439
2026-12-02 08:36:44 UTC  CROP  P11 P11_c01.jpg scan_box=17,375,265,569 size=700x548
2026-12-02 08:36:44 UTC  CROP  P13 P13_c01.jpg scan_box=318,472,857,538 size=700x86
2026-12-02 08:36:45 UTC  CROP  P15 P15_c01.jpg scan_box=730,497,1067,588 size=700x189
2026-12-02 08:36:45 UTC  CROP  P16 P16_c01.jpg scan_box=304,609,485,717 size=700x418
2026-12-02 08:36:45 UTC  CROP  P17 P17_c01.jpg scan_box=594,588,761,672 size=700x352
2026-12-02 08:36:45 UTC  CROP  P18 P18_c01.jpg scan_box=1295,539,1674,652 size=700x209
2026-12-02 08:36:45 UTC  CROP  P19 P19_c01.jpg scan_box=545,699,630,771 size=700x593
2026-12-02 08:36:45 UTC  CROP  P20 P20_c01.jpg scan_box=1144,635,1445,728 size=700x216
2026-12-02 08:36:46 UTC  CROP  P22 P22_c01.jpg scan_box=283,992,367,1088 size=612x700
2026-12-02 08:36:46 UTC  CROP  P24 P24_c01.jpg scan_box=1067,893,1354,1031 size=700x337
2026-12-02 08:36:46 UTC  CROP  P25 P25_c01.jpg scan_box=1228,940,1315,1019 size=700x636
2026-12-02 08:36:46 UTC  CROP  P27 P27_c01.jpg scan_box=1030,1058,1365,1147 size=700x186
2026-12-02 08:36:46 UTC  CROP  P28 P28_c01.jpg scan_box=469,1196,548,1284 size=628x700
2026-12-02 08:37:39 UTC  CROP  P29 P29_c01.jpg scan_box=907,1137,1088,1238 size=700x391
2026-12-02 08:37:40 UTC  CROP  P30 P30_c01.jpg scan_box=643,1275,746,1341 size=700x449
2026-12-02 08:37:40 UTC  CROP  P31 P31_c01.jpg scan_box=1001,1395,1546,1549 size=700x198
2026-12-02 08:37:40 UTC  CROP  P32 P32_c01.jpg scan_box=393,1665,504,1797 size=589x700
2026-12-02 08:37:40 UTC  CROP  P34 P34_c01.jpg scan_box=1032,1651,1121,1754 size=605x700
2026-12-02 08:37:40 UTC  CROP  P35 P35_c01.jpg scan_box=1140,1623,1375,1758 size=700x402
2026-12-02 08:37:41 UTC  CROP  P37 P37_c01.jpg scan_box=453,1779,759,1889 size=700x252
2026-12-02 08:37:41 UTC  CROP  P39 P39_c01.jpg scan_box=684,1871,751,1958 size=539x700
2026-12-02 08:37:41 UTC  CROP  P40 P40_c01.jpg scan_box=908,1849,1073,1954 size=700x445
2026-12-02 08:37:41 UTC  CROP  P42 P42_c01.jpg scan_box=344,1934,1042,2026 size=700x92
2026-12-02 08:37:41 UTC  CROP  P43 P43_c01.jpg scan_box=1044,1895,1299,1962 size=700x184
2026-12-02 08:37:41 UTC  CROP  P44 P44_c01.jpg scan_box=1239,1891,1627,1991 size=700x180
2026-12-02 08:37:42 UTC  CROP  P45 P45_c01.jpg scan_box=708,2034,1100,2135 size=700x180
2026-12-02 08:37:42 UTC  CROP  P46 P46_c01.jpg scan_box=1117,1951,1636,2108 size=700x212
2026-12-02 08:37:42 UTC  CROP  P48 P48_c01.jpg scan_box=19,379,274,724 size=517x700 on=G01
2026-12-02 08:37:42 UTC  CROP  P49 P49_c01.jpg scan_box=12,820,611,1055 size=700x275 on=G02
2026-12-02 08:37:42 UTC  CROP  P52 P52_c01.jpg scan_box=685,2086,1550,2156 size=700x57 on=G05
2026-12-02 08:39:09 UTC  CROP  P44 P44_c02.jpg scan_box=340,1968,886,2042 size=700x95 on=G05
2026-12-02 08:39:09 UTC  CROP  P44 P44_c03.jpg scan_box=873,1922,1476,2010 size=700x102 on=G05
2026-12-02 08:39:09 UTC  CROP  P46 P46_c02.jpg scan_box=1061,2055,1635,2151 size=700x117 on=G05
2026-12-02 08:39:09 UTC  CROP  P52 P52_c02.jpg scan_box=337,2073,802,2153 size=700x120 on=G05
2026-12-02 08:40:01 UTC  READINGS  places=34 letters=66 seen_sha256=699893dc6eed905560b67d68afaf39534f4ef565239eae58763ea9026026758c
2026-12-02 08:42:12 UTC  CROP  P48 P48_c02.jpg scan_box=33,938,156,1028 size=700x512 on=G02
2026-12-02 08:45:34 UTC  APPLY  places=34 changed=21 page_sha256=fbcb8e2a39588d8885fcc1714a49ed25eacdcba15277482d326d2cccc469fc9b answers_sha256=bef29bd4438c6c91bb0b8b6bac952a29a95baa581b86ff379f4d854ca94a7ec3 unknown_commands=0
2026-12-02 08:45:34 UTC  DONE  all conditions hold
2026-12-02 09:00:20 UTC  APPLY  places=34 changed=21 page_sha256=fbcb8e2a39588d8885fcc1714a49ed25eacdcba15277482d326d2cccc469fc9b answers_sha256=bef29bd4438c6c91bb0b8b6bac952a29a95baa581b86ff379f4d854ca94a7ec3 unknown_commands=0
2026-12-02 09:00:20 UTC  DONE  all conditions hold
2026-12-02 09:05:01 UTC  DONE  all conditions hold
```
