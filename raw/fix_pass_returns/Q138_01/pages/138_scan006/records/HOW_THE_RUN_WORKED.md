# How the run worked: Q138_01_138_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_01_138_006

Page: cote 138, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 13:21:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:29:56 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=19
2026-12-02 12:31:27 UTC  CROP  P01 P01_c01.jpg scan_box=386,78,532,159 size=700x388
2026-12-02 12:31:27 UTC  CROP  P02 P02_c01.jpg scan_box=450,141,539,218 size=700x606
2026-12-02 12:31:27 UTC  CROP  P03 P03_c01.jpg scan_box=847,118,1152,231 size=700x259
2026-12-02 12:31:27 UTC  CROP  P04 P04_c01.jpg scan_box=628,245,917,448 size=700x492
2026-12-02 12:31:28 UTC  CROP  P05 P05_c01.jpg scan_box=527,565,1111,687 size=700x146
2026-12-02 12:31:28 UTC  CROP  P06 P06_c01.jpg scan_box=249,668,411,733 size=700x281
2026-12-02 12:31:28 UTC  CROP  P07 P07_c01.jpg scan_box=597,754,980,905 size=700x276
2026-12-02 12:31:28 UTC  CROP  P09 P09_c01.jpg scan_box=1086,912,1337,1019 size=700x298
2026-12-02 12:31:28 UTC  CROP  P10 P10_c01.jpg scan_box=226,1058,934,1229 size=700x169
2026-12-02 12:31:29 UTC  CROP  P12 P12_c01.jpg scan_box=440,1381,1173,1501 size=700x115
2026-12-02 12:31:29 UTC  CROP  P14 P14_c01.jpg scan_box=327,1805,1054,1898 size=700x90
2026-12-02 12:31:29 UTC  CROP  P15 P15_c01.jpg scan_box=1028,1864,1246,1951 size=700x279
2026-12-02 12:31:29 UTC  CROP  P17 P17_c01.jpg scan_box=1460,1992,1649,2060 size=700x252
2026-12-02 12:31:29 UTC  CROP  P18 P18_c01.jpg scan_box=219,2166,345,2248 size=700x456
2026-12-02 12:31:30 UTC  CROP  P18 P18_c02.jpg scan_box=1034,2127,1659,2239 size=700x125
2026-12-02 12:31:30 UTC  CROP  P19 P19_c01.jpg scan_box=664,2211,981,2315 size=700x230
2026-12-02 12:31:30 UTC  CROP  P20 P20_c01.jpg scan_box=1306,1249,1662,1338 size=700x175 on=G03
2026-12-02 12:31:30 UTC  CROP  P20 P20_c02.jpg scan_box=1305,1335,1663,1510 size=700x342 on=G03
2026-12-02 12:31:30 UTC  CROP  P20 P20_c03.jpg scan_box=1316,1491,1663,1655 size=700x331 on=G03
2026-12-02 12:33:04 UTC  CROP  P20 P20_c04.jpg scan_box=1430,1493,1659,1562 size=700x211 on=G03
2026-12-02 12:33:04 UTC  CROP  X01 X01_c01.jpg scan_box=823,1229,1063,1314 size=700x248 on=G03
2026-12-02 12:33:04 UTC  CROP  P12 P12_c02.jpg scan_box=230,1387,324,1474 size=700x648 on=G03
2026-12-02 12:34:11 UTC  READINGS  places=16 letters=31 seen_sha256=86bd581a397e547c2758c6a496a5c6500237f385c2377ebc1f4f3714b7f1ee4e
2026-12-02 12:38:03 UTC  APPLY  places=16 changed=8 page_sha256=b9c4e2636c0057fb47aa664047177f98efae1ea1b60a6e8422ee3c9deaad550b answers_sha256=184f0db9130dd28e7f3f26085229146b6785559d7b434f79665c54295df9e2e0 unknown_commands=0
2026-12-02 12:38:03 UTC  DONE  all conditions hold
2026-12-02 13:20:33 UTC  APPLY  places=16 changed=8 page_sha256=b9c4e2636c0057fb47aa664047177f98efae1ea1b60a6e8422ee3c9deaad550b answers_sha256=d227805ccd1cab14ee68e62d09fad7737f7d41244b46bff9402bcb021bff0b3e unknown_commands=0
2026-12-02 13:20:33 UTC  DONE  all conditions hold
2026-12-02 13:21:36 UTC  DONE  all conditions hold
```
