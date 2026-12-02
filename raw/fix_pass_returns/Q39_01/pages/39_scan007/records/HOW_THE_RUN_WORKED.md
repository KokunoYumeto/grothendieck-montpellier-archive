# How the run worked: Q39_01_39_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q39_01_39_007

Page: cote 39, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 11 |
| SENSE | 1 |
| SKELETON | 12 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 31 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 8 |
| kept, without a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:14:10 UTC  PLACES  places=36 pictures=6 his=0 placed_by_map=43
2026-12-02 09:15:18 UTC  CROP  P03 P03_c01.jpg scan_box=892,39,1130,118 size=700x232
2026-12-02 09:15:18 UTC  CROP  P09 P09_c01.jpg scan_box=1158,417,1582,520 size=700x170
2026-12-02 09:15:18 UTC  CROP  P10 P10_c01.jpg scan_box=194,524,425,597 size=700x221
2026-12-02 09:15:19 UTC  CROP  P11 P11_c01.jpg scan_box=1323,522,1508,592 size=700x265
2026-12-02 09:15:19 UTC  CROP  P13 P13_c01.jpg scan_box=196,692,554,772 size=700x156
2026-12-02 09:15:19 UTC  CROP  P14 P14_c01.jpg scan_box=1146,661,1273,739 size=700x430
2026-12-02 09:15:19 UTC  CROP  P15 P15_c01.jpg scan_box=304,923,599,1015 size=700x218
2026-12-02 09:15:19 UTC  CROP  P16 P16_c01.jpg scan_box=853,899,1164,999 size=700x225
2026-12-02 09:15:19 UTC  CROP  P20 P20_c01.jpg scan_box=1122,952,1239,1052 size=700x598
2026-12-02 09:15:20 UTC  CROP  P22 P22_c01.jpg scan_box=768,1082,1096,1170 size=700x188
2026-12-02 09:15:20 UTC  CROP  P25 P25_c01.jpg scan_box=559,1245,670,1321 size=700x479
2026-12-02 09:15:20 UTC  CROP  P26 P26_c01.jpg scan_box=481,1316,560,1388 size=700x638
2026-12-02 09:15:20 UTC  CROP  P32 P32_c01.jpg scan_box=431,1606,520,1704 size=636x700
2026-12-02 09:15:20 UTC  CROP  P34 P34_c01.jpg scan_box=323,1697,398,1778 size=648x700
2026-12-02 09:15:21 UTC  CROP  P36 P36_c01.jpg scan_box=478,1759,917,1844 size=700x136
2026-12-02 09:15:21 UTC  CROP  P37 P37_c01.jpg scan_box=407,1871,559,1942 size=700x327
2026-12-02 09:15:21 UTC  CROP  P39 P39_c01.jpg scan_box=581,1940,973,2036 size=700x171
2026-12-02 09:15:21 UTC  CROP  P39 P39_c02.jpg scan_box=945,1947,1329,2032 size=700x155
2026-12-02 09:15:21 UTC  CROP  P40 P40_c01.jpg scan_box=596,2107,882,2187 size=700x196
2026-12-02 09:15:22 UTC  CROP  P41 P41_c01.jpg scan_box=456,2180,680,2257 size=700x241
2026-12-02 09:15:22 UTC  CROP  P42 P42_c01.jpg scan_box=208,2239,293,2314 size=700x618
2026-12-02 09:15:22 UTC  CROP  P44 P44_c01.jpg scan_box=1438,2264,1656,2347 size=700x267
2026-12-02 09:16:43 UTC  CROP  P22 P22_c02.jpg scan_box=658,1078,792,1174 size=700x501
2026-12-02 09:16:43 UTC  CROP  P12 P12_c01.jpg scan_box=1067,586,1143,656 size=700x645
2026-12-02 09:17:30 UTC  READINGS  places=36 letters=70 seen_sha256=5d04faf0a3475c655d4ae07756c3bd95d9273b2ad27384319635cd8972704e09
2026-12-02 09:19:11 UTC  CROP  P34 P34_c02.jpg scan_box=207,1692,410,1790 size=700x338
2026-12-02 09:19:11 UTC  CROP  X01 X01_c01.jpg scan_box=420,429,573,518 size=700x407 on=G02
2026-12-02 09:19:11 UTC  CROP  X02 X02_c01.jpg scan_box=424,593,584,685 size=700x402 on=G02
2026-12-02 09:19:11 UTC  CROP  X03 X03_c01.jpg scan_box=1163,2263,1462,2344 size=700x190 on=G06
2026-12-02 09:21:48 UTC  APPLY  places=36 changed=17 page_sha256=af267d07ee878960316676233e4e81113303bc5c507317856b7db331d5e6e8e7 answers_sha256=ababab112e51b6a478a43f22f6a93f39715564af70803477abe6064191e96f6c unknown_commands=0
2026-12-02 09:21:48 UTC  DONE-NOT-YET  1 missing
2026-12-02 09:22:02 UTC  CROP  P17 P17_c01.jpg scan_box=1167,905,1379,972 size=700x221
2026-12-02 09:22:21 UTC  APPLY  places=36 changed=17 page_sha256=af267d07ee878960316676233e4e81113303bc5c507317856b7db331d5e6e8e7 answers_sha256=ababab112e51b6a478a43f22f6a93f39715564af70803477abe6064191e96f6c unknown_commands=0
2026-12-02 09:22:21 UTC  DONE  all conditions hold
2026-12-02 09:52:25 UTC  DONE  all conditions hold
```
