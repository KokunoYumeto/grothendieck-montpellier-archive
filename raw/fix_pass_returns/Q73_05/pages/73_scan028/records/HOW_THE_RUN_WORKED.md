# How the run worked: Q73_05_73_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_05_73_028

Page: cote 73, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 09:27:33 UTC.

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
| a letter | 4 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:59:59 UTC  PLACES  places=12 pictures=2 his=0 placed_by_map=14
2026-12-02 09:01:31 UTC  CROP  P01 P01_c01.jpg scan_box=380,54,667,150 size=700x234
2026-12-02 09:01:31 UTC  CROP  P01 P01_c02.jpg scan_box=922,82,1332,185 size=700x176
2026-12-02 09:01:31 UTC  CROP  P03 P03_c01.jpg scan_box=631,293,798,426 size=700x557
2026-12-02 09:01:31 UTC  CROP  P04 P04_c01.jpg scan_box=526,403,744,489 size=700x276
2026-12-02 09:01:32 UTC  CROP  P05 P05_c01.jpg scan_box=657,475,782,555 size=700x448
2026-12-02 09:01:32 UTC  CROP  P06 P06_c01.jpg scan_box=1303,479,1621,606 size=700x280
2026-12-02 09:01:32 UTC  CROP  P07 P07_c01.jpg scan_box=311,658,710,756 size=700x172
2026-12-02 09:01:32 UTC  CROP  P10 P10_c01.jpg scan_box=489,938,703,1034 size=700x314
2026-12-02 09:01:32 UTC  CROP  P10 P10_c02.jpg scan_box=697,941,1058,1092 size=700x293
2026-12-02 09:01:32 UTC  CROP  P10 P10_c03.jpg scan_box=1047,956,1409,1130 size=700x336
2026-12-02 09:01:32 UTC  CROP  P11 P11_c01.jpg scan_box=680,1080,922,1180 size=700x289
2026-12-02 09:01:33 UTC  CROP  P12 P12_c01.jpg scan_box=391,1171,533,1280 size=700x537
2026-12-02 09:01:33 UTC  CROP  P13 P13_c01.jpg scan_box=709,1187,995,1271 size=700x206
2026-12-02 09:01:33 UTC  CROP  P14 P14_c01.jpg scan_box=319,1293,439,1374 size=700x472
2026-12-02 09:03:23 UTC  READINGS  places=12 letters=23 seen_sha256=41644481631097d16ac183f6cbc6abf141b808dcb36ebbc16898d0219688ec6f
2026-12-02 09:04:43 UTC  CROP  P13 P13_c02.jpg scan_box=1183,1192,1519,1276 size=700x175
2026-12-02 09:05:42 UTC  APPLY  places=12 changed=7 page_sha256=14e44914bfd8b8e15c3bdc37805cbeb0117b6dbbf4f5c97617bf656b269b6cb4 answers_sha256=ca41362eb9550f55629c2b32df6bacc9c417d837fbda9dead2f17948b6bda4e4 unknown_commands=0
2026-12-02 09:05:42 UTC  DONE  all conditions hold
2026-12-02 09:27:33 UTC  DONE  all conditions hold
```
