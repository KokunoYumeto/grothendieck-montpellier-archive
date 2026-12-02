# How the run worked: Q89_01_89_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_01_89_007

Page: cote 89, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:35:49 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=35
2026-12-02 09:36:58 UTC  CROP  P01 P01_c01.jpg scan_box=575,63,888,185 size=700x273
2026-12-02 09:36:59 UTC  CROP  P02 P02_c01.jpg scan_box=1269,164,1584,262 size=700x218
2026-12-02 09:36:59 UTC  CROP  P04 P04_c01.jpg scan_box=683,373,993,497 size=700x280
2026-12-02 09:36:59 UTC  CROP  P07 P07_c01.jpg scan_box=765,502,910,582 size=700x386
2026-12-02 09:37:00 UTC  CROP  P10 P10_c01.jpg scan_box=711,675,1180,820 size=700x216
2026-12-02 09:37:00 UTC  CROP  P11 P11_c01.jpg scan_box=700,824,882,962 size=700x531
2026-12-02 09:37:01 UTC  CROP  P15 P15_c01.jpg scan_box=231,1170,670,1317 size=700x234
2026-12-02 09:37:01 UTC  CROP  P15 P15_c02.jpg scan_box=685,1162,1026,1300 size=700x283
2026-12-02 09:37:02 UTC  CROP  P15 P15_c03.jpg scan_box=1135,1153,1632,1278 size=700x176
2026-12-02 09:37:02 UTC  CROP  P16 P16_c01.jpg scan_box=216,1317,598,1410 size=700x170
2026-12-02 09:37:03 UTC  CROP  P19 P19_c01.jpg scan_box=574,1454,801,1557 size=700x318
2026-12-02 09:37:03 UTC  CROP  P20 P20_c01.jpg scan_box=1002,1431,1350,1537 size=700x213
2026-12-02 09:37:04 UTC  CROP  P21 P21_c01.jpg scan_box=567,1531,888,1710 size=700x390
2026-12-02 09:37:04 UTC  CROP  P21 P21_c02.jpg scan_box=877,1508,1249,1679 size=700x322
2026-12-02 09:37:05 UTC  CROP  P21 P21_c03.jpg scan_box=1244,1498,1580,1662 size=700x342
2026-12-02 09:37:06 UTC  CROP  P23 P23_c01.jpg scan_box=1007,1692,1375,1800 size=700x205
2026-12-02 09:37:06 UTC  CROP  P24 P24_c01.jpg scan_box=186,1886,283,1977 size=700x657
2026-12-02 09:37:07 UTC  CROP  P25 P25_c01.jpg scan_box=484,1815,998,1939 size=700x169
2026-12-02 09:37:07 UTC  CROP  P27 P27_c01.jpg scan_box=155,1948,248,2069 size=538x700
2026-12-02 09:37:08 UTC  CROP  P28 P28_c01.jpg scan_box=199,1986,294,2072 size=700x634
2026-12-02 09:37:08 UTC  CROP  P29 P29_c01.jpg scan_box=380,1949,642,2084 size=700x361
2026-12-02 09:37:09 UTC  CROP  P30 P30_c01.jpg scan_box=294,2085,378,2157 size=700x600
2026-12-02 09:37:09 UTC  CROP  P32 P32_c01.jpg scan_box=192,2192,278,2264 size=700x586
2026-12-02 09:37:10 UTC  CROP  P33 P33_c01.jpg scan_box=555,2175,651,2254 size=700x576
2026-12-02 09:37:10 UTC  CROP  P34 P34_c01.jpg scan_box=761,2164,874,2244 size=700x496
2026-12-02 09:39:20 UTC  READINGS  places=22 letters=44 seen_sha256=0c8e2ca5b79833d6f16f7c4e562097587b099b8ba0c9fd76ce1c7b6752e305ed
2026-12-02 09:41:42 UTC  CROP  P01 P01_c02.jpg scan_box=583,143,662,189 size=700x408
2026-12-02 09:43:33 UTC  APPLY  places=22 changed=6 page_sha256=1a395c152a5b4a5a356203b98481b2436e4f2b2017c5e0a1aec9d572b64aa039 answers_sha256=5bc2e709138fafde23ed425732623cb74cd939fd55d4a312904ae32672eb18ab unknown_commands=0
2026-12-02 09:43:33 UTC  DONE  all conditions hold
2026-12-02 09:46:14 UTC  APPLY  places=22 changed=6 page_sha256=1a395c152a5b4a5a356203b98481b2436e4f2b2017c5e0a1aec9d572b64aa039 answers_sha256=1a512f5a610fd92c3ec1011cbf1b9d22acaa8200a77aa4da2e4f35bab09bc1d7 unknown_commands=0
2026-12-02 09:46:14 UTC  DONE  all conditions hold
2026-12-02 09:48:33 UTC  DONE  all conditions hold
2026-12-02 09:53:35 UTC  DONE  all conditions hold
```
