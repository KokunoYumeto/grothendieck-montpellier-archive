# How the run worked: Q133_01_133_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_01_133_008

Page: cote 133, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 13:34:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:24:57 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=22
2026-12-02 13:26:52 UTC  CROP  P01 P01_c01.jpg scan_box=453,25,669,103 size=700x253
2026-12-02 13:26:52 UTC  CROP  P02 P02_c01.jpg scan_box=798,148,952,245 size=700x441
2026-12-02 13:26:52 UTC  CROP  P04 P04_c01.jpg scan_box=278,246,495,318 size=700x232
2026-12-02 13:26:52 UTC  CROP  P05 P05_c01.jpg scan_box=574,256,808,361 size=700x314
2026-12-02 13:26:53 UTC  CROP  P09 P09_c01.jpg scan_box=1257,901,1506,990 size=700x250
2026-12-02 13:26:53 UTC  CROP  P09 P09_c02.jpg scan_box=302,980,746,1046 size=700x104
2026-12-02 13:26:53 UTC  CROP  P09 P09_c03.jpg scan_box=838,970,1238,1054 size=700x147
2026-12-02 13:26:53 UTC  CROP  P10 P10_c01.jpg scan_box=892,1049,1020,1140 size=700x498
2026-12-02 13:26:53 UTC  CROP  P12 P12_c01.jpg scan_box=669,1238,822,1303 size=700x297
2026-12-02 13:26:53 UTC  CROP  P13 P13_c01.jpg scan_box=629,1278,1207,1345 size=700x81
2026-12-02 13:26:54 UTC  CROP  P14 P14_c01.jpg scan_box=355,1417,609,1489 size=700x198
2026-12-02 13:26:54 UTC  CROP  P15 P15_c01.jpg scan_box=563,1356,776,1422 size=700x217
2026-12-02 13:26:54 UTC  CROP  P17 P17_c01.jpg scan_box=1253,1481,1381,1584 size=700x563
2026-12-02 13:26:54 UTC  CROP  P18 P18_c01.jpg scan_box=760,1599,1039,1702 size=700x258
2026-12-02 13:26:54 UTC  CROP  P21 P21_c01.jpg scan_box=1031,2003,1235,2131 size=700x439
2026-12-02 13:28:39 UTC  READINGS  places=13 letters=26 seen_sha256=8b226e97932d62808f0173c7388ef46d977182ad19bd3c46e8150fe1333a8536
2026-12-02 13:30:23 UTC  CROP  X01 X01_c01.jpg scan_box=815,916,910,971 size=700x405 on=G04
2026-12-02 13:32:30 UTC  APPLY  places=13 changed=5 page_sha256=b71b74da862074aca3b66494bf555c05b67daa29b6889cadd62f4e8874183fe5 answers_sha256=7070c099fec112158bfe7e04970e22d82249b9ff2f88f10b3d22923e71ebd74d unknown_commands=0
2026-12-02 13:32:30 UTC  DONE  all conditions hold
2026-12-02 13:34:35 UTC  DONE  all conditions hold
```
