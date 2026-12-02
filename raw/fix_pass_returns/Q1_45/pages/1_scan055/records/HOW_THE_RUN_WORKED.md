# How the run worked: Q1_45_1_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_45_1_055

Page: cote 1, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 18 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 18 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:38:28 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=34
2026-12-02 08:39:53 UTC  CROP  P02 P02_c01.jpg scan_box=1141,45,1546,115 size=700x121
2026-12-02 08:39:53 UTC  CROP  P03 P03_c01.jpg scan_box=250,185,480,270 size=700x259
2026-12-02 08:39:53 UTC  CROP  P04 P04_c01.jpg scan_box=627,200,784,259 size=700x263
2026-12-02 08:39:53 UTC  CROP  P05 P05_c01.jpg scan_box=1132,201,1272,256 size=700x275
2026-12-02 08:39:54 UTC  CROP  P06 P06_c01.jpg scan_box=499,252,817,332 size=700x176
2026-12-02 08:39:54 UTC  CROP  P08 P08_c01.jpg scan_box=1042,430,1440,536 size=700x186
2026-12-02 08:39:54 UTC  CROP  P10 P10_c01.jpg scan_box=850,886,1000,958 size=700x336
2026-12-02 08:39:54 UTC  CROP  P11 P11_c01.jpg scan_box=313,957,493,1021 size=700x249
2026-12-02 08:39:54 UTC  CROP  P14 P14_c01.jpg scan_box=519,1092,767,1162 size=700x198
2026-12-02 08:39:54 UTC  CROP  P15 P15_c01.jpg scan_box=912,1064,1526,1157 size=700x106
2026-12-02 08:39:54 UTC  CROP  P17 P17_c01.jpg scan_box=303,1180,996,1283 size=700x104
2026-12-02 08:39:55 UTC  CROP  P18 P18_c01.jpg scan_box=460,1267,579,1335 size=700x400
2026-12-02 08:39:55 UTC  CROP  P18 P18_c02.jpg scan_box=630,1273,1116,1333 size=700x86
2026-12-02 08:39:55 UTC  CROP  P20 P20_c01.jpg scan_box=398,1357,788,1415 size=700x104
2026-12-02 08:39:55 UTC  CROP  P22 P22_c01.jpg scan_box=805,1470,1094,1529 size=700x143
2026-12-02 08:39:55 UTC  CROP  P23 P23_c01.jpg scan_box=372,1586,938,1681 size=700x117
2026-12-02 08:39:55 UTC  CROP  P25 P25_c01.jpg scan_box=1166,1662,1399,1740 size=700x234
2026-12-02 08:39:55 UTC  CROP  P26 P26_c01.jpg scan_box=1418,1681,1525,1736 size=700x360
2026-12-02 08:39:56 UTC  CROP  P28 P28_c01.jpg scan_box=1395,1724,1583,1816 size=700x343
2026-12-02 08:39:56 UTC  CROP  P31 P31_c01.jpg scan_box=392,1872,624,1944 size=700x217
2026-12-02 08:39:56 UTC  CROP  P33 P33_c01.jpg scan_box=993,1937,1341,2032 size=700x191
2026-12-02 08:39:56 UTC  CROP  P33 P33_c02.jpg scan_box=1405,1956,1668,2032 size=700x202
2026-12-02 08:39:56 UTC  CROP  P34 P34_c01.jpg scan_box=631,2034,977,2111 size=700x156
2026-12-02 08:39:56 UTC  CROP  P35 P35_c01.jpg scan_box=41,1173,339,1600 size=489x700 on=page.jpg
2026-12-02 08:39:57 UTC  CROP  P35 P35_c02.jpg scan_box=34,811,332,1238 size=489x700 on=page.jpg
2026-12-02 08:39:57 UTC  CROP  P36 P36_c01.jpg scan_box=91,1653,236,1810 size=646x700 on=page.jpg
2026-12-02 08:42:21 UTC  READINGS  places=25 letters=50 seen_sha256=34d36676fdd1dd60a2460bf14640bda3d7f87e57a20f25b501cc8144b3efe31b
2026-12-02 08:43:48 UTC  CROP  P14 P14_c02.jpg scan_box=1005,1115,1580,1163 size=700x58
2026-12-02 08:43:48 UTC  CROP  P15 P15_c02.jpg scan_box=731,1149,934,1196 size=700x162
2026-12-02 08:46:20 UTC  APPLY-STOPPED  row P35: confidence is '2 are struck. Red underlines the parenthetic words; a separate red question mark follows the upright page orientation. | section number, canceled words, parenthesis and margina
2026-12-02 08:46:52 UTC  APPLY  places=25 changed=4 page_sha256=2869670d4725ab9b6d88053c36fe17e2f175e0d2e5a4fa41a331e3c93494ccc3 answers_sha256=07380e0a37087318ebd329f0be909b6c9c4cb2f814d93fd8f045332eb4b92c34 unknown_commands=0
2026-12-02 08:46:53 UTC  DONE  all conditions hold
2026-12-02 08:55:15 UTC  DONE  all conditions hold
```
