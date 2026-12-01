# How the run worked: N34_19_34_201

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_19_34_201

Page: cote 34, scan 201. Written by tools/done.py from out/progress.log, 2026-12-01 18:26:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:51:18 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=10
2026-12-01 17:52:04 UTC  CROP  P01 P01_c01.jpg scan_box=248,264,494,416 size=700x433
2026-12-01 17:52:04 UTC  CROP  P01 P01_c02.jpg scan_box=603,347,860,424 size=700x210
2026-12-01 17:52:04 UTC  CROP  P02 P02_c01.jpg scan_box=272,468,677,550 size=700x142
2026-12-01 17:52:05 UTC  CROP  P02 P02_c02.jpg scan_box=702,467,1221,547 size=700x108
2026-12-01 17:52:05 UTC  CROP  P02 P02_c03.jpg scan_box=1357,457,1710,562 size=700x208
2026-12-01 17:52:05 UTC  CROP  P07 P07_c01.jpg scan_box=524,761,768,818 size=700x164
2026-12-01 17:52:06 UTC  CROP  P10 P10_c01.jpg scan_box=373,942,667,1016 size=700x176
2026-12-01 17:52:06 UTC  CROP  P11 P11_c01.jpg scan_box=814,936,926,1008 size=700x450
2026-12-01 17:52:06 UTC  CROP  P19 P19_c01.jpg scan_box=1092,1668,1542,1738 size=700x109
2026-12-01 17:52:07 UTC  CROP  P19 P19_c02.jpg scan_box=1282,1632,1362,1727 size=589x700
2026-12-01 17:52:07 UTC  CROP  P23 P23_c01.jpg scan_box=334,1922,547,1998 size=700x250
2026-12-01 17:52:07 UTC  CROP  P25 P25_c01.jpg scan_box=1164,1966,1402,2044 size=700x229
2026-12-01 17:52:07 UTC  CROP  P25 P25_c02.jpg scan_box=1501,1960,1715,2054 size=700x307
2026-12-01 17:52:08 UTC  CROP  P27 P27_c01.jpg scan_box=35,642,453,950 size=700x516 on=page.jpg
2026-12-01 17:53:08 UTC  READINGS  places=9 letters=18 seen_sha256=a2b7e9aa366e9faba3cd7e83d7411b1254137be785eddeac863bade17838ed3e
2026-12-01 17:54:52 UTC  APPLY  places=9 changed=4 page_sha256=ce3a11d5c9078c2f0adc83c0b868e0fd5481c995026ea83866d9d845fb60211d answers_sha256=35ac2c6c90c7a0c2df8aaf7f46eca5e79e751f4808599a8e36ff79ab472c8911 unknown_commands=0
2026-12-01 17:54:52 UTC  DONE  all conditions hold
2026-12-01 18:26:45 UTC  DONE  all conditions hold
```
