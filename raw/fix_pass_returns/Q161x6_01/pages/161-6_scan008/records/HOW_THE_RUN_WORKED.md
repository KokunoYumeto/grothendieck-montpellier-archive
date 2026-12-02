# How the run worked: Q161x6_01_161-6_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_01_161-6_008

Page: cote 161-6, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: X02 (none (G01 x1.00)).

## The log

```
2026-12-02 09:28:44 UTC  PLACES  places=26 pictures=9 his=0 placed_by_map=52
2026-12-02 09:30:23 UTC  CROP  P02 P02_c01.jpg scan_box=309,22,464,104 size=700x370
2026-12-02 09:30:23 UTC  CROP  P05 P05_c01.jpg scan_box=1396,88,1574,159 size=700x279
2026-12-02 09:30:23 UTC  CROP  P06 P06_c01.jpg scan_box=362,136,562,246 size=700x385
2026-12-02 09:30:23 UTC  CROP  P07 P07_c01.jpg scan_box=1261,146,1456,235 size=700x319
2026-12-02 09:30:24 UTC  CROP  P10 P10_c01.jpg scan_box=659,307,1041,378 size=700x130
2026-12-02 09:30:24 UTC  CROP  P13 P13_c01.jpg scan_box=434,445,511,507 size=700x564
2026-12-02 09:30:24 UTC  CROP  P14 P14_c01.jpg scan_box=588,586,736,641 size=700x260
2026-12-02 09:30:24 UTC  CROP  P17 P17_c01.jpg scan_box=1185,723,1356,799 size=700x311
2026-12-02 09:30:24 UTC  CROP  P19 P19_c01.jpg scan_box=575,858,757,920 size=700x238
2026-12-02 09:30:24 UTC  CROP  P19 P19_c02.jpg scan_box=378,955,952,1021 size=700x80
2026-12-02 09:30:25 UTC  CROP  P20 P20_c01.jpg scan_box=1154,1040,1471,1118 size=700x172 on=G05
2026-12-02 09:30:25 UTC  CROP  P21 P21_c01.jpg scan_box=1439,1053,1687,1124 size=700x200
2026-12-02 09:30:25 UTC  CROP  P21 P21_c02.jpg scan_box=532,1120,1183,1194 size=700x80
2026-12-02 09:30:25 UTC  CROP  P22 P22_c01.jpg scan_box=420,1321,705,1420 size=700x243
2026-12-02 09:30:25 UTC  CROP  P22 P22_c02.jpg scan_box=710,1321,1022,1423 size=700x229
2026-12-02 09:30:25 UTC  CROP  P24 P24_c01.jpg scan_box=1301,1479,1546,1528 size=700x140
2026-12-02 09:30:26 UTC  CROP  P35 P35_c01.jpg scan_box=419,1752,512,1802 size=700x376
2026-12-02 09:30:26 UTC  CROP  P37 P37_c01.jpg scan_box=958,1756,1042,1802 size=700x383
2026-12-02 09:30:26 UTC  CROP  P39 P39_c01.jpg scan_box=1439,1740,1705,1800 size=700x158
2026-12-02 09:30:26 UTC  CROP  P41 P41_c01.jpg scan_box=583,1798,763,1872 size=700x288
2026-12-02 09:30:26 UTC  CROP  P42 P42_c01.jpg scan_box=409,1889,579,1949 size=700x247
2026-12-02 09:30:26 UTC  CROP  P43 P43_c01.jpg scan_box=987,1898,1107,1953 size=700x321
2026-12-02 09:30:26 UTC  CROP  P49 P49_c01.jpg scan_box=467,2094,727,2149 size=700x148
2026-12-02 09:30:27 UTC  CROP  P52 P52_c01.jpg scan_box=1082,2082,1439,2150 size=700x133
2026-12-02 09:30:27 UTC  CROP  P53 P53_c01.jpg scan_box=27,683,302,904 size=700x563
2026-12-02 09:30:27 UTC  CROP  P54 P54_c01.jpg scan_box=20,917,307,1177 size=700x634
2026-12-02 09:30:27 UTC  CROP  P54 P54_c02.jpg scan_box=19,1148,324,1413 size=700x608
2026-12-02 09:30:27 UTC  CROP  P55 P55_c01.jpg scan_box=19,1319,327,1645 size=661x700
2026-12-02 09:30:27 UTC  CROP  P55 P55_c02.jpg scan_box=19,1598,325,1918 size=669x700
2026-12-02 09:32:09 UTC  CROP  P19 P19_c03.jpg scan_box=379,911,558,967 size=700x219
2026-12-02 09:32:09 UTC  CROP  P14 P14_c02.jpg scan_box=1251,584,1680,647 size=700x103
2026-12-02 09:34:04 UTC  READINGS  places=26 letters=51 seen_sha256=385a4d5fd400af02d364b3b6b82da22e8a1260fb63d66370dd15785be77cdca6
2026-12-02 09:39:02 UTC  CROP  X01 X01_c01.jpg scan_box=793,386,856,437 size=700x567 on=G02
2026-12-02 09:41:38 UTC  APPLY  places=26 changed=11 page_sha256=c2a72153a1a73022ae42482bffe79fbc39d73825d51625a282cd8d3ed1dfce3e answers_sha256=82b64cc460de4a92d0ed84be2c080b6169bcc9d4bec5297bbf8195af85a34454 unknown_commands=0
2026-12-02 09:41:38 UTC  DONE  all conditions hold
2026-12-02 09:46:45 UTC  APPLY  places=26 changed=11 page_sha256=c2a72153a1a73022ae42482bffe79fbc39d73825d51625a282cd8d3ed1dfce3e answers_sha256=07c0d2b578036790b47a7ce115cc9d446a221a46bf43281e65fade0acc93869d unknown_commands=0
2026-12-02 09:46:45 UTC  DONE  all conditions hold
2026-12-02 09:48:01 UTC  DONE  all conditions hold
```
