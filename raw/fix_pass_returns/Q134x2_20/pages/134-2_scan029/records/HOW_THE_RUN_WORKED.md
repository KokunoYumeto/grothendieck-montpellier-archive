# How the run worked: Q134x2_20_134-2_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_20_134-2_029

Page: cote 134-2, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 14:19:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: P63 (none (page)).

## The log

```
2026-12-02 13:19:16 UTC  PLACES  places=12 pictures=8 his=0 placed_by_map=59
2026-12-02 13:20:49 UTC  CROP  P02 P02_c01.jpg scan_box=176,124,252,192 size=700x626
2026-12-02 13:20:49 UTC  CROP  P14 P14_c01.jpg scan_box=1096,547,1204,609 size=700x402
2026-12-02 13:20:49 UTC  CROP  P22 P22_c01.jpg scan_box=676,863,754,922 size=700x529
2026-12-02 13:20:49 UTC  CROP  P29 P29_c01.jpg scan_box=627,1136,776,1187 size=700x240
2026-12-02 13:20:49 UTC  CROP  P34 P34_c01.jpg scan_box=910,1269,1160,1356 size=700x244
2026-12-02 13:20:50 UTC  CROP  P35 P35_c01.jpg scan_box=969,1298,1161,1349 size=700x186
2026-12-02 13:20:50 UTC  CROP  P38 P38_c01.jpg scan_box=612,1447,747,1505 size=700x301
2026-12-02 13:20:50 UTC  CROP  P40 P40_c01.jpg scan_box=168,1589,260,1665 size=700x578
2026-12-02 13:20:50 UTC  CROP  P43 P43_c01.jpg scan_box=983,1627,1065,1704 size=700x657
2026-12-02 13:20:50 UTC  CROP  P58 P58_c01.jpg scan_box=1120,2191,1185,2248 size=700x614
2026-12-02 13:20:50 UTC  CROP  P61 P61_c01.jpg scan_box=23,1244,224,1506 size=537x700 on=G05
2026-12-02 13:20:51 UTC  CROP  P62 P62_c01.jpg scan_box=1276,1038,1560,1310 size=700x670 on=page.jpg
2026-12-02 13:21:46 UTC  READINGS  places=12 letters=12 seen_sha256=e610d25f3e8d5895964e27a251eaf65682fd7775dbb20dc064b0cdb962a86989
2026-12-02 13:23:21 UTC  CROP  P62 P62_c02.jpg scan_box=33,1259,219,1504 size=531x700 on=G05
2026-12-02 13:23:22 UTC  CROP  X01 X01_c01.jpg scan_box=479,1293,966,1357 size=700x92 on=G05
2026-12-02 13:26:00 UTC  APPLY  places=12 changed=8 page_sha256=d3c23addda4e26928390806b69fe158c9c9fb78a49376a72904d4155e1b5dd85 answers_sha256=abe7a502dc0074a2307b6ab3845d078165f5663e03ad8d790fbf9fac03994ace unknown_commands=0
2026-12-02 13:26:00 UTC  DONE  all conditions hold
2026-12-02 14:19:21 UTC  DONE  all conditions hold
```
