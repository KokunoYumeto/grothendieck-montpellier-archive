# How the run worked: Q23_16_23_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_16_23_016

Page: cote 23, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 12:02:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: P04 (none (G02 x0.82)).

## The log

```
2026-12-02 11:46:01 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=17
2026-12-02 11:48:18 UTC  CROP  P02 P02_c01.jpg scan_box=501,374,724,457 size=700x261
2026-12-02 11:48:18 UTC  CROP  P03 P03_c01.jpg scan_box=471,455,697,575 size=700x372
2026-12-02 11:48:18 UTC  CROP  P03 P03_c02.jpg scan_box=1305,472,1442,578 size=700x542
2026-12-02 11:48:19 UTC  CROP  P05 P05_c01.jpg scan_box=1017,913,1339,1021 size=700x235
2026-12-02 11:48:19 UTC  CROP  P06 P06_c01.jpg scan_box=1092,1057,1304,1146 size=700x294
2026-12-02 11:48:19 UTC  CROP  P08 P08_c01.jpg scan_box=1040,1295,1213,1367 size=700x291
2026-12-02 11:48:19 UTC  CROP  P09 P09_c01.jpg scan_box=1114,1273,1274,1359 size=700x376
2026-12-02 11:48:19 UTC  CROP  P10 P10_c01.jpg scan_box=1398,1389,1541,1473 size=700x411
2026-12-02 11:48:19 UTC  CROP  P11 P11_c01.jpg scan_box=612,1469,934,1576 size=700x233
2026-12-02 11:48:20 UTC  CROP  P12 P12_c01.jpg scan_box=692,1507,981,1580 size=700x177
2026-12-02 11:48:20 UTC  CROP  P13 P13_c01.jpg scan_box=1077,1511,1539,1588 size=700x117
2026-12-02 11:48:20 UTC  CROP  P15 P15_c01.jpg scan_box=700,1615,1100,1677 size=700x108
2026-12-02 11:51:24 UTC  READINGS  places=13 letters=25 seen_sha256=28a254aac2bd6b18d1e5e8b3d450883f567454518cf3761965df5338f4b21544
2026-12-02 11:55:36 UTC  CROP  P03 P03_c03.jpg scan_box=865,464,951,548 size=700x684
2026-12-02 11:55:36 UTC  CROP  P03 P03_c04.jpg scan_box=953,639,1035,729 size=638x700
2026-12-02 11:58:48 UTC  APPLY  places=13 changed=8 page_sha256=df29f2f9025674c4d0d0f7c50a2aa131b035ef69523680276902ac053c10dfce answers_sha256=dfb006e8b1ae7e7cc18b9882eed4b0f9f6ff9cdbf74931c020c3c44a1d7a21f5 unknown_commands=0
2026-12-02 11:58:48 UTC  DONE  all conditions hold
2026-12-02 12:02:19 UTC  DONE  all conditions hold
```
