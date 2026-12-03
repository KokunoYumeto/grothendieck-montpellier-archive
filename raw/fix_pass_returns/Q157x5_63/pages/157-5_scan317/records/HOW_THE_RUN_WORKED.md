# How the run worked: Q157x5_63_157-5_317

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_63_157-5_317

Page: cote 157-5, scan 317. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:19 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=33
2026-12-03 15:23:04 UTC  CROP  P01 P01_c01.jpg scan_box=201,93,310,159 size=700x424
2026-12-03 15:23:04 UTC  CROP  P03 P03_c01.jpg scan_box=1054,173,1310,242 size=700x189
2026-12-03 15:23:04 UTC  CROP  P04 P04_c01.jpg scan_box=1293,172,1637,276 size=700x212
2026-12-03 15:23:05 UTC  CROP  P06 P06_c01.jpg scan_box=829,381,1378,501 size=700x153
2026-12-03 15:23:05 UTC  CROP  P11 P11_c01.jpg scan_box=475,929,569,1036 size=615x700
2026-12-03 15:23:05 UTC  CROP  P13 P13_c01.jpg scan_box=1085,899,1292,988 size=700x301
2026-12-03 15:23:06 UTC  CROP  P14 P14_c01.jpg scan_box=1308,895,1626,1000 size=700x231
2026-12-03 15:23:06 UTC  CROP  P15 P15_c01.jpg scan_box=1013,1119,1368,1240 size=700x239
2026-12-03 15:23:06 UTC  CROP  P16 P16_c01.jpg scan_box=1065,1240,1202,1351 size=700x567
2026-12-03 15:23:07 UTC  CROP  P17 P17_c01.jpg scan_box=429,1390,576,1488 size=700x467
2026-12-03 15:23:07 UTC  CROP  P25 P25_c01.jpg scan_box=748,1747,980,1868 size=700x365
2026-12-03 15:23:07 UTC  CROP  P26 P26_c01.jpg scan_box=835,1815,1330,2018 size=700x287
2026-12-03 15:23:08 UTC  CROP  P27 P27_c01.jpg scan_box=238,1875,785,2046 size=700x219
2026-12-03 15:23:08 UTC  CROP  P27 P27_c02.jpg scan_box=117,2038,802,2262 size=700x229
2026-12-03 15:23:08 UTC  CROP  P28 P28_c01.jpg scan_box=830,2009,1071,2094 size=700x247
2026-12-03 15:23:54 UTC  CROP  P27 P27_c03.jpg scan_box=676,2075,805,2173 size=700x532
2026-12-03 15:23:55 UTC  CROP  X01 X01_c01.jpg scan_box=969,2195,1224,2286 size=700x250 on=G04
2026-12-03 15:24:26 UTC  READINGS  places=14 letters=14 seen_sha256=d6eaad75070464760ff96c0069a1571e7bdd20aa09bd4cf3fe2fa96b0e17ac4b
2026-12-03 15:26:20 UTC  APPLY  places=14 changed=10 page_sha256=4829cf0d4de29a65343b2b6d1cab78cee05b921666dc63290a3162f371b6148b answers_sha256=5869b6b04a4d0f90f17057d16648dda3f0fa23c9269deff3dd9e00329a8974d2 unknown_commands=0
2026-12-03 15:26:20 UTC  DONE  all conditions hold
```
