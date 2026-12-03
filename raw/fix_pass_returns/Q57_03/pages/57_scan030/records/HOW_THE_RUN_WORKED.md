# How the run worked: Q57_03_57_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_03_57_030

Page: cote 57, scan 30. Written by tools/done.py from out/progress.log, 2026-12-03 14:11:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:05:30 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=29
2026-12-03 14:06:56 UTC  CROP  P01 P01_c01.jpg scan_box=227,138,498,219 size=700x209
2026-12-03 14:06:56 UTC  CROP  P02 P02_c01.jpg scan_box=795,303,1171,376 size=700x136
2026-12-03 14:06:56 UTC  CROP  P03 P03_c01.jpg scan_box=1386,302,1638,377 size=700x208
2026-12-03 14:06:56 UTC  CROP  P05 P05_c01.jpg scan_box=767,377,974,456 size=700x267
2026-12-03 14:06:57 UTC  CROP  P06 P06_c01.jpg scan_box=344,462,458,541 size=700x485
2026-12-03 14:06:57 UTC  CROP  P07 P07_c01.jpg scan_box=243,557,835,667 size=700x130
2026-12-03 14:06:57 UTC  CROP  P09 P09_c01.jpg scan_box=1445,598,1580,664 size=700x342
2026-12-03 14:06:57 UTC  CROP  P10 P10_c01.jpg scan_box=529,698,618,748 size=700x393
2026-12-03 14:06:57 UTC  CROP  P11 P11_c01.jpg scan_box=1275,657,1449,715 size=700x233
2026-12-03 14:06:57 UTC  CROP  P13 P13_c01.jpg scan_box=661,823,1224,919 size=700x119
2026-12-03 14:06:58 UTC  CROP  P14 P14_c01.jpg scan_box=1008,927,1360,1018 size=700x181
2026-12-03 14:06:58 UTC  CROP  P15 P15_c01.jpg scan_box=1490,956,1577,1019 size=700x507
2026-12-03 14:06:58 UTC  CROP  P17 P17_c01.jpg scan_box=1114,1043,1231,1104 size=700x365
2026-12-03 14:06:58 UTC  CROP  P19 P19_c01.jpg scan_box=467,1112,568,1182 size=700x485
2026-12-03 14:06:58 UTC  CROP  P21 P21_c01.jpg scan_box=1096,1101,1386,1185 size=700x203
2026-12-03 14:06:59 UTC  CROP  P22 P22_c01.jpg scan_box=336,1187,482,1257 size=700x336
2026-12-03 14:06:59 UTC  CROP  P23 P23_c01.jpg scan_box=748,1188,895,1258 size=700x333
2026-12-03 14:06:59 UTC  CROP  P24 P24_c01.jpg scan_box=1280,1178,1507,1258 size=700x247
2026-12-03 14:06:59 UTC  CROP  P25 P25_c01.jpg scan_box=765,1241,945,1316 size=700x292
2026-12-03 14:06:59 UTC  CROP  P26 P26_c01.jpg scan_box=770,1310,847,1375 size=700x591
2026-12-03 14:07:00 UTC  CROP  P27 P27_c01.jpg scan_box=586,1406,730,1483 size=700x374
2026-12-03 14:07:00 UTC  CROP  P29 P29_c01.jpg scan_box=645,1568,810,1645 size=700x327
2026-12-03 14:08:32 UTC  READINGS  places=23 letters=44 seen_sha256=caf9180d8cf17797f80cf71b8b955c4b0ce968806c6e477d782f4c67062259f9
2026-12-03 14:11:48 UTC  APPLY  places=23 changed=8 page_sha256=4be332d6c8807d22ef829f4dda4b9873da13f1fcc1c49859655188ae96a8eb7f answers_sha256=12009716c5a7602ccd229e3b33c18526f928140a2bda499421b7fdbd6cc7c0a8 unknown_commands=0
2026-12-03 14:11:48 UTC  DONE  all conditions hold
```
