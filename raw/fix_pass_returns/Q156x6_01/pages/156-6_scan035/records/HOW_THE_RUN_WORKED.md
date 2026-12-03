# How the run worked: Q156x6_01_156-6_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_01_156-6_035

Page: cote 156-6, scan 35. Written by tools/done.py from out/progress.log, 2026-12-03 08:47:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 9 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| HIS | 2 |
| INK | 5 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:41:44 UTC  PLACES  places=25 pictures=6 his=9 placed_by_map=25
2026-12-03 08:42:22 UTC  CROP  P02 P02_c01.jpg scan_box=527,656,622,758 size=652x700
2026-12-03 08:42:23 UTC  CROP  P03 P03_c01.jpg scan_box=850,669,1018,759 size=700x375
2026-12-03 08:42:23 UTC  CROP  P04 P04_c01.jpg scan_box=1333,658,1622,737 size=700x191
2026-12-03 08:42:23 UTC  CROP  P05 P05_c01.jpg scan_box=1137,763,1625,845 size=700x118
2026-12-03 08:42:23 UTC  CROP  P06 P06_c01.jpg scan_box=461,893,911,956 size=700x98
2026-12-03 08:42:23 UTC  CROP  P07 P07_c01.jpg scan_box=916,919,1026,973 size=700x344
2026-12-03 08:42:23 UTC  CROP  P08 P08_c01.jpg scan_box=252,1079,544,1156 size=700x185
2026-12-03 08:42:23 UTC  CROP  P09 P09_c01.jpg scan_box=565,1039,626,1114 size=569x700
2026-12-03 08:42:24 UTC  CROP  P10 P10_c01.jpg scan_box=769,1040,845,1108 size=700x626
2026-12-03 08:42:24 UTC  CROP  P11 P11_c01.jpg scan_box=1319,1009,1399,1084 size=700x656
2026-12-03 08:42:24 UTC  CROP  P13 P13_c01.jpg scan_box=614,1225,761,1286 size=700x290
2026-12-03 08:42:24 UTC  CROP  P14 P14_c01.jpg scan_box=260,1688,495,1768 size=700x238 on=G05
2026-12-03 08:42:24 UTC  CROP  P14 P14_c02.jpg scan_box=596,1654,813,1737 size=700x268 on=G05
2026-12-03 08:42:24 UTC  CROP  P14 P14_c03.jpg scan_box=1020,1635,1167,1739 size=700x495 on=G05
2026-12-03 08:42:25 UTC  CROP  P15 P15_c01.jpg scan_box=281,1768,795,1853 size=700x116
2026-12-03 08:42:25 UTC  CROP  P15 P15_c02.jpg scan_box=862,1741,957,1807 size=700x486
2026-12-03 08:42:25 UTC  CROP  P16 P16_c01.jpg scan_box=876,1859,1125,1941 size=700x231
2026-12-03 08:42:25 UTC  CROP  P17 P17_c01.jpg scan_box=1443,1838,1540,1923 size=700x613
2026-12-03 08:42:25 UTC  CROP  P18 P18_c01.jpg scan_box=760,1931,1061,2023 size=700x214
2026-12-03 08:42:25 UTC  CROP  P19 P19_c01.jpg scan_box=266,2017,491,2089 size=700x224
2026-12-03 08:42:25 UTC  CROP  P20 P20_c01.jpg scan_box=255,2075,543,2134 size=700x143
2026-12-03 08:42:25 UTC  CROP  P21 P21_c01.jpg scan_box=878,2051,930,2100 size=700x660
2026-12-03 08:42:26 UTC  CROP  P22 P22_c01.jpg scan_box=1231,2043,1462,2095 size=700x158
2026-12-03 08:42:26 UTC  CROP  P23 P23_c01.jpg scan_box=921,2110,1146,2184 size=700x230
2026-12-03 08:42:26 UTC  CROP  P24 P24_c01.jpg scan_box=1176,2125,1243,2179 size=700x564
2026-12-03 08:42:26 UTC  CROP  P25 P25_c01.jpg scan_box=1175,2212,1436,2264 size=700x139
2026-12-03 08:42:26 UTC  CROP  P25 P25_c02.jpg scan_box=1460,2260,1599,2306 size=700x232
2026-12-03 08:42:26 UTC  CROP  P26 P26_c01.jpg scan_box=1314,921,1629,1102 size=700x402 on=G02
2026-12-03 08:43:48 UTC  READINGS  places=25 letters=47 seen_sha256=3058c9a38650dddd4d9051b7df6d7a4293d4af55511a7826da238b771eca06a9
2026-12-03 08:47:40 UTC  APPLY  places=25 changed=12 page_sha256=c34789ac308417de96a2d9e208b0936fa058d8458728f4ec0b7cddf466764976 answers_sha256=acb2629920a743537c800bd49a14ae298db32ec47ae6f815f424174d0165a294 unknown_commands=0
2026-12-03 08:47:40 UTC  DONE  all conditions hold
```
