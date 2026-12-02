# How the run worked: Q84_01_84_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_01_84_060

Page: cote 84, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 7 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:09 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=27
2026-12-02 11:45:03 UTC  CROP  P01 P01_c01.jpg scan_box=442,43,782,186 size=700x294
2026-12-02 11:45:03 UTC  CROP  P02 P02_c01.jpg scan_box=440,213,576,258 size=700x232
2026-12-02 11:45:03 UTC  CROP  P03 P03_c01.jpg scan_box=491,267,1045,337 size=700x88
2026-12-02 11:45:04 UTC  CROP  P04 P04_c01.jpg scan_box=1008,323,1343,436 size=700x236
2026-12-02 11:45:04 UTC  CROP  P05 P05_c01.jpg scan_box=1018,394,1194,439 size=700x179
2026-12-02 11:45:04 UTC  CROP  P06 P06_c01.jpg scan_box=400,468,969,542 size=700x91
2026-12-02 11:45:04 UTC  CROP  P07 P07_c01.jpg scan_box=677,853,981,943 size=700x207
2026-12-02 11:45:04 UTC  CROP  P09 P09_c01.jpg scan_box=904,1058,1259,1155 size=700x191
2026-12-02 11:45:05 UTC  CROP  P11 P11_c01.jpg scan_box=503,1200,993,1358 size=700x226
2026-12-02 11:45:05 UTC  CROP  P12 P12_c01.jpg scan_box=1127,1334,1352,1479 size=700x451
2026-12-02 11:45:05 UTC  CROP  P13 P13_c01.jpg scan_box=220,1523,710,1635 size=700x160
2026-12-02 11:45:05 UTC  CROP  P13 P13_c02.jpg scan_box=1101,1472,1663,1654 size=700x227
2026-12-02 11:45:05 UTC  CROP  P14 P14_c01.jpg scan_box=383,1659,861,1762 size=700x151
2026-12-02 11:45:05 UTC  CROP  P14 P14_c02.jpg scan_box=678,1847,1112,1939 size=700x148
2026-12-02 11:45:06 UTC  CROP  P15 P15_c01.jpg scan_box=1032,1782,1639,1984 size=700x233
2026-12-02 11:45:06 UTC  CROP  P16 P16_c01.jpg scan_box=256,1979,540,2081 size=700x251
2026-12-02 11:45:06 UTC  CROP  P17 P17_c01.jpg scan_box=906,2074,1132,2146 size=700x223
2026-12-02 11:45:06 UTC  CROP  P19 P19_c01.jpg scan_box=256,2178,347,2246 size=700x523 on=G06
2026-12-02 11:45:07 UTC  CROP  P20 P20_c01.jpg scan_box=374,2174,496,2241 size=700x384 on=G06
2026-12-02 11:45:07 UTC  CROP  P21 P21_c01.jpg scan_box=1195,2155,1291,2221 size=700x481 on=G06
2026-12-02 11:45:07 UTC  CROP  P23 P23_c01.jpg scan_box=1166,2206,1355,2274 size=700x252
2026-12-02 11:45:07 UTC  CROP  P25 P25_c01.jpg scan_box=853,2245,1060,2334 size=700x301
2026-12-02 11:45:08 UTC  CROP  P26 P26_c01.jpg scan_box=1042,2265,1238,2329 size=700x229
2026-12-02 11:45:08 UTC  CROP  P27 P27_c01.jpg scan_box=1522,2247,1632,2312 size=700x414
2026-12-02 11:48:02 UTC  READINGS  places=23 letters=43 seen_sha256=62a73c960cde5f6141593d567afd9070851bac7b45190edead8fd2ed39ffc6e2
2026-12-02 11:49:56 UTC  CROP  P03 P03_c02.jpg scan_box=907,264,1038,326 size=700x331
2026-12-02 11:49:56 UTC  CROP  P12 P12_c02.jpg scan_box=1213,1388,1312,1434 size=700x325
2026-12-02 11:49:57 UTC  CROP  P14 P14_c03.jpg scan_box=590,1686,718,1735 size=700x268
2026-12-02 11:49:57 UTC  CROP  X01 X01_c01.jpg scan_box=249,2255,534,2303 size=700x118 on=G06
2026-12-02 11:53:10 UTC  APPLY  places=23 changed=13 page_sha256=a98cb223f3cfed387c8ed084f380006d171c6e8c5e140d033e5374df47fe11a0 answers_sha256=3d1f4f3ab76b8a17f10fcf9a908cad07fb3450d2694bb47fbb9cccc2bb26da63 unknown_commands=0
2026-12-02 11:53:10 UTC  DONE  all conditions hold
2026-12-02 12:03:06 UTC  DONE  all conditions hold
2026-12-02 12:04:30 UTC  APPLY  places=23 changed=13 page_sha256=a98cb223f3cfed387c8ed084f380006d171c6e8c5e140d033e5374df47fe11a0 answers_sha256=cc09e807a3406cfd1f6387e4a472579384901f60237ed1829138aa9c78d11634 unknown_commands=0
2026-12-02 12:04:30 UTC  DONE  all conditions hold
2026-12-02 12:04:31 UTC  DONE  all conditions hold
```
