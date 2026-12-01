# How the run worked: FIXA71_83_148

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA71_83_148

Page: cote 83, scan 148. Written by tools/done.py from out/progress.log, 2026-12-01 15:31:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 15:20:50 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=7
2026-12-01 15:21:11 UTC  CROP  P02 P02_c01.jpg scan_box=1299,582,1532,706 size=700x373
2026-12-01 15:21:12 UTC  CROP  P05 P05_c01.jpg scan_box=749,1146,940,1279 size=700x487
2026-12-01 15:21:14 UTC  CROP  P05 P05_c02.jpg scan_box=1122,1112,1633,1220 size=700x148
2026-12-01 15:21:15 UTC  CROP  P06 P06_c01.jpg scan_box=301,1292,668,1398 size=700x202
2026-12-01 15:21:15 UTC  CROP  P06 P06_c02.jpg scan_box=666,1281,985,1423 size=700x312
2026-12-01 15:21:16 UTC  CROP  P08 P08_c01.jpg scan_box=632,1432,984,1543 size=700x221
2026-12-01 15:21:17 UTC  CROP  P10 P10_c01.jpg scan_box=907,1513,1376,1653 size=700x209
2026-12-01 15:21:17 UTC  CROP  P11 P11_c01.jpg scan_box=458,1766,734,1881 size=700x292
2026-12-01 15:21:17 UTC  CROP  P11 P11_c02.jpg scan_box=749,1737,1053,1848 size=700x256
2026-12-01 15:21:18 UTC  CROP  P11 P11_c03.jpg scan_box=488,1848,797,1946 size=700x222
2026-12-01 15:21:20 UTC  CROP  P11 P11_c04.jpg scan_box=823,1823,1174,1914 size=700x181
2026-12-01 15:21:22 UTC  CROP  P11 P11_c05.jpg scan_box=480,1937,815,2049 size=700x234
2026-12-01 15:21:23 UTC  CROP  P11 P11_c06.jpg scan_box=858,1901,1187,2008 size=700x228
2026-12-01 15:21:24 UTC  CROP  P12 P12_c01.jpg scan_box=509,2107,988,2209 size=700x149
2026-12-01 15:21:46 UTC  READINGS  places=7 letters=11 seen_sha256=13758742899ec90d290423125b57c43b288e4e9be08e25766ccdba3310163bde
2026-12-01 15:22:11 UTC  CROP  P05 P05_c03.jpg scan_box=756,1226,850,1282 size=700x417 on=G02
2026-12-01 15:22:11 UTC  CROP  P11 P11_c07.jpg scan_box=858,1897,946,1996 size=622x700
2026-12-01 15:22:12 UTC  CROP  P11 P11_c08.jpg scan_box=771,1759,955,1837 size=700x297
2026-12-01 15:22:45 UTC  APPLY  places=7 changed=3 page_sha256=b047f56ad784e1ccec8bf42059ab8cc4f45a969b2d526248a29e47cbdc17a2ed answers_sha256=a7ed1b180762c61bcd9d8c6e3a4adf75f34c103135c3ed22fb3d6f2675362e73 unknown_commands=0
2026-12-01 15:22:47 UTC  DONE  all conditions hold
2026-12-01 15:31:40 UTC  DONE  all conditions hold
```
