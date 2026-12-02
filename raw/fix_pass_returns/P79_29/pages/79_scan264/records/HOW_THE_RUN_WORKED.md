# How the run worked: P79_29_79_264

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_29_79_264

Page: cote 79, scan 264. Written by tools/done.py from out/progress.log, 2026-12-02 08:33:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:41:47 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=38
2026-12-01 18:42:35 UTC  CROP  P01 P01_c01.jpg scan_box=306,40,511,154 size=700x389
2026-12-01 18:42:37 UTC  CROP  P01 P01_c02.jpg scan_box=817,43,1175,140 size=700x190
2026-12-01 18:42:37 UTC  CROP  P02 P02_c01.jpg scan_box=323,167,574,253 size=700x240
2026-12-01 18:42:38 UTC  CROP  P05 P05_c01.jpg scan_box=307,384,439,470 size=700x456
2026-12-01 18:42:38 UTC  CROP  P05 P05_c02.jpg scan_box=616,346,1127,474 size=700x175
2026-12-01 18:42:39 UTC  CROP  P06 P06_c01.jpg scan_box=613,461,1010,547 size=700x152
2026-12-01 18:42:39 UTC  CROP  P07 P07_c01.jpg scan_box=610,556,1045,639 size=700x134
2026-12-01 18:42:39 UTC  CROP  P11 P11_c01.jpg scan_box=605,602,755,672 size=700x327
2026-12-01 18:42:40 UTC  CROP  P12 P12_c01.jpg scan_box=282,673,413,757 size=700x449
2026-12-01 18:42:40 UTC  CROP  P12 P12_c02.jpg scan_box=618,643,1019,747 size=700x182
2026-12-01 18:42:40 UTC  CROP  P13 P13_c01.jpg scan_box=285,776,418,855 size=700x416
2026-12-01 18:42:41 UTC  CROP  P13 P13_c02.jpg scan_box=611,743,993,859 size=700x213
2026-12-01 18:42:41 UTC  CROP  P15 P15_c01.jpg scan_box=977,826,1345,937 size=700x211
2026-12-01 18:42:41 UTC  CROP  P20 P20_c01.jpg scan_box=604,1109,1412,1204 size=700x82
2026-12-01 18:42:41 UTC  CROP  P21 P21_c01.jpg scan_box=577,1277,927,1426 size=700x298
2026-12-01 18:42:42 UTC  CROP  P21 P21_c02.jpg scan_box=1046,1241,1658,1394 size=700x175
2026-12-01 18:42:43 UTC  CROP  P22 P22_c01.jpg scan_box=296,1369,1076,1466 size=700x87
2026-12-01 18:42:44 UTC  CROP  P23 P23_c01.jpg scan_box=572,1437,1069,1511 size=700x104
2026-12-01 18:42:44 UTC  CROP  P24 P24_c01.jpg scan_box=303,1505,596,1609 size=700x248
2026-12-01 18:42:45 UTC  CROP  P27 P27_c01.jpg scan_box=949,1636,1362,1719 size=700x141
2026-12-01 18:42:45 UTC  CROP  P29 P29_c01.jpg scan_box=445,1815,1260,1963 size=700x127
2026-12-01 18:42:46 UTC  CROP  P30 P30_c01.jpg scan_box=1262,1775,1581,1892 size=700x257
2026-12-01 18:42:46 UTC  CROP  P31 P31_c01.jpg scan_box=666,1901,832,1993 size=700x388
2026-12-01 18:42:47 UTC  CROP  P33 P33_c01.jpg scan_box=330,1983,951,2085 size=700x115
2026-12-01 18:42:47 UTC  CROP  P37 P37_c01.jpg scan_box=336,2155,1123,2263 size=700x96
2026-12-01 18:42:48 UTC  CROP  P38 P38_c01.jpg scan_box=684,2261,1060,2343 size=700x153
2026-12-01 18:43:55 UTC  CROP  P06 P06_c02.jpg scan_box=1036,451,1334,546 size=700x223
2026-12-01 18:43:55 UTC  CROP  P21 P21_c03.jpg scan_box=861,1234,944,1381 size=395x700
2026-12-01 18:43:56 UTC  CROP  P37 P37_c02.jpg scan_box=934,2144,1151,2226 size=700x265
2026-12-01 18:43:57 UTC  CROP  P38 P38_c02.jpg scan_box=389,2299,532,2343 size=700x215
2026-12-02 07:58:22 UTC  READINGS  places=21 letters=42 seen_sha256=d77661b977e69dcbfeae469632aadf400b93311793abc2cefed44be36e1f2810
2026-12-02 08:01:17 UTC  APPLY  places=21 changed=8 page_sha256=5f2a5e9844b51300da1e9b989e26f92a83e5bd2d8d3f859df02b246168920f39 answers_sha256=1f71916ca639a7a6036390389c14cea84ebd2ac3c876dbc2babf1a41f4f18c9a unknown_commands=0
2026-12-02 08:01:17 UTC  DONE  all conditions hold
2026-12-02 08:28:19 UTC  APPLY  places=21 changed=8 page_sha256=5f2a5e9844b51300da1e9b989e26f92a83e5bd2d8d3f859df02b246168920f39 answers_sha256=f540ccf2876346b49bccb9bd9850d9c670fb08240c157d1d04dc67247d82c5d3 unknown_commands=0
2026-12-02 08:28:19 UTC  DONE  all conditions hold
2026-12-02 08:30:07 UTC  DONE  all conditions hold
2026-12-02 08:33:34 UTC  DONE  all conditions hold
```
