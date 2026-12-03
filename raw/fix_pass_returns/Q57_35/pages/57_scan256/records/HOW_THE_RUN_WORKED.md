# How the run worked: Q57_35_57_256

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_35_57_256

Page: cote 57, scan 256. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SKELETON | 9 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 20 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:17:28 UTC  PLACES  places=27 pictures=4 his=0 placed_by_map=26
2026-12-03 14:18:41 UTC  CROP  P01 P01_c01.jpg scan_box=245,101,788,318 size=700x280
2026-12-03 14:18:41 UTC  CROP  P01 P01_c02.jpg scan_box=784,93,1202,309 size=700x362
2026-12-03 14:18:41 UTC  CROP  P01 P01_c03.jpg scan_box=1209,100,1677,325 size=700x337
2026-12-03 14:18:41 UTC  CROP  P02 P02_c01.jpg scan_box=1222,386,1503,446 size=700x149
2026-12-03 14:18:41 UTC  CROP  P03 P03_c01.jpg scan_box=708,414,1224,510 size=700x130
2026-12-03 14:18:41 UTC  CROP  P04 P04_c01.jpg scan_box=987,491,1677,572 size=700x82
2026-12-03 14:18:42 UTC  CROP  P05 P05_c01.jpg scan_box=699,485,936,547 size=700x183
2026-12-03 14:18:42 UTC  CROP  P06 P06_c01.jpg scan_box=722,535,943,602 size=700x212
2026-12-03 14:18:42 UTC  CROP  P07 P07_c01.jpg scan_box=1147,512,1413,620 size=700x284
2026-12-03 14:18:42 UTC  CROP  P09 P09_c01.jpg scan_box=785,617,1226,709 size=700x146
2026-12-03 14:18:42 UTC  CROP  P10 P10_c01.jpg scan_box=1391,621,1491,711 size=700x630
2026-12-03 14:18:42 UTC  CROP  P11 P11_c01.jpg scan_box=1479,613,1677,722 size=700x385
2026-12-03 14:18:42 UTC  CROP  P12 P12_c01.jpg scan_box=272,692,593,827 size=700x294 on=G02
2026-12-03 14:18:43 UTC  CROP  P13 P13_c01.jpg scan_box=397,673,801,831 size=700x274
2026-12-03 14:18:43 UTC  CROP  P13 P13_c02.jpg scan_box=896,747,1325,849 size=700x166
2026-12-03 14:18:43 UTC  CROP  P15 P15_c01.jpg scan_box=270,1010,636,1147 size=700x262
2026-12-03 14:18:43 UTC  CROP  P16 P16_c01.jpg scan_box=479,1139,796,1246 size=700x236
2026-12-03 14:18:43 UTC  CROP  P17 P17_c01.jpg scan_box=464,1265,956,1367 size=700x145
2026-12-03 14:18:43 UTC  CROP  P18 P18_c01.jpg scan_box=483,1252,1092,1438 size=700x214
2026-12-03 14:18:44 UTC  CROP  P18 P18_c02.jpg scan_box=1081,1231,1673,1480 size=700x294
2026-12-03 14:18:44 UTC  CROP  P19 P19_c01.jpg scan_box=331,1598,436,1700 size=700x680
2026-12-03 14:18:44 UTC  CROP  P20 P20_c01.jpg scan_box=440,1612,540,1704 size=700x644
2026-12-03 14:18:44 UTC  CROP  P21 P21_c01.jpg scan_box=246,1770,733,1854 size=700x121
2026-12-03 14:18:44 UTC  CROP  P23 P23_c01.jpg scan_box=721,1843,876,1909 size=700x298
2026-12-03 14:18:44 UTC  CROP  P24 P24_c01.jpg scan_box=1172,1840,1678,1971 size=700x181
2026-12-03 14:18:45 UTC  CROP  P24 P24_c02.jpg scan_box=386,1934,653,2041 size=700x281
2026-12-03 14:18:45 UTC  CROP  P25 P25_c01.jpg scan_box=722,1929,1512,2032 size=700x91
2026-12-03 14:18:45 UTC  CROP  P28 P28_c01.jpg scan_box=110,415,374,903 size=379x700 on=page.jpg
2026-12-03 14:18:45 UTC  CROP  P29 P29_c01.jpg scan_box=20,1293,281,1571 size=657x700
2026-12-03 14:18:45 UTC  CROP  P30 P30_c01.jpg scan_box=1572,1225,1679,1477 size=297x700 on=G02
2026-12-03 14:20:32 UTC  CROP  P28 P28_c02.jpg scan_box=33,434,511,934 size=669x700 on=G01
2026-12-03 14:20:32 UTC  CROP  P29 P29_c02.jpg scan_box=20,1529,325,1808 size=700x640 on=M01
2026-12-03 14:20:32 UTC  CROP  P18 P18_c03.jpg scan_box=288,1286,633,1407 size=700x246
2026-12-03 14:21:36 UTC  READINGS  places=27 letters=53 seen_sha256=6dc0abd9fe8afa16959c1610765db54db2b8f22dabd2d4c37a801778a4dd0ebf
2026-12-03 14:26:22 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 14:26:32 UTC  CROP  X01 X01_c01.jpg scan_box=449,869,854,961 size=700x159 on=G02
2026-12-03 14:26:54 UTC  CROP  X02 X02_c01.jpg scan_box=1193,1739,1340,1816 size=700x367 on=G03
2026-12-03 14:27:06 UTC  APPLY  places=27 changed=15 page_sha256=3931ee001eb968fc0e88edd1012db71f788d0666e6ce16a109f84afdfcc5edef answers_sha256=bcc38be140fc5cdab8b546b11cecbaffb6f87aea30d7ce79653dc239d2be812a unknown_commands=0
2026-12-03 14:27:06 UTC  DONE  all conditions hold
2026-12-03 14:45:51 UTC  DONE  all conditions hold
```
