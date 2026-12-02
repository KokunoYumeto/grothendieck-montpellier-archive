# How the run worked: Q158_11_158_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_11_158_062

Page: cote 158, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| PLAIN | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:54:52 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=23
2026-12-02 12:56:07 UTC  CROP  P01 P01_c01.jpg scan_box=914,788,1130,882 size=700x305
2026-12-02 12:56:08 UTC  CROP  P01 P01_c02.jpg scan_box=1245,778,1458,868 size=700x296
2026-12-02 12:56:09 UTC  CROP  P02 P02_c01.jpg scan_box=0,1096,219,1391 size=520x700 on=G02
2026-12-02 12:56:09 UTC  CROP  P03 P03_c01.jpg scan_box=871,947,1105,1407 size=356x700 on=G02
2026-12-02 12:56:10 UTC  CROP  P04 P04_c01.jpg scan_box=1171,1252,1514,1538 size=700x584
2026-12-02 12:56:11 UTC  CROP  P05 P05_c01.jpg scan_box=652,1645,886,1747 size=700x305
2026-12-02 12:56:11 UTC  CROP  P07 P07_c01.jpg scan_box=633,1694,1596,1860 size=700x121
2026-12-02 12:56:12 UTC  CROP  P09 P09_c01.jpg scan_box=533,1825,714,1986 size=700x623
2026-12-02 12:56:12 UTC  CROP  P10 P10_c01.jpg scan_box=633,1863,1003,2000 size=700x259
2026-12-02 12:56:13 UTC  CROP  P11 P11_c01.jpg scan_box=995,1870,1327,1990 size=700x253 on=G04
2026-12-02 12:56:13 UTC  CROP  P12 P12_c01.jpg scan_box=1331,1863,1674,1996 size=700x271 on=G04
2026-12-02 12:56:14 UTC  CROP  P13 P13_c01.jpg scan_box=664,2021,963,2094 size=700x171 on=G04
2026-12-02 12:56:15 UTC  CROP  P14 P14_c01.jpg scan_box=1250,1955,1529,2065 size=700x276 on=G04
2026-12-02 12:56:16 UTC  CROP  P15 P15_c01.jpg scan_box=667,2060,789,2185 size=683x700 on=G04
2026-12-02 12:56:16 UTC  CROP  P16 P16_c01.jpg scan_box=751,2052,916,2154 size=700x433 on=G04
2026-12-02 12:56:17 UTC  CROP  P17 P17_c01.jpg scan_box=955,2043,1647,2140 size=700x98 on=G04
2026-12-02 12:56:18 UTC  CROP  P18 P18_c01.jpg scan_box=800,2143,1083,2258 size=700x284 on=G04
2026-12-02 12:56:19 UTC  CROP  P19 P19_c01.jpg scan_box=1095,2124,1545,2199 size=700x117 on=G04
2026-12-02 12:56:19 UTC  CROP  P20 P20_c01.jpg scan_box=658,2227,942,2328 size=700x249
2026-12-02 12:56:20 UTC  CROP  P23 P23_c01.jpg scan_box=177,2116,532,2335 size=700x432
2026-12-02 12:56:20 UTC  CROP  P24 P24_c01.jpg scan_box=185,1711,701,2082 size=700x503 on=G03
2026-12-02 12:56:21 UTC  CROP  P24 P24_c02.jpg scan_box=583,1389,1087,1727 size=700x469 on=G03
2026-12-02 12:57:12 UTC  CROP  P01 P01_c03.jpg scan_box=1113,790,1259,864 size=700x355
2026-12-02 12:57:12 UTC  CROP  P03 P03_c02.jpg scan_box=1202,1074,1488,1177 size=700x252 on=G02
2026-12-02 12:57:13 UTC  CROP  P23 P23_c02.jpg scan_box=1007,2242,1501,2316 size=700x105 on=G04
2026-12-02 12:58:12 UTC  READINGS  places=20 letters=38 seen_sha256=2cb235ea90008096602884032db7096b5f9979fd7e561a279c0016928f5eb810
2026-12-02 12:59:20 UTC  CROP  P02 P02_c02.jpg scan_box=868,1211,1107,1404 size=700x565 on=G02
2026-12-02 12:59:21 UTC  CROP  P17 P17_c02.jpg scan_box=1334,2035,1577,2135 size=700x288 on=G04
2026-12-02 13:01:31 UTC  APPLY  places=20 changed=8 page_sha256=98309a01ee01dfb7f6b4e8903cb9ddf8dab5f0588624d472f01daddb5b0c8233 answers_sha256=e2e91eff9ca0a4ec45537037ce56b92ecbfeb3695692c1cfae85dc7e5581a1ea unknown_commands=0
2026-12-02 13:01:31 UTC  DONE  all conditions hold
2026-12-02 13:20:08 UTC  APPLY  places=20 changed=8 page_sha256=98309a01ee01dfb7f6b4e8903cb9ddf8dab5f0588624d472f01daddb5b0c8233 answers_sha256=ac9fe30e82b3e00ad72a2b4dbfaec27560d117170139abb0a73b322bbfe16225 unknown_commands=0
2026-12-02 13:20:08 UTC  DONE  all conditions hold
2026-12-02 13:30:51 UTC  DONE  all conditions hold
```
