# How the run worked: Q46_06_46_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_06_46_080

Page: cote 46, scan 80. Written by tools/done.py from out/progress.log, 2026-12-03 15:02:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:55:34 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=32
2026-12-03 14:56:54 UTC  CROP  P10 P10_c01.jpg scan_box=1007,346,1216,424 size=700x261
2026-12-03 14:56:55 UTC  CROP  P13 P13_c01.jpg scan_box=581,624,710,689 size=700x353
2026-12-03 14:56:55 UTC  CROP  P13 P13_c02.jpg scan_box=830,618,1040,682 size=700x213
2026-12-03 14:56:55 UTC  CROP  P16 P16_c01.jpg scan_box=478,779,789,862 size=700x187
2026-12-03 14:56:55 UTC  CROP  P18 P18_c01.jpg scan_box=637,867,844,969 size=700x345
2026-12-03 14:56:55 UTC  CROP  P19 P19_c01.jpg scan_box=1517,867,1790,947 size=700x205
2026-12-03 14:56:56 UTC  CROP  P19 P19_c02.jpg scan_box=912,965,1369,1064 size=700x152
2026-12-03 14:56:56 UTC  CROP  P20 P20_c01.jpg scan_box=914,1047,1270,1138 size=700x179
2026-12-03 14:56:56 UTC  CROP  P21 P21_c01.jpg scan_box=514,1139,858,1220 size=700x165
2026-12-03 14:56:56 UTC  CROP  P21 P21_c02.jpg scan_box=933,1132,1203,1218 size=700x223
2026-12-03 14:56:56 UTC  CROP  P24 P24_c01.jpg scan_box=1019,1289,1227,1358 size=700x232
2026-12-03 14:56:56 UTC  CROP  P25 P25_c01.jpg scan_box=767,1381,1251,1476 size=700x137
2026-12-03 14:56:57 UTC  CROP  P26 P26_c01.jpg scan_box=718,1501,999,1579 size=700x194
2026-12-03 14:56:57 UTC  CROP  P27 P27_c01.jpg scan_box=1323,1456,1478,1532 size=700x343
2026-12-03 14:56:57 UTC  CROP  P30 P30_c01.jpg scan_box=389,1772,579,1841 size=700x254
2026-12-03 14:56:57 UTC  CROP  P30 P30_c02.jpg scan_box=754,1755,971,1827 size=700x232
2026-12-03 14:56:57 UTC  CROP  P32 P32_c01.jpg scan_box=631,1830,838,1910 size=700x271
2026-12-03 14:56:58 UTC  CROP  P32 P32_c02.jpg scan_box=903,1817,1136,1901 size=700x252
2026-12-03 14:58:31 UTC  READINGS  places=13 letters=23 seen_sha256=8b37270d3f5937f715c2dd84623854d98d3bd87c3f0a6bab93b9314c8a8f1811
2026-12-03 15:00:26 UTC  CROP  P30 P30_c03.jpg scan_box=1146,1730,1395,1809 size=700x222
2026-12-03 15:01:59 UTC  APPLY  places=13 changed=8 page_sha256=21c401dec2837036b2833c4a619fea85fe1fb7777d2327dbba274e5e4f55748d answers_sha256=19e09a0180779e74f10ca7b6720953ad242f35b1408235c75aac16c21eed36ae unknown_commands=0
2026-12-03 15:02:00 UTC  DONE-NOT-YET  1 missing
2026-12-03 15:02:22 UTC  CROP  X01 X01_c01.jpg scan_box=1500,1720,1734,1798 size=700x233 on=G04
2026-12-03 15:02:39 UTC  APPLY  places=13 changed=8 page_sha256=e9f891c0dac189d94f71aac8ba29643f35c65bd45d55568cbee1f1125ab50a6b answers_sha256=19e09a0180779e74f10ca7b6720953ad242f35b1408235c75aac16c21eed36ae unknown_commands=0
2026-12-03 15:02:39 UTC  DONE  all conditions hold
```
