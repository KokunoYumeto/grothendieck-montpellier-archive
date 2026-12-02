# How the run worked: Q156x4s_07_156-4_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_07_156-4_067

Page: cote 156-4, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 16:27:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:03:44 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=10
2026-12-02 16:05:15 UTC  CROP  P01 P01_c01.jpg scan_box=432,101,877,216 size=700x181 on=G01
2026-12-02 16:05:15 UTC  CROP  P03 P03_c01.jpg scan_box=431,196,883,309 size=700x175 on=G01
2026-12-02 16:05:15 UTC  CROP  P05 P05_c01.jpg scan_box=1013,391,1222,479 size=700x295
2026-12-02 16:05:15 UTC  CROP  P06 P06_c01.jpg scan_box=1285,481,1623,618 size=700x284
2026-12-02 16:05:16 UTC  CROP  P07 P07_c01.jpg scan_box=931,667,1193,772 size=700x281
2026-12-02 16:05:16 UTC  CROP  P07 P07_c02.jpg scan_box=497,878,945,1087 size=700x327 on=G03
2026-12-02 16:05:16 UTC  CROP  P08 P08_c01.jpg scan_box=303,1229,740,1327 size=700x157
2026-12-02 16:05:16 UTC  CROP  P09 P09_c01.jpg scan_box=1022,1287,1394,1428 size=700x265
2026-12-02 16:05:16 UTC  CROP  P10 P10_c01.jpg scan_box=717,1441,1100,1557 size=700x212
2026-12-02 16:05:17 UTC  CROP  P10 P10_c02.jpg scan_box=1378,1519,1662,1611 size=700x227
2026-12-02 16:05:17 UTC  CROP  P12 P12_c01.jpg scan_box=907,1802,1053,1918 size=700x556
2026-12-02 16:05:17 UTC  CROP  P13 P13_c01.jpg scan_box=299,2113,582,2195 size=700x203
2026-12-02 16:05:17 UTC  CROP  X01 X01_c01.jpg scan_box=648,2216,1003,2342 size=700x248 on=G05
2026-12-02 16:05:17 UTC  CROP  X01 X01_c02.jpg scan_box=1007,2241,1326,2342 size=700x222 on=G05
2026-12-02 16:23:27 UTC  READINGS  places=10 letters=10 seen_sha256=2961733eda0a6652a4b80b42c1271127bfd2e7203ca2bd08589073a4a0336f49
2026-12-02 16:24:02 UTC  CROP  P01 P01_c02.jpg scan_box=1485,90,1654,262 size=688x700 on=G01
2026-12-02 16:27:31 UTC  APPLY  places=10 changed=7 page_sha256=80bebb73f75e8eb52da71e9c217d0a33ef1fe976b27ff5acb13c85472dd3004e answers_sha256=f5054a93f1ecbe032ad3d6de3801506c05e3bf2f71f1eec1a2d710953e8ee829 unknown_commands=3
2026-12-02 16:27:31 UTC  DONE  all conditions hold
2026-12-02 16:27:32 UTC  DONE  all conditions hold
```
