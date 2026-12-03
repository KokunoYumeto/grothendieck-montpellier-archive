# How the run worked: Q123_02_123_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_02_123_012

Page: cote 123, scan 12. Written by tools/done.py from out/progress.log, 2026-12-03 19:06:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 9 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 3 |
| SKELETON | 11 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:00:53 UTC  PLACES  places=28 pictures=3 his=9 placed_by_map=38
2026-12-03 19:01:37 UTC  CROP  P03 P03_c01.jpg scan_box=868,55,1422,134 size=700x100
2026-12-03 19:01:37 UTC  CROP  P04 P04_c01.jpg scan_box=903,93,1271,148 size=700x105
2026-12-03 19:01:37 UTC  CROP  P05 P05_c01.jpg scan_box=278,99,678,171 size=700x126
2026-12-03 19:01:37 UTC  CROP  P08 P08_c01.jpg scan_box=893,136,1207,198 size=700x138
2026-12-03 19:01:37 UTC  CROP  P09 P09_c01.jpg scan_box=1008,177,1374,250 size=700x140
2026-12-03 19:01:37 UTC  CROP  P11 P11_c01.jpg scan_box=590,275,725,330 size=700x285
2026-12-03 19:01:38 UTC  CROP  P14 P14_c01.jpg scan_box=624,332,889,400 size=700x180
2026-12-03 19:01:38 UTC  CROP  P15 P15_c01.jpg scan_box=1426,305,1533,398 size=700x608
2026-12-03 19:01:38 UTC  CROP  P16 P16_c01.jpg scan_box=721,361,1199,451 size=700x132
2026-12-03 19:01:38 UTC  CROP  P17 P17_c01.jpg scan_box=1142,361,1579,457 size=700x154
2026-12-03 19:01:38 UTC  CROP  P20 P20_c01.jpg scan_box=1241,449,1570,519 size=700x149
2026-12-03 19:01:39 UTC  CROP  P22 P22_c01.jpg scan_box=978,523,1178,578 size=700x192
2026-12-03 19:01:39 UTC  CROP  P25 P25_c01.jpg scan_box=1398,544,1527,609 size=700x353
2026-12-03 19:01:39 UTC  CROP  P26 P26_c01.jpg scan_box=281,633,705,723 size=700x149
2026-12-03 19:01:39 UTC  CROP  P27 P27_c01.jpg scan_box=493,648,936,727 size=700x125
2026-12-03 19:01:39 UTC  CROP  P28 P28_c01.jpg scan_box=604,695,1081,792 size=700x142
2026-12-03 19:01:39 UTC  CROP  P29 P29_c01.jpg scan_box=294,806,906,928 size=700x140
2026-12-03 19:01:40 UTC  CROP  P29 P29_c02.jpg scan_box=1110,739,1500,859 size=700x215
2026-12-03 19:01:40 UTC  CROP  P30 P30_c01.jpg scan_box=884,815,1163,918 size=700x258
2026-12-03 19:01:40 UTC  CROP  P31 P31_c01.jpg scan_box=948,996,1165,1096 size=700x323
2026-12-03 19:01:40 UTC  CROP  P31 P31_c02.jpg scan_box=1308,949,1627,1033 size=700x184
2026-12-03 19:01:40 UTC  CROP  P32 P32_c01.jpg scan_box=526,1189,800,1284 size=700x243
2026-12-03 19:01:40 UTC  CROP  P33 P33_c01.jpg scan_box=608,1184,800,1278 size=700x343
2026-12-03 19:01:40 UTC  CROP  P34 P34_c01.jpg scan_box=873,1171,1177,1258 size=700x200
2026-12-03 19:01:41 UTC  CROP  P35 P35_c01.jpg scan_box=846,1301,1206,1367 size=700x128
2026-12-03 19:01:41 UTC  CROP  P36 P36_c01.jpg scan_box=1093,1369,1566,1458 size=700x132
2026-12-03 19:01:41 UTC  CROP  P37 P37_c01.jpg scan_box=555,1574,707,1676 size=700x470
2026-12-03 19:01:41 UTC  CROP  P38 P38_c01.jpg scan_box=949,1809,1572,1955 size=700x164
2026-12-03 19:01:41 UTC  CROP  P39 P39_c01.jpg scan_box=19,576,259,684 size=700x315 on=G01
2026-12-03 19:01:41 UTC  CROP  P40 P40_c01.jpg scan_box=66,1610,306,1751 size=700x411 on=G03
2026-12-03 19:02:55 UTC  READINGS  places=28 letters=56 seen_sha256=42fb2207a9dbc4522772ecbdcaf851b09e7fe36a8fd18820829bb734f68d5478
2026-12-03 19:03:47 UTC  CROP  P03 P03_c02.jpg scan_box=763,17,1482,63 size=700x45
2026-12-03 19:03:47 UTC  CROP  P05 P05_c02.jpg scan_box=278,99,560,148 size=700x122
2026-12-03 19:03:47 UTC  CROP  P15 P15_c02.jpg scan_box=1224,311,1532,381 size=700x159
2026-12-03 19:03:47 UTC  CROP  P28 P28_c02.jpg scan_box=1113,718,1234,774 size=700x324
2026-12-03 19:05:48 UTC  APPLY-STOPPED  rows P38 and P40 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 19:06:12 UTC  APPLY  places=28 changed=8 page_sha256=a19dd2f8273ea26974685da7caecee0af814e740691ce630086fc5212573afa3 answers_sha256=47a2239afcc732d55f21989a0e9efd76a7091b0eaedf13faa62c8c5dc0088957 unknown_commands=0
2026-12-03 19:06:12 UTC  DONE  all conditions hold
```
