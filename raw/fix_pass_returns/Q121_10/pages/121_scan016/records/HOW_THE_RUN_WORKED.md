# How the run worked: Q121_10_121_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_10_121_016

Page: cote 121, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:25:29 UTC  PLACES  places=10 pictures=7 his=0 placed_by_map=15
2026-12-02 09:27:00 UTC  CROP  P01 P01_c01.jpg scan_box=1336,39,1501,126 size=700x369
2026-12-02 09:27:00 UTC  CROP  P06 P06_c01.jpg scan_box=519,404,867,486 size=700x165
2026-12-02 09:27:00 UTC  CROP  P07 P07_c01.jpg scan_box=648,809,1298,938 size=700x139
2026-12-02 09:27:00 UTC  CROP  P08 P08_c01.jpg scan_box=838,1047,1505,1183 size=700x143
2026-12-02 09:27:01 UTC  CROP  P10 P10_c01.jpg scan_box=472,1406,721,1504 size=700x276
2026-12-02 09:27:01 UTC  CROP  P12 P12_c01.jpg scan_box=735,1511,1184,1591 size=700x125
2026-12-02 09:27:01 UTC  CROP  P13 P13_c01.jpg scan_box=702,1677,840,1797 size=700x609
2026-12-02 09:27:01 UTC  CROP  P14 P14_c01.jpg scan_box=904,1983,1096,2088 size=700x383
2026-12-02 09:27:01 UTC  CROP  P15 P15_c01.jpg scan_box=1455,1979,1600,2093 size=700x550
2026-12-02 09:27:01 UTC  CROP  P16 P16_c01.jpg scan_box=19,717,323,1121 size=527x700 on=page.jpg
2026-12-02 09:28:04 UTC  READINGS  places=10 letters=20 seen_sha256=4cfe1e24cc07f6ba86926e5352502da2d6883292472f3464840e74ed35ae3556
2026-12-02 09:29:48 UTC  CROP  P07 P07_c02.jpg scan_box=233,553,758,693 size=700x187
2026-12-02 09:29:48 UTC  CROP  X01 X01_c01.jpg scan_box=252,1091,446,1202 size=700x401 on=G03
2026-12-02 09:31:14 UTC  APPLY  places=10 changed=6 page_sha256=d68565fb89e8eef078a00399e9e50ac74fd4b67291ff70abfc0f8059e872d6fd answers_sha256=8ef150c3009e17d27cca006859a91e27bd955d8f07a7c7ab3963c2d315eb104e unknown_commands=0
2026-12-02 09:31:14 UTC  DONE  all conditions hold
2026-12-02 09:39:29 UTC  APPLY  places=10 changed=6 page_sha256=d68565fb89e8eef078a00399e9e50ac74fd4b67291ff70abfc0f8059e872d6fd answers_sha256=204f32d0ac83103f00692fa3a5985691b0fed9dbc6199aa108ecec2c59caa932 unknown_commands=0
2026-12-02 09:39:29 UTC  DONE  all conditions hold
2026-12-02 09:49:08 UTC  DONE  all conditions hold
```
