# How the run worked: Q158_10_158_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_10_158_057

Page: cote 158, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:40:17 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=16
2026-12-02 12:41:35 UTC  CROP  P01 P01_c01.jpg scan_box=433,76,554,175 size=700x573
2026-12-02 12:41:36 UTC  CROP  P01 P01_c02.jpg scan_box=1178,72,1355,244 size=700x680
2026-12-02 12:41:36 UTC  CROP  P01 P01_c03.jpg scan_box=720,172,841,266 size=700x544
2026-12-02 12:41:37 UTC  CROP  P02 P02_c01.jpg scan_box=431,768,569,877 size=700x553
2026-12-02 12:41:37 UTC  CROP  P03 P03_c01.jpg scan_box=653,1045,1005,1138 size=700x185
2026-12-02 12:41:37 UTC  CROP  P04 P04_c01.jpg scan_box=1459,1210,1668,1275 size=700x218
2026-12-02 12:41:38 UTC  CROP  P04 P04_c02.jpg scan_box=1483,1294,1595,1381 size=700x544
2026-12-02 12:41:38 UTC  CROP  P04 P04_c03.jpg scan_box=682,1670,957,1766 size=700x244
2026-12-02 12:41:38 UTC  CROP  P05 P05_c01.jpg scan_box=1065,1683,1445,1770 size=700x160
2026-12-02 12:41:39 UTC  CROP  P06 P06_c01.jpg scan_box=1041,2155,1623,2230 size=700x90 on=G05
2026-12-02 12:41:39 UTC  CROP  P07 P07_c01.jpg scan_box=1119,2100,1548,2162 size=700x101 on=G05
2026-12-02 12:41:39 UTC  CROP  P08 P08_c01.jpg scan_box=1150,1990,1523,2046 size=700x105
2026-12-02 12:41:39 UTC  CROP  P09 P09_c01.jpg scan_box=1238,1953,1438,1999 size=700x161
2026-12-02 12:41:40 UTC  CROP  P10 P10_c01.jpg scan_box=1159,1840,1491,1897 size=700x120
2026-12-02 12:41:40 UTC  CROP  P11 P11_c01.jpg scan_box=1147,1773,1624,1830 size=700x84
2026-12-02 12:41:40 UTC  CROP  P12 P12_c01.jpg scan_box=674,2154,898,2207 size=700x166 on=G05
2026-12-02 12:41:40 UTC  CROP  P13 P13_c01.jpg scan_box=358,1993,766,2046 size=700x91
2026-12-02 12:41:41 UTC  CROP  P14 P14_c01.jpg scan_box=252,1966,883,2013 size=700x52
2026-12-02 12:41:41 UTC  CROP  P15 P15_c01.jpg scan_box=251,1930,884,1980 size=700x55
2026-12-02 12:41:41 UTC  CROP  P16 P16_c01.jpg scan_box=784,1777,880,1831 size=700x394 on=G04
2026-12-02 12:42:41 UTC  READINGS  places=16 letters=32 seen_sha256=0ee084e84e68a3c82b5341afae7efb11651001bd4d485a84a69fc6e022f6ce78
2026-12-02 12:44:46 UTC  APPLY  places=16 changed=3 page_sha256=b7704ac9113c366b2258f1f497cf96305246ab66bbc2c18238af62bf86d7bd85 answers_sha256=25bd105fc9139cb659118c81069d11755357b4943ba3acc4e150abf337a57f36 unknown_commands=0
2026-12-02 12:44:46 UTC  DONE  all conditions hold
2026-12-02 13:02:51 UTC  APPLY  places=16 changed=4 page_sha256=536102eb94ac7092d20f8ca467e3a5cc0cdbef9d4f1df688f458f2760324e8cc answers_sha256=eb2b12c493d1d6d836dbc9779bd60c7d0d95995a77daee029959e00c019d672a unknown_commands=0
2026-12-02 13:02:51 UTC  DONE  all conditions hold
2026-12-02 13:04:05 UTC  DONE  all conditions hold
```
