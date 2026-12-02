# How the run worked: Q93_30_93_115

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_30_93_115

Page: cote 93, scan 115. Written by tools/done.py from out/progress.log, 2026-12-02 09:02:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 4 |
| SKELETON | 11 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:43:42 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=27
2026-12-02 08:44:19 UTC  CROP  P03 P03_c01.jpg scan_box=577,99,900,194 size=700x206
2026-12-02 08:44:20 UTC  CROP  P05 P05_c01.jpg scan_box=393,182,620,263 size=700x250
2026-12-02 08:44:20 UTC  CROP  P06 P06_c01.jpg scan_box=511,288,893,370 size=700x150
2026-12-02 08:44:20 UTC  CROP  P07 P07_c01.jpg scan_box=717,396,855,466 size=700x355
2026-12-02 08:44:20 UTC  CROP  P08 P08_c01.jpg scan_box=857,401,978,462 size=700x353
2026-12-02 08:44:20 UTC  CROP  P09 P09_c01.jpg scan_box=1160,402,1338,461 size=700x232
2026-12-02 08:44:20 UTC  CROP  P10 P10_c01.jpg scan_box=1025,450,1183,540 size=700x399
2026-12-02 08:44:20 UTC  CROP  P11 P11_c01.jpg scan_box=475,571,658,634 size=700x241
2026-12-02 08:44:21 UTC  CROP  P12 P12_c01.jpg scan_box=253,665,363,744 size=700x503
2026-12-02 08:44:21 UTC  CROP  P13 P13_c01.jpg scan_box=383,619,744,718 size=700x192
2026-12-02 08:44:21 UTC  CROP  P14 P14_c01.jpg scan_box=1075,629,1387,697 size=700x153
2026-12-02 08:44:21 UTC  CROP  P15 P15_c01.jpg scan_box=241,757,510,816 size=700x154
2026-12-02 08:44:21 UTC  CROP  P17 P17_c01.jpg scan_box=899,740,1013,805 size=700x399
2026-12-02 08:44:21 UTC  CROP  P19 P19_c01.jpg scan_box=926,924,1362,1013 size=700x143
2026-12-02 08:44:22 UTC  CROP  P20 P20_c01.jpg scan_box=662,1108,1029,1179 size=700x135
2026-12-02 08:44:22 UTC  CROP  P21 P21_c01.jpg scan_box=1261,1098,1476,1171 size=700x238
2026-12-02 08:44:22 UTC  CROP  P22 P22_c01.jpg scan_box=1196,1188,1473,1249 size=700x154
2026-12-02 08:44:22 UTC  CROP  P23 P23_c01.jpg scan_box=600,1347,1063,1417 size=700x106
2026-12-02 08:44:22 UTC  CROP  P24 P24_c01.jpg scan_box=246,1450,463,1524 size=700x239
2026-12-02 08:44:22 UTC  CROP  P25 P25_c01.jpg scan_box=237,1548,788,1613 size=700x83
2026-12-02 08:44:22 UTC  CROP  P26 P26_c01.jpg scan_box=932,1551,1369,1613 size=700x99
2026-12-02 08:44:23 UTC  CROP  P27 P27_c01.jpg scan_box=1240,1624,1451,1698 size=700x245
2026-12-02 08:44:23 UTC  CROP  X01 X01_c01.jpg scan_box=315,494,411,554 size=700x438 on=G02
2026-12-02 08:44:23 UTC  CROP  X02 X02_c01.jpg scan_box=1031,131,1276,207 size=700x217 on=G01
2026-12-02 08:45:22 UTC  READINGS  places=22 letters=44 seen_sha256=d0136dc8a0b86640b2301232cb956f74cbb33b7b95810d7c597237ed25886a5f
2026-12-02 08:48:06 UTC  APPLY  places=22 changed=10 page_sha256=90d62f587da410e680f5c55bcb758c84edf18669ebff5b56968cfb48c3bf4fe1 answers_sha256=441ca04594052dcbb67978d6338ae957fcc396ca3d152f3af39487480fe3e267 unknown_commands=0
2026-12-02 08:48:06 UTC  DONE  all conditions hold
2026-12-02 08:58:11 UTC  DONE  all conditions hold
2026-12-02 09:02:33 UTC  DONE  all conditions hold
```
