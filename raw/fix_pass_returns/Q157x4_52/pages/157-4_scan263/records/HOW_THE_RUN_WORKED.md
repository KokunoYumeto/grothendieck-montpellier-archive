# How the run worked: Q157x4_52_157-4_263

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_52_157-4_263

Page: cote 157-4, scan 263. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 13 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:14:05 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=36
2026-12-03 15:15:13 UTC  CROP  P02 P02_c01.jpg scan_box=623,145,866,219 size=700x213
2026-12-03 15:15:13 UTC  CROP  P03 P03_c01.jpg scan_box=1154,188,1449,285 size=700x230
2026-12-03 15:15:14 UTC  CROP  P06 P06_c01.jpg scan_box=1328,378,1460,466 size=700x467
2026-12-03 15:15:14 UTC  CROP  P07 P07_c01.jpg scan_box=549,551,706,626 size=700x334
2026-12-03 15:15:15 UTC  CROP  P11 P11_c01.jpg scan_box=251,834,419,944 size=700x458
2026-12-03 15:15:15 UTC  CROP  P14 P14_c01.jpg scan_box=716,785,897,886 size=700x391
2026-12-03 15:15:16 UTC  CROP  P15 P15_c01.jpg scan_box=887,847,1090,927 size=700x276
2026-12-03 15:15:16 UTC  CROP  P16 P16_c01.jpg scan_box=1385,886,1660,993 size=700x272
2026-12-03 15:15:16 UTC  CROP  P17 P17_c01.jpg scan_box=926,989,1044,1088 size=700x587
2026-12-03 15:15:17 UTC  CROP  P19 P19_c01.jpg scan_box=627,1141,939,1250 size=700x245
2026-12-03 15:15:17 UTC  CROP  P21 P21_c01.jpg scan_box=515,1304,896,1438 size=700x246
2026-12-03 15:15:18 UTC  CROP  P24 P24_c01.jpg scan_box=673,1555,904,1650 size=700x288
2026-12-03 15:15:18 UTC  CROP  P25 P25_c01.jpg scan_box=528,1671,677,1748 size=700x362
2026-12-03 15:15:19 UTC  CROP  P28 P28_c01.jpg scan_box=525,1851,757,1924 size=700x220 on=G04
2026-12-03 15:15:20 UTC  CROP  P32 P32_c01.jpg scan_box=635,1976,919,2073 size=700x239
2026-12-03 15:15:20 UTC  CROP  P36 P36_c01.jpg scan_box=680,2238,996,2334 size=700x213
2026-12-03 15:17:32 UTC  CROP  P21 P21_c02.jpg scan_box=764,1309,878,1407 size=700x602
2026-12-03 15:17:33 UTC  CROP  P36 P36_c02.jpg scan_box=683,2247,755,2327 size=630x700
2026-12-03 15:18:09 UTC  READINGS  places=16 letters=16 seen_sha256=7166aba0cd26edb566afaae179f1dea33ead21c7f3488d6dc6bf6be995c4ee69
2026-12-03 15:21:54 UTC  APPLY  places=16 changed=13 page_sha256=87dd73e7c55b086b8b374bb6ddc894d4096a41160683addfb2ddb52a7f729155 answers_sha256=470a8293ab1b035db87f6a50fc742184ed1affac6db2be0308d1dde1460eae12 unknown_commands=0
2026-12-03 15:21:54 UTC  DONE  all conditions hold
2026-12-03 15:22:34 UTC  DONE  all conditions hold
```
