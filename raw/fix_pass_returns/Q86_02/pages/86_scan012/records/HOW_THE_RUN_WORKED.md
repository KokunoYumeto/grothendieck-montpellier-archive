# How the run worked: Q86_02_86_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_02_86_012

Page: cote 86, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:44:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:41 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=24
2026-12-02 09:26:19 UTC  CROP  P01 P01_c01.jpg scan_box=494,69,813,286 size=700x476
2026-12-02 09:26:19 UTC  CROP  P02 P02_c01.jpg scan_box=911,107,1268,259 size=700x298
2026-12-02 09:26:19 UTC  CROP  P03 P03_c01.jpg scan_box=1150,321,1417,410 size=700x233
2026-12-02 09:26:20 UTC  CROP  P04 P04_c01.jpg scan_box=1158,385,1573,658 size=700x460
2026-12-02 09:26:20 UTC  CROP  P05 P05_c01.jpg scan_box=255,315,821,574 size=700x320
2026-12-02 09:26:20 UTC  CROP  P05 P05_c02.jpg scan_box=680,377,1141,665 size=700x437
2026-12-02 09:26:20 UTC  CROP  P06 P06_c01.jpg scan_box=1161,688,1575,837 size=700x252
2026-12-02 09:26:20 UTC  CROP  P07 P07_c01.jpg scan_box=924,855,1244,957 size=700x223
2026-12-02 09:26:20 UTC  CROP  P09 P09_c01.jpg scan_box=541,1084,906,1183 size=700x190
2026-12-02 09:26:21 UTC  CROP  P10 P10_c01.jpg scan_box=1432,1089,1647,1180 size=700x296
2026-12-02 09:26:21 UTC  CROP  P12 P12_c01.jpg scan_box=1446,1193,1655,1285 size=700x308
2026-12-02 09:26:21 UTC  CROP  P13 P13_c01.jpg scan_box=1362,1296,1482,1388 size=700x537
2026-12-02 09:26:21 UTC  CROP  P16 P16_c01.jpg scan_box=319,1533,938,1611 size=700x88
2026-12-02 09:26:21 UTC  CROP  P17 P17_c01.jpg scan_box=545,1638,984,1719 size=700x129
2026-12-02 09:26:21 UTC  CROP  P17 P17_c02.jpg scan_box=998,1633,1449,1710 size=700x120
2026-12-02 09:26:21 UTC  CROP  P20 P20_c01.jpg scan_box=527,1785,882,1863 size=700x154
2026-12-02 09:26:22 UTC  CROP  P21 P21_c01.jpg scan_box=1225,1783,1525,1836 size=700x124
2026-12-02 09:26:22 UTC  CROP  P24 P24_c01.jpg scan_box=532,2145,666,2254 size=700x569
2026-12-02 09:26:22 UTC  CROP  P24 P24_c02.jpg scan_box=1109,2143,1467,2223 size=700x156
2026-12-02 09:26:22 UTC  CROP  P24 P24_c03.jpg scan_box=1281,2238,1625,2309 size=700x144
2026-12-02 09:28:51 UTC  READINGS  places=16 letters=30 seen_sha256=af69b336b46b793a40b7db58fdacf00347433201e99d378e9239505ab315e987
2026-12-02 09:31:28 UTC  CROP  P04 P04_c02.jpg scan_box=1034,449,1124,530 size=700x630
2026-12-02 09:31:29 UTC  CROP  P10 P10_c02.jpg scan_box=544,759,788,855 size=700x275
2026-12-02 09:31:29 UTC  CROP  P17 P17_c03.jpg scan_box=545,1657,670,1713 size=700x314
2026-12-02 09:35:33 UTC  APPLY  places=16 changed=10 page_sha256=582d41752a7b72fddf576d942e8cb6df36ef74210a7bc233df5aabb4fc4c62cd answers_sha256=657f3dd3f9e23f74f3cd599e1e763b067ed07caf36ead828e881b8c251867eef unknown_commands=0
2026-12-02 09:35:34 UTC  DONE  all conditions hold
2026-12-02 09:43:17 UTC  DONE  all conditions hold
2026-12-02 09:44:58 UTC  DONE  all conditions hold
```
