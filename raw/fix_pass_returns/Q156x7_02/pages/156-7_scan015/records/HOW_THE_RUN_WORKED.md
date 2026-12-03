# How the run worked: Q156x7_02_156-7_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_02_156-7_015

Page: cote 156-7, scan 15. Written by tools/done.py from out/progress.log, 2026-12-03 08:49:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:41:31 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=34
2026-12-03 08:43:07 UTC  CROP  P01 P01_c01.jpg scan_box=488,25,759,117 size=700x238
2026-12-03 08:43:07 UTC  CROP  P02 P02_c01.jpg scan_box=338,193,533,265 size=700x258
2026-12-03 08:43:07 UTC  CROP  P03 P03_c01.jpg scan_box=842,177,1096,258 size=700x223
2026-12-03 08:43:07 UTC  CROP  P04 P04_c01.jpg scan_box=1264,175,1656,259 size=700x150
2026-12-03 08:43:08 UTC  CROP  P06 P06_c01.jpg scan_box=1175,242,1424,314 size=700x202
2026-12-03 08:43:08 UTC  CROP  P08 P08_c01.jpg scan_box=753,450,889,517 size=700x345
2026-12-03 08:43:08 UTC  CROP  P09 P09_c01.jpg scan_box=244,537,363,602 size=700x382
2026-12-03 08:43:08 UTC  CROP  P10 P10_c01.jpg scan_box=841,637,1043,706 size=700x239
2026-12-03 08:43:08 UTC  CROP  P11 P11_c01.jpg scan_box=1411,799,1598,864 size=700x243
2026-12-03 08:43:08 UTC  CROP  P12 P12_c01.jpg scan_box=755,880,927,955 size=700x305
2026-12-03 08:43:08 UTC  CROP  P14 P14_c01.jpg scan_box=1019,1140,1339,1245 size=700x230
2026-12-03 08:43:09 UTC  CROP  P24 P24_c01.jpg scan_box=743,1640,982,1730 size=700x264
2026-12-03 08:43:09 UTC  CROP  P25 P25_c01.jpg scan_box=978,1726,1234,1818 size=700x252
2026-12-03 08:43:09 UTC  CROP  P26 P26_c01.jpg scan_box=1045,1886,1162,1971 size=700x509
2026-12-03 08:43:09 UTC  CROP  P29 P29_c01.jpg scan_box=465,1983,591,2050 size=700x372
2026-12-03 08:43:09 UTC  CROP  P30 P30_c01.jpg scan_box=587,1976,703,2043 size=700x404
2026-12-03 08:43:09 UTC  CROP  P31 P31_c01.jpg scan_box=1147,1972,1349,2038 size=700x229
2026-12-03 08:43:09 UTC  CROP  P32 P32_c01.jpg scan_box=765,2034,971,2121 size=700x296
2026-12-03 08:43:10 UTC  CROP  P33 P33_c01.jpg scan_box=1009,2031,1287,2115 size=700x212
2026-12-03 08:43:10 UTC  CROP  P34 P34_c01.jpg scan_box=967,2108,1228,2196 size=700x236
2026-12-03 08:43:10 UTC  CROP  P35 P35_c01.jpg scan_box=17,1335,250,1710 size=435x700 on=G05
2026-12-03 08:44:22 UTC  READINGS  places=21 letters=37 seen_sha256=3084e9ad21bcd57fe9961dd59287aa800a57783016452551e806779e14116507
2026-12-03 08:46:31 UTC  CROP  X01 X01_c01.jpg scan_box=462,72,553,126 size=700x415 on=G01
2026-12-03 08:46:31 UTC  CROP  P20 P20_c01.jpg scan_box=569,1401,907,1508 size=700x222 on=G05
2026-12-03 08:47:27 UTC  CROP  X02 X02_c01.jpg scan_box=526,647,720,711 size=700x231 on=G04
2026-12-03 08:49:26 UTC  APPLY  places=21 changed=15 page_sha256=82e6cbf6720e4c648029ef1466333ce04d18ddd52159531677486131a0a60074 answers_sha256=cdb5ebf3fdc7dfd4b577f49376416fd375f2a5fdd4c5914d276feda5b6c39671 unknown_commands=0
2026-12-03 08:49:26 UTC  DONE  all conditions hold
```
