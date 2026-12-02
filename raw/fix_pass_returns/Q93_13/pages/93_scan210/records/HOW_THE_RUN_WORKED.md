# How the run worked: Q93_13_93_210

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_13_93_210

Page: cote 93, scan 210. Written by tools/done.py from out/progress.log, 2026-12-02 09:42:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: P18 (none (G04 x0.91)).

## The log

```
2026-12-02 08:57:02 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=27
2026-12-02 08:58:53 UTC  CROP  P02 P02_c01.jpg scan_box=1029,24,1165,121 size=700x499
2026-12-02 08:58:53 UTC  CROP  P02 P02_c02.jpg scan_box=1152,27,1379,125 size=700x302
2026-12-02 08:58:53 UTC  CROP  P04 P04_c01.jpg scan_box=940,326,1079,445 size=700x599
2026-12-02 08:58:53 UTC  CROP  P04 P04_c02.jpg scan_box=1196,322,1382,438 size=700x437
2026-12-02 08:58:53 UTC  CROP  P07 P07_c01.jpg scan_box=726,660,886,775 size=700x503
2026-12-02 08:58:54 UTC  CROP  P08 P08_c01.jpg scan_box=293,819,465,887 size=700x277
2026-12-02 08:58:54 UTC  CROP  P09 P09_c01.jpg scan_box=561,997,681,1084 size=700x508
2026-12-02 08:58:54 UTC  CROP  P10 P10_c01.jpg scan_box=400,1119,498,1169 size=700x357
2026-12-02 08:58:54 UTC  CROP  P11 P11_c01.jpg scan_box=888,1138,1322,1307 size=700x273
2026-12-02 08:58:54 UTC  CROP  P11 P11_c02.jpg scan_box=1298,1131,1680,1294 size=700x299
2026-12-02 08:58:54 UTC  CROP  P12 P12_c01.jpg scan_box=1155,1344,1293,1395 size=700x259
2026-12-02 08:58:55 UTC  CROP  P13 P13_c01.jpg scan_box=274,1459,734,1532 size=700x111
2026-12-02 08:58:55 UTC  CROP  P14 P14_c01.jpg scan_box=938,1396,1673,1493 size=700x92
2026-12-02 08:58:55 UTC  CROP  P16 P16_c01.jpg scan_box=426,1624,627,1691 size=700x233
2026-12-02 08:58:55 UTC  CROP  P17 P17_c01.jpg scan_box=1201,1593,1375,1695 size=700x410
2026-12-02 08:58:55 UTC  CROP  P19 P19_c01.jpg scan_box=720,1700,868,1796 size=700x454
2026-12-02 08:58:56 UTC  CROP  P24 P24_c01.jpg scan_box=1018,1965,1261,2047 size=700x236
2026-12-02 08:58:56 UTC  CROP  P24 P24_c02.jpg scan_box=1271,1953,1625,2042 size=700x176
2026-12-02 08:58:56 UTC  CROP  P25 P25_c01.jpg scan_box=313,2040,590,2115 size=700x190
2026-12-02 08:59:57 UTC  CROP  P06 P06_c01.jpg scan_box=287,605,395,673 size=700x441
2026-12-02 08:59:57 UTC  CROP  P11 P11_c03.jpg scan_box=1144,1178,1338,1234 size=700x202
2026-12-02 09:00:55 UTC  READINGS  places=18 letters=35 seen_sha256=eae006fb06ddd946738106a1a6e05e7c939d9525b3ee52b7b1a293d350f8636e
2026-12-02 09:02:46 UTC  CROP  X02 X02_c01.jpg scan_box=1275,2046,1378,2113 size=700x455 on=G05
2026-12-02 09:04:53 UTC  APPLY  places=18 changed=7 page_sha256=3b30586bc42f4d9d6556bfc6aa92730d15e9b999335d7a0472f891f12440f1df answers_sha256=ad28aae47f9d259e96afcc1e0f283115f767d51959446a584903d6e02287b2f7 unknown_commands=0
2026-12-02 09:04:53 UTC  DONE  all conditions hold
2026-12-02 09:38:37 UTC  DONE  all conditions hold
2026-12-02 09:42:02 UTC  DONE  all conditions hold
```
