# How the run worked: Q46_04_46_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_04_46_071

Page: cote 46, scan 71. Written by tools/done.py from out/progress.log, 2026-12-03 12:06:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:01:16 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=21
2026-12-03 12:02:40 UTC  CROP  P01 P01_c01.jpg scan_box=479,233,1202,318 size=700x82
2026-12-03 12:02:40 UTC  CROP  P02 P02_c01.jpg scan_box=334,429,1122,515 size=700x76
2026-12-03 12:02:40 UTC  CROP  P08 P08_c01.jpg scan_box=348,974,948,1087 size=700x132
2026-12-03 12:02:40 UTC  CROP  P09 P09_c01.jpg scan_box=575,1108,736,1176 size=700x296
2026-12-03 12:02:40 UTC  CROP  P10 P10_c01.jpg scan_box=648,1216,1053,1328 size=700x194 on=G03
2026-12-03 12:02:40 UTC  CROP  P11 P11_c01.jpg scan_box=382,1320,701,1404 size=700x184 on=G03
2026-12-03 12:02:40 UTC  CROP  P12 P12_c01.jpg scan_box=576,1478,1218,1574 size=700x105
2026-12-03 12:02:41 UTC  CROP  P14 P14_c01.jpg scan_box=1207,1607,1526,1753 size=700x320
2026-12-03 12:02:41 UTC  CROP  P16 P16_c01.jpg scan_box=1460,1689,1654,1760 size=700x256
2026-12-03 12:02:41 UTC  CROP  P17 P17_c01.jpg scan_box=1066,1749,1224,1844 size=700x421
2026-12-03 12:02:41 UTC  CROP  P20 P20_c01.jpg scan_box=559,1963,769,2069 size=700x353
2026-12-03 12:02:41 UTC  CROP  P21 P21_c01.jpg scan_box=1315,1969,1488,2050 size=700x328
2026-12-03 12:02:41 UTC  CROP  P22 P22_c01.jpg scan_box=72,379,360,625 size=700x598
2026-12-03 12:02:41 UTC  CROP  P23 P23_c01.jpg scan_box=118,1065,284,1208 size=700x603
2026-12-03 12:02:41 UTC  CROP  P24 P24_c01.jpg scan_box=1253,1713,1680,1905 size=700x315
2026-12-03 12:02:42 UTC  CROP  P25 P25_c01.jpg scan_box=38,1150,330,1380 size=700x551
2026-12-03 12:02:42 UTC  CROP  P01 P01_c02.jpg scan_box=287,61,859,211 size=700x184 on=page.jpg
2026-12-03 12:02:42 UTC  CROP  P10 P10_c02.jpg scan_box=1354,1108,1492,1182 size=700x375
2026-12-03 12:03:26 UTC  CROP  P01 P01_c03.jpg scan_box=857,248,945,315 size=700x533
2026-12-03 12:03:26 UTC  CROP  X01 X01_c01.jpg scan_box=797,69,1591,196 size=700x112 on=page.jpg
2026-12-03 12:03:54 UTC  READINGS  places=16 letters=29 seen_sha256=ee1d81a831d1e2caa9030a4ca6d1f9988e6ddd13056669f72e434b2dc39b6f25
2026-12-03 12:05:25 UTC  CROP  X02 X02_c01.jpg scan_box=900,326,1084,429 size=700x392 on=G01
2026-12-03 12:05:25 UTC  CROP  P05 P05_c01.jpg scan_box=994,591,1155,675 size=700x365 on=G01
2026-12-03 12:06:52 UTC  APPLY  places=16 changed=9 page_sha256=5b03835def5988a495170bdafce20446d57e3ceda6c315c1b10fa7ebec6c126c answers_sha256=1249902533a458b4fae4b18857ca16f8dcbded2b005d621c28de6743f1249aa6 unknown_commands=0
2026-12-03 12:06:52 UTC  DONE  all conditions hold
```
