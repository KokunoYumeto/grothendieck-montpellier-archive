# How the run worked: Q57_05_57_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_05_57_047

Page: cote 57, scan 47. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:14:07 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=21
2026-12-03 15:15:04 UTC  CROP  P02 P02_c01.jpg scan_box=747,78,862,178 size=700x609
2026-12-03 15:15:05 UTC  CROP  P02 P02_c02.jpg scan_box=934,76,1047,180 size=700x644
2026-12-03 15:15:06 UTC  CROP  P03 P03_c01.jpg scan_box=1253,106,1393,175 size=700x345
2026-12-03 15:15:06 UTC  CROP  P04 P04_c01.jpg scan_box=1038,282,1160,372 size=700x516
2026-12-03 15:15:07 UTC  CROP  P05 P05_c01.jpg scan_box=694,373,818,441 size=700x384
2026-12-03 15:15:07 UTC  CROP  P07 P07_c01.jpg scan_box=304,764,494,869 size=700x387
2026-12-03 15:15:08 UTC  CROP  P10 P10_c01.jpg scan_box=1311,956,1654,1083 size=700x259
2026-12-03 15:15:08 UTC  CROP  P12 P12_c01.jpg scan_box=312,1122,694,1213 size=700x167
2026-12-03 15:15:09 UTC  CROP  P13 P13_c01.jpg scan_box=1032,1123,1259,1194 size=700x219
2026-12-03 15:15:09 UTC  CROP  P16 P16_c01.jpg scan_box=974,1394,1206,1478 size=700x253
2026-12-03 15:15:10 UTC  CROP  P17 P17_c01.jpg scan_box=1373,1394,1497,1477 size=700x469
2026-12-03 15:15:11 UTC  CROP  P18 P18_c01.jpg scan_box=513,1473,632,1562 size=700x524
2026-12-03 15:15:11 UTC  CROP  P21 P21_c01.jpg scan_box=879,1891,1204,1988 size=700x209
2026-12-03 15:16:09 UTC  READINGS  places=12 letters=23 seen_sha256=dd17d638511da12f988d747d40a607020fca69d4bc104f2b386beb7f7f35a2f9
2026-12-03 15:17:25 UTC  CROP  P07 P07_c02.jpg scan_box=1364,664,1469,742 size=700x520
2026-12-03 15:18:18 UTC  APPLY  places=12 changed=8 page_sha256=803104fa04753716ded36d23bae42f304844c6142841d855a74f3ebbde97b736 answers_sha256=80fa6f6207cfc75ce08c616312243886af537ef18b7d5694f8091357c8ed7c5d unknown_commands=0
2026-12-03 15:18:18 UTC  DONE  all conditions hold
2026-12-03 15:26:23 UTC  DONE  all conditions hold
```
