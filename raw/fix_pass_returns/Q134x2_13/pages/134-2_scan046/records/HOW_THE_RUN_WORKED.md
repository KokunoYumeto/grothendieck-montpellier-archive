# How the run worked: Q134x2_13_134-2_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_13_134-2_046

Page: cote 134-2, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 08:53:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 45 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

45 places listed.

| by choice | places |
|---|---|
| a letter | 33 |
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 8 |
| SENSE | 1 |
| SKELETON | 13 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 43 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 12 |
| kept, without a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:59 UTC  PLACES  places=45 pictures=8 his=8 placed_by_map=48
2026-12-02 08:23:29 UTC  CROP  P02 P02_c01.jpg scan_box=1032,104,1115,153 size=700x413
2026-12-02 08:23:29 UTC  CROP  P05 P05_c01.jpg scan_box=1446,158,1534,218 size=700x477
2026-12-02 08:23:29 UTC  CROP  P06 P06_c01.jpg scan_box=792,199,895,257 size=700x394
2026-12-02 08:23:29 UTC  CROP  P08 P08_c01.jpg scan_box=521,261,622,313 size=700x360
2026-12-02 08:23:29 UTC  CROP  P10 P10_c01.jpg scan_box=1283,317,1353,372 size=700x550
2026-12-02 08:23:30 UTC  CROP  P11 P11_c01.jpg scan_box=1348,316,1435,371 size=700x443
2026-12-02 08:23:30 UTC  CROP  P15 P15_c01.jpg scan_box=1411,425,1493,478 size=700x452
2026-12-02 08:23:30 UTC  CROP  P17 P17_c01.jpg scan_box=781,554,884,637 size=700x564
2026-12-02 08:23:30 UTC  CROP  P18 P18_c01.jpg scan_box=454,582,575,675 size=700x538
2026-12-02 08:23:30 UTC  CROP  P26 P26_c01.jpg scan_box=776,950,891,1005 size=700x335
2026-12-02 08:23:30 UTC  CROP  P28 P28_c01.jpg scan_box=851,1148,1300,1216 size=700x106
2026-12-02 08:23:30 UTC  CROP  P29 P29_c01.jpg scan_box=1516,1223,1654,1291 size=700x345
2026-12-02 08:23:31 UTC  CROP  P31 P31_c01.jpg scan_box=686,1341,772,1405 size=700x521
2026-12-02 08:23:31 UTC  CROP  P36 P36_c01.jpg scan_box=845,1607,1078,1662 size=700x165
2026-12-02 08:23:31 UTC  CROP  P37 P37_c01.jpg scan_box=1525,1610,1626,1680 size=700x485
2026-12-02 08:23:31 UTC  CROP  P38 P38_c01.jpg scan_box=1199,1662,1270,1714 size=700x513
2026-12-02 08:23:31 UTC  CROP  P39 P39_c01.jpg scan_box=588,1751,761,1815 size=700x259
2026-12-02 08:23:31 UTC  CROP  P40 P40_c01.jpg scan_box=626,1871,697,1934 size=700x621
2026-12-02 08:23:32 UTC  CROP  P41 P41_c01.jpg scan_box=764,1872,840,1935 size=700x580
2026-12-02 08:23:32 UTC  CROP  P42 P42_c01.jpg scan_box=1334,1876,1393,1937 size=677x700
2026-12-02 08:23:32 UTC  CROP  P44 P44_c01.jpg scan_box=159,1924,580,1985 size=700x101
2026-12-02 08:23:32 UTC  CROP  P47 P47_c01.jpg scan_box=1146,2094,1254,2177 size=700x538
2026-12-02 08:23:32 UTC  CROP  P51 P51_c01.jpg scan_box=129,1213,239,1287 size=700x471 on=G05
2026-12-02 08:23:32 UTC  CROP  P52 P52_c01.jpg scan_box=9,1137,164,1275 size=700x623 on=G05
2026-12-02 08:25:47 UTC  READINGS  places=45 letters=90 seen_sha256=1b188acf4c808c3b02a3df555084c3a2d4a1dace129547763a47fd9c6ba97900
2026-12-02 08:27:13 UTC  CROP  P28 P28_c02.jpg scan_box=399,1142,734,1216 size=700x155
2026-12-02 08:27:13 UTC  CROP  P39 P39_c02.jpg scan_box=692,1755,770,1813 size=700x521
2026-12-02 08:27:13 UTC  CROP  P51 P51_c02.jpg scan_box=8,1142,178,1267 size=700x515 on=G05
2026-12-02 08:27:13 UTC  CROP  P52 P52_c02.jpg scan_box=126,1210,245,1294 size=700x494 on=G05
2026-12-02 08:27:13 UTC  CROP  P28 P28_c03.jpg scan_box=35,1041,343,1400 size=601x700 on=G05
2026-12-02 08:30:23 UTC  APPLY  places=45 changed=12 page_sha256=6df723b549f58282f27efe687865907925bfa3d9423d1323b50459266316b4f8 answers_sha256=2e82bd7f8aa96ef9600bb783cc308e6c2f4720e4bb865040889e4bfed79c108e unknown_commands=0
2026-12-02 08:30:23 UTC  DONE  all conditions hold
2026-12-02 08:53:27 UTC  DONE  all conditions hold
```
