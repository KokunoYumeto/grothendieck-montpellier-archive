# How the run worked: Q156x7_14_156-7_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_14_156-7_079

Page: cote 156-7, scan 79. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:10:43 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=18
2026-12-03 15:12:34 UTC  CROP  P01 P01_c01.jpg scan_box=444,219,879,377 size=700x254
2026-12-03 15:12:34 UTC  CROP  P02 P02_c01.jpg scan_box=1071,362,1335,471 size=700x289
2026-12-03 15:12:35 UTC  CROP  P03 P03_c01.jpg scan_box=530,566,619,682 size=537x700
2026-12-03 15:12:35 UTC  CROP  P04 P04_c01.jpg scan_box=1285,548,1572,652 size=700x254
2026-12-03 15:12:35 UTC  CROP  P05 P05_c01.jpg scan_box=1309,718,1664,855 size=700x270
2026-12-03 15:12:35 UTC  CROP  P06 P06_c01.jpg scan_box=516,876,718,964 size=700x305
2026-12-03 15:12:36 UTC  CROP  P09 P09_c01.jpg scan_box=645,1347,965,1429 size=700x179
2026-12-03 15:12:36 UTC  CROP  P10 P10_c01.jpg scan_box=545,1697,607,1771 size=586x700
2026-12-03 15:12:36 UTC  CROP  P11 P11_c01.jpg scan_box=449,1715,775,1819 size=700x223
2026-12-03 15:12:36 UTC  CROP  P12 P12_c01.jpg scan_box=284,1945,708,2038 size=700x154
2026-12-03 15:12:37 UTC  CROP  P13 P13_c01.jpg scan_box=875,1935,1116,2004 size=700x200
2026-12-03 15:12:37 UTC  CROP  P14 P14_c01.jpg scan_box=1278,1903,1448,1980 size=700x317
2026-12-03 15:12:37 UTC  CROP  P15 P15_c01.jpg scan_box=1290,1964,1613,2064 size=700x217
2026-12-03 15:12:37 UTC  CROP  P16 P16_c01.jpg scan_box=536,2097,1016,2213 size=700x169
2026-12-03 15:12:38 UTC  CROP  P16 P16_c02.jpg scan_box=1146,2094,1484,2184 size=700x186
2026-12-03 15:12:38 UTC  CROP  P17 P17_c01.jpg scan_box=631,2205,703,2274 size=700x671
2026-12-03 15:12:38 UTC  CROP  P18 P18_c01.jpg scan_box=729,2195,1169,2282 size=700x138
2026-12-03 15:12:38 UTC  CROP  P19 P19_c01.jpg scan_box=1205,2195,1315,2287 size=700x585
2026-12-03 15:14:17 UTC  CROP  P20 P20_c01.jpg scan_box=15,219,415,670 size=621x700 on=page.jpg
2026-12-03 15:14:18 UTC  CROP  P01 P01_c02.jpg scan_box=443,267,594,364 size=700x450 on=G01
2026-12-03 15:14:48 UTC  READINGS  places=18 letters=36 seen_sha256=93bdbbf7b4832426c45c7d71a50face52dabdc083ea7f7c261dec00e5d9d9be9
2026-12-03 15:16:53 UTC  CROP  X01 X01_c01.jpg scan_box=479,1015,611,1101 size=700x456 on=G03
2026-12-03 15:16:54 UTC  CROP  X02 X02_c01.jpg scan_box=548,1805,601,1863 size=640x700 on=G05
2026-12-03 15:16:54 UTC  CROP  X03 X03_c01.jpg scan_box=1158,651,1365,721 size=700x237 on=G02
2026-12-03 15:20:22 UTC  APPLY  places=18 changed=12 page_sha256=f4bce5c81cf36ea9e3ed026ccf9bb064ba9a4249e077da7b54814a765e5d38cc answers_sha256=cdd8d6d512332a64cd0ade58bb342beda529362e9c4f6bc8d11b65bafcd857af unknown_commands=0
2026-12-03 15:20:22 UTC  DONE  all conditions hold
2026-12-03 15:31:43 UTC  DONE  all conditions hold
```
