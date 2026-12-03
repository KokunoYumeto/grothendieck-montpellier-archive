# How the run worked: Q46_03_46_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_03_46_063

Page: cote 46, scan 63. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:15:52 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=20
2026-12-03 15:17:14 UTC  CROP  P02 P02_c01.jpg scan_box=348,509,759,601 size=700x157
2026-12-03 15:17:14 UTC  CROP  P03 P03_c01.jpg scan_box=551,622,698,751 size=700x614
2026-12-03 15:17:14 UTC  CROP  P04 P04_c01.jpg scan_box=920,723,1088,795 size=700x300
2026-12-03 15:17:15 UTC  CROP  P05 P05_c01.jpg scan_box=1499,846,1733,1028 size=700x544
2026-12-03 15:17:15 UTC  CROP  P05 P05_c02.jpg scan_box=546,841,786,945 size=700x303
2026-12-03 15:17:15 UTC  CROP  P06 P06_c01.jpg scan_box=899,1048,1045,1140 size=700x441
2026-12-03 15:17:15 UTC  CROP  P07 P07_c01.jpg scan_box=1231,1051,1467,1137 size=700x255
2026-12-03 15:17:15 UTC  CROP  P08 P08_c01.jpg scan_box=778,1168,1010,1262 size=700x284
2026-12-03 15:17:16 UTC  CROP  P10 P10_c01.jpg scan_box=1563,1456,1685,1525 size=700x396
2026-12-03 15:17:16 UTC  CROP  P12 P12_c01.jpg scan_box=742,1630,1297,1722 size=700x116
2026-12-03 15:17:16 UTC  CROP  P15 P15_c01.jpg scan_box=547,1851,691,1924 size=700x355
2026-12-03 15:17:16 UTC  CROP  P16 P16_c01.jpg scan_box=593,1925,970,2000 size=700x139
2026-12-03 15:17:16 UTC  CROP  P17 P17_c01.jpg scan_box=1041,1926,1185,2001 size=700x365
2026-12-03 15:17:17 UTC  CROP  P18 P18_c01.jpg scan_box=323,2017,540,2084 size=700x216
2026-12-03 15:17:17 UTC  CROP  P19 P19_c01.jpg scan_box=685,2005,855,2082 size=700x317
2026-12-03 15:19:13 UTC  READINGS  places=14 letters=24 seen_sha256=3e5b825620f00375a48c00c412a296aaee62b732c63485913f3395e529681142
2026-12-03 15:20:21 UTC  CROP  P03 P03_c02.jpg scan_box=974,626,1206,755 size=700x389
2026-12-03 15:20:22 UTC  CROP  P12 P12_c02.jpg scan_box=1147,1630,1482,1717 size=700x182
2026-12-03 15:20:22 UTC  CROP  X01 X01_c01.jpg scan_box=302,1360,498,1435 size=700x268 on=G03
2026-12-03 15:22:41 UTC  APPLY  places=14 changed=10 page_sha256=1760f74c3625bfa4484547228d9bc128aeb251085d799525692e4c3f39e02f1f answers_sha256=d6dc359467c87d7ed9d298b3f00a490ccd9bae86b8acc6c8f483397668173e7f unknown_commands=0
2026-12-03 15:22:41 UTC  DONE  all conditions hold
```
