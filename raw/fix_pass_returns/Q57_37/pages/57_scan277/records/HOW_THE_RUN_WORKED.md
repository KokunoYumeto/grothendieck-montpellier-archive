# How the run worked: Q57_37_57_277

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_37_57_277

Page: cote 57, scan 277. Written by tools/done.py from out/progress.log, 2026-12-03 14:24:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |
| kept, without a close-up | 3 |

Changed without a close-up: X01 (none (G01 x0.95)).

## The log

```
2026-12-03 14:20:36 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=24
2026-12-03 14:21:25 UTC  CROP  P03 P03_c01.jpg scan_box=975,58,1132,156 size=700x437
2026-12-03 14:21:25 UTC  CROP  P04 P04_c01.jpg scan_box=1253,85,1433,164 size=700x307
2026-12-03 14:21:26 UTC  CROP  P07 P07_c01.jpg scan_box=1345,168,1464,229 size=700x359
2026-12-03 14:21:26 UTC  CROP  P11 P11_c01.jpg scan_box=466,510,572,605 size=700x627
2026-12-03 14:21:27 UTC  CROP  P16 P16_c01.jpg scan_box=964,757,1182,828 size=700x228
2026-12-03 14:21:27 UTC  CROP  P16 P16_c02.jpg scan_box=1166,753,1577,826 size=700x124
2026-12-03 14:21:28 UTC  CROP  P19 P19_c01.jpg scan_box=1544,1083,1649,1152 size=700x460
2026-12-03 14:21:28 UTC  CROP  P19 P19_c02.jpg scan_box=389,1136,753,1211 size=700x144
2026-12-03 14:21:29 UTC  CROP  P21 P21_c01.jpg scan_box=1058,1284,1255,1348 size=700x227
2026-12-03 14:21:29 UTC  CROP  P24 P24_c01.jpg scan_box=835,1461,973,1539 size=700x396
2026-12-03 14:21:29 UTC  CROP  P26 P26_c01.jpg scan_box=21,656,226,826 size=700x580
2026-12-03 14:21:30 UTC  CROP  P26 P26_c02.jpg scan_box=17,790,198,947 size=700x607
2026-12-03 14:22:05 UTC  CROP  P16 P16_c03.jpg scan_box=1130,755,1339,823 size=700x228
2026-12-03 14:22:05 UTC  CROP  P26 P26_c03.jpg scan_box=123,617,226,733 size=622x700
2026-12-03 14:22:49 UTC  READINGS  places=12 letters=24 seen_sha256=003df35488b1dcc32694952425d41ff9da94fe36cd562000d829ebded0b9031a
2026-12-03 14:23:54 UTC  CROP  X02 X02_c01.jpg scan_box=591,224,929,321 size=700x201 on=G01
2026-12-03 14:24:49 UTC  APPLY  places=12 changed=5 page_sha256=ab2419b2359d9702451bf5f22b8aa74d8786f9740b8dbf7b10a268c70324b496 answers_sha256=fcc7d97601dda80e9463c04bb47e9bc6fbda5048f56f6b94eb62d7e66f37658b unknown_commands=0
2026-12-03 14:24:49 UTC  DONE  all conditions hold
```
