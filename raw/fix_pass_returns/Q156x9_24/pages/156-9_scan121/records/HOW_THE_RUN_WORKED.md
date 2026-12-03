# How the run worked: Q156x9_24_156-9_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_24_156-9_121

Page: cote 156-9, scan 121. Written by tools/done.py from out/progress.log, 2026-12-03 15:03:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:58:47 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=24
2026-12-03 14:59:39 UTC  CROP  P02 P02_c01.jpg scan_box=631,221,855,303 size=700x256
2026-12-03 14:59:39 UTC  CROP  P05 P05_c01.jpg scan_box=751,444,1000,526 size=700x231
2026-12-03 14:59:39 UTC  CROP  P06 P06_c01.jpg scan_box=848,535,941,664 size=505x700
2026-12-03 14:59:39 UTC  CROP  P08 P08_c01.jpg scan_box=246,970,548,1062 size=700x213
2026-12-03 14:59:39 UTC  CROP  P11 P11_c01.jpg scan_box=1038,1332,1264,1442 size=700x341
2026-12-03 14:59:40 UTC  CROP  P15 P15_c01.jpg scan_box=663,1565,990,1666 size=700x216
2026-12-03 14:59:40 UTC  CROP  P17 P17_c01.jpg scan_box=303,1757,643,1887 size=700x268
2026-12-03 14:59:40 UTC  CROP  P17 P17_c02.jpg scan_box=1050,1731,1292,1880 size=700x431
2026-12-03 14:59:40 UTC  CROP  P19 P19_c01.jpg scan_box=545,1950,783,2046 size=700x282
2026-12-03 14:59:41 UTC  CROP  P20 P20_c01.jpg scan_box=277,2063,380,2135 size=700x489
2026-12-03 14:59:41 UTC  CROP  P21 P21_c01.jpg scan_box=743,2071,1028,2195 size=700x305
2026-12-03 14:59:41 UTC  CROP  P23 P23_c01.jpg scan_box=634,2190,891,2272 size=700x223
2026-12-03 15:00:53 UTC  READINGS  places=11 letters=21 seen_sha256=a46473165454d613afc0544c8760cca8f14d55ddde149c4e3a65cce64c2f8381
2026-12-03 15:02:09 UTC  CROP  P21 P21_c02.jpg scan_box=921,2074,1030,2146 size=700x462
2026-12-03 15:03:29 UTC  APPLY  places=11 changed=6 page_sha256=563b4d15a9c0a7bb763cebe0334c14f0973162d7607cbd12a01fcdbb5c0bea92 answers_sha256=02fadecde97e663f5d7aba3cedeadfdc10d268083988728b30c6a082a2b257ce unknown_commands=0
2026-12-03 15:03:29 UTC  DONE  all conditions hold
```
