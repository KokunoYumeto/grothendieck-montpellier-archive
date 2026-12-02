# How the run worked: Q117_02_117_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q117_02_117_005

Page: cote 117, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:28:36 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=12
2026-12-02 12:29:55 UTC  CROP  P01 P01_c01.jpg scan_box=234,42,337,172 size=555x700
2026-12-02 12:29:55 UTC  CROP  P02 P02_c01.jpg scan_box=1070,99,1216,185 size=700x412
2026-12-02 12:29:55 UTC  CROP  P03 P03_c01.jpg scan_box=1424,189,1538,295 size=700x651
2026-12-02 12:29:56 UTC  CROP  P04 P04_c01.jpg scan_box=197,430,351,595 size=653x700
2026-12-02 12:29:56 UTC  CROP  P06 P06_c01.jpg scan_box=914,562,1086,663 size=700x411
2026-12-02 12:29:56 UTC  CROP  P07 P07_c01.jpg scan_box=720,686,890,808 size=700x502
2026-12-02 12:29:56 UTC  CROP  P07 P07_c02.jpg scan_box=1187,674,1379,795 size=700x441
2026-12-02 12:29:56 UTC  CROP  P09 P09_c01.jpg scan_box=311,966,563,1114 size=700x411 on=page.jpg
2026-12-02 12:29:57 UTC  CROP  P10 P10_c01.jpg scan_box=855,980,1165,1074 size=700x212
2026-12-02 12:29:57 UTC  CROP  P11 P11_c01.jpg scan_box=771,1112,918,1187 size=700x357
2026-12-02 12:29:57 UTC  CROP  P12 P12_c01.jpg scan_box=1390,1069,1625,1166 size=700x289
2026-12-02 12:29:57 UTC  CROP  P16 P16_c01.jpg scan_box=7,926,487,1593 size=504x700 on=page.jpg
2026-12-02 12:29:57 UTC  CROP  P16 P16_c02.jpg scan_box=15,1221,384,1561 size=700x645 on=page.jpg
2026-12-02 12:32:03 UTC  READINGS  places=11 letters=20 seen_sha256=879241b6a59e6f9758a124f673f8b9e2e7f690d93830c9b06a36ae3ff96eb915
2026-12-02 12:34:41 UTC  CROP  P06 P06_c02.jpg scan_box=1077,581,1366,676 size=700x230
2026-12-02 12:34:42 UTC  CROP  X01 X01_c01.jpg scan_box=1238,2096,1638,2256 size=700x280 on=page.jpg
2026-12-02 12:37:37 UTC  APPLY  places=11 changed=8 page_sha256=cd2f44b7b8b0e19a3341892de86a618947aa5d520fc2df160a568413fa69eb2e answers_sha256=86152640529f4b9c68b926218fa1599d65db34d738f0b854b321e43a13106f81 unknown_commands=0
2026-12-02 12:37:38 UTC  DONE  all conditions hold
2026-12-02 12:51:34 UTC  DONE  all conditions hold
```
