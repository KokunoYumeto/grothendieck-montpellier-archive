# How the run worked: Q76_10_76_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_10_76_058

Page: cote 76, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:23:38 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=30
2026-12-02 09:25:41 UTC  CROP  P04 P04_c01.jpg scan_box=955,253,1038,327 size=700x624
2026-12-02 09:25:41 UTC  CROP  P05 P05_c01.jpg scan_box=1324,237,1412,326 size=692x700
2026-12-02 09:25:41 UTC  CROP  P07 P07_c01.jpg scan_box=692,523,1039,630 size=700x216
2026-12-02 09:25:41 UTC  CROP  P09 P09_c01.jpg scan_box=611,632,803,709 size=700x281
2026-12-02 09:25:41 UTC  CROP  P10 P10_c01.jpg scan_box=1131,634,1351,711 size=700x245
2026-12-02 09:25:42 UTC  CROP  P15 P15_c01.jpg scan_box=1153,894,1618,984 size=700x135
2026-12-02 09:25:42 UTC  CROP  P15 P15_c02.jpg scan_box=247,978,744,1250 size=700x383
2026-12-02 09:25:42 UTC  CROP  P15 P15_c03.jpg scan_box=1280,1164,1610,1253 size=700x189
2026-12-02 09:25:42 UTC  CROP  P15 P15_c04.jpg scan_box=1253,1240,1661,1377 size=700x235
2026-12-02 09:25:42 UTC  CROP  P16 P16_c01.jpg scan_box=581,1284,782,1363 size=700x275
2026-12-02 09:25:42 UTC  CROP  P17 P17_c01.jpg scan_box=1345,1307,1607,1377 size=700x187 on=G04
2026-12-02 09:25:43 UTC  CROP  P20 P20_c01.jpg scan_box=618,1478,949,1577 size=700x209
2026-12-02 09:25:43 UTC  CROP  P22 P22_c01.jpg scan_box=1432,1479,1559,1577 size=700x540
2026-12-02 09:25:43 UTC  CROP  P24 P24_c01.jpg scan_box=634,1879,724,1956 size=700x599
2026-12-02 09:25:43 UTC  CROP  P26 P26_c01.jpg scan_box=1081,2076,1151,2145 size=700x690
2026-12-02 09:25:43 UTC  CROP  P27 P27_c01.jpg scan_box=1236,2080,1459,2156 size=700x239
2026-12-02 09:25:43 UTC  CROP  P28 P28_c01.jpg scan_box=1454,2081,1665,2164 size=700x275
2026-12-02 09:25:44 UTC  CROP  P29 P29_c01.jpg scan_box=469,2152,745,2228 size=700x193
2026-12-02 09:25:44 UTC  CROP  P30 P30_c01.jpg scan_box=808,2255,1098,2337 size=700x198
2026-12-02 09:25:44 UTC  CROP  P30 P30_c02.jpg scan_box=1219,2242,1589,2337 size=700x180
2026-12-02 09:27:56 UTC  READINGS  places=19 letters=38 seen_sha256=7f4fc9b22f6b54f1d13ad0114d3284eff3b7d9796d9c5f2a182fabf593170379
2026-12-02 09:30:42 UTC  APPLY  places=19 changed=6 page_sha256=411cf75a2431fc90753fd65e2f1bdd0b84e1f9a76991305fdafc870f3d6622c8 answers_sha256=ddbdc6fd0bcfd752c154e296c4995b70d602bb6a2eb2f3c501464c3cb488f2e0 unknown_commands=0
2026-12-02 09:30:42 UTC  DONE  all conditions hold
2026-12-02 09:53:43 UTC  DONE  all conditions hold
```
