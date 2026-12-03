# How the run worked: Q29_20_29_141

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_20_29_141

Page: cote 29, scan 141. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 13 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:14:45 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=36
2026-12-03 15:17:03 UTC  CROP  P02 P02_c01.jpg scan_box=178,118,614,229 size=700x178
2026-12-03 15:17:03 UTC  CROP  P04 P04_c01.jpg scan_box=695,404,764,467 size=700x639
2026-12-03 15:17:04 UTC  CROP  P05 P05_c01.jpg scan_box=1062,398,1168,476 size=700x515
2026-12-03 15:17:04 UTC  CROP  P06 P06_c01.jpg scan_box=302,626,478,692 size=700x262
2026-12-03 15:17:04 UTC  CROP  P08 P08_c01.jpg scan_box=744,695,1097,789 size=700x186
2026-12-03 15:17:05 UTC  CROP  P09 P09_c01.jpg scan_box=1150,711,1286,790 size=700x407
2026-12-03 15:17:05 UTC  CROP  P10 P10_c01.jpg scan_box=1373,685,1657,813 size=700x315
2026-12-03 15:17:05 UTC  CROP  P12 P12_c01.jpg scan_box=943,808,1072,891 size=700x450
2026-12-03 15:17:06 UTC  CROP  P14 P14_c01.jpg scan_box=799,870,948,955 size=700x399
2026-12-03 15:17:06 UTC  CROP  P17 P17_c01.jpg scan_box=791,964,946,1051 size=700x393
2026-12-03 15:17:06 UTC  CROP  P20 P20_c01.jpg scan_box=928,1126,1188,1190 size=700x172 on=G04
2026-12-03 15:17:07 UTC  CROP  P25 P25_c01.jpg scan_box=588,1465,713,1528 size=700x353
2026-12-03 15:17:07 UTC  CROP  P26 P26_c01.jpg scan_box=929,1415,1335,1489 size=700x128
2026-12-03 15:17:07 UTC  CROP  P27 P27_c01.jpg scan_box=1096,1467,1432,1539 size=700x150
2026-12-03 15:17:07 UTC  CROP  P28 P28_c01.jpg scan_box=430,1528,759,1631 size=700x219
2026-12-03 15:17:08 UTC  CROP  P30 P30_c01.jpg scan_box=876,1617,1551,1714 size=700x101
2026-12-03 15:17:08 UTC  CROP  P31 P31_c01.jpg scan_box=283,1743,536,1837 size=700x260
2026-12-03 15:17:08 UTC  CROP  P32 P32_c01.jpg scan_box=1018,1725,1606,1813 size=700x105
2026-12-03 15:17:08 UTC  CROP  P33 P33_c01.jpg scan_box=288,1927,671,2001 size=700x135
2026-12-03 15:17:09 UTC  CROP  P34 P34_c01.jpg scan_box=553,1987,1007,2065 size=700x120
2026-12-03 15:17:09 UTC  CROP  P35 P35_c01.jpg scan_box=646,2063,1000,2145 size=700x162
2026-12-03 15:17:09 UTC  CROP  P36 P36_c01.jpg scan_box=1167,2065,1617,2143 size=700x121
2026-12-03 15:17:10 UTC  CROP  P37 P37_c01.jpg scan_box=1071,51,1309,221 size=700x500 on=G01
2026-12-03 15:17:10 UTC  CROP  P41 P41_c01.jpg scan_box=53,1993,400,2149 size=700x315 on=G06
2026-12-03 15:18:11 UTC  CROP  P38 P38_c01.jpg scan_box=1189,57,1672,340 size=700x410 on=page.jpg
2026-12-03 15:18:12 UTC  CROP  P39 P39_c01.jpg scan_box=126,576,390,649 size=700x194 on=page.jpg
2026-12-03 15:18:12 UTC  CROP  P40 P40_c01.jpg scan_box=16,1784,188,1956 size=700x700 on=G06
2026-12-03 15:18:13 UTC  CROP  P27 P27_c02.jpg scan_box=1106,1460,1216,1534 size=700x471
2026-12-03 15:18:14 UTC  CROP  P35 P35_c02.jpg scan_box=650,2062,752,2145 size=700x570
2026-12-03 15:19:31 UTC  READINGS  places=27 letters=48 seen_sha256=9fdf2a9c2dc8eef0ab5bbc319cce40cc168879385ee72234e8c7325b534c3a46
2026-12-03 15:21:54 UTC  CROP  P39 P39_c02.jpg scan_box=19,1785,154,1853 size=700x353 on=G06
2026-12-03 15:21:54 UTC  CROP  P08 P08_c02.jpg scan_box=742,689,817,782 size=565x700
2026-12-03 15:25:36 UTC  APPLY  places=27 changed=20 page_sha256=645daa2a75fa9b027d2a33e9a626ddabfada02168c38668c7e057be96a9bd8c5 answers_sha256=53fc126391b0c410c64412b0389168835c724c1fcac148203c38e7505c8f42bf unknown_commands=0
2026-12-03 15:25:36 UTC  DONE-NOT-YET  1 missing
2026-12-03 15:25:47 UTC  CROP  X02 X02_c01.jpg scan_box=168,885,252,1073 size=313x700 on=page.jpg
2026-12-03 15:27:26 UTC  APPLY  places=27 changed=20 page_sha256=645daa2a75fa9b027d2a33e9a626ddabfada02168c38668c7e057be96a9bd8c5 answers_sha256=53fc126391b0c410c64412b0389168835c724c1fcac148203c38e7505c8f42bf unknown_commands=0
2026-12-03 15:27:26 UTC  DONE  all conditions hold
2026-12-03 15:28:00 UTC  DONE  all conditions hold
```
