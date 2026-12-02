# How the run worked: P79_31_79_279

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_31_79_279

Page: cote 79, scan 279. Written by tools/done.py from out/progress.log, 2026-12-02 08:33:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:21:33 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=28
2026-12-02 08:23:08 UTC  CROP  P01 P01_c01.jpg scan_box=531,120,888,236 size=700x227
2026-12-02 08:23:08 UTC  CROP  P02 P02_c01.jpg scan_box=396,225,498,328 size=693x700
2026-12-02 08:23:08 UTC  CROP  P04 P04_c01.jpg scan_box=520,360,982,485 size=700x189
2026-12-02 08:23:09 UTC  CROP  P05 P05_c01.jpg scan_box=423,490,536,607 size=676x700
2026-12-02 08:23:09 UTC  CROP  P06 P06_c01.jpg scan_box=1297,417,1468,517 size=700x409
2026-12-02 08:23:09 UTC  CROP  P07 P07_c01.jpg scan_box=730,619,1032,778 size=700x369
2026-12-02 08:23:09 UTC  CROP  P08 P08_c01.jpg scan_box=618,758,787,821 size=700x261
2026-12-02 08:23:09 UTC  CROP  P09 P09_c01.jpg scan_box=623,824,878,957 size=700x365
2026-12-02 08:23:09 UTC  CROP  P10 P10_c01.jpg scan_box=578,935,1109,1074 size=700x183
2026-12-02 08:23:09 UTC  CROP  P12 P12_c01.jpg scan_box=1046,1004,1479,1121 size=700x189
2026-12-02 08:23:10 UTC  CROP  P13 P13_c01.jpg scan_box=1206,1111,1341,1193 size=700x425
2026-12-02 08:23:10 UTC  CROP  P14 P14_c01.jpg scan_box=1372,1103,1544,1196 size=700x378
2026-12-02 08:23:10 UTC  CROP  P15 P15_c01.jpg scan_box=270,1312,408,1399 size=700x441
2026-12-02 08:23:10 UTC  CROP  P19 P19_c01.jpg scan_box=634,1592,840,1700 size=700x367
2026-12-02 08:23:10 UTC  CROP  P19 P19_c02.jpg scan_box=885,1554,1341,1668 size=700x175
2026-12-02 08:23:10 UTC  CROP  P20 P20_c01.jpg scan_box=635,1730,820,1811 size=700x306
2026-12-02 08:23:10 UTC  CROP  P23 P23_c01.jpg scan_box=706,1837,1184,1948 size=700x163
2026-12-02 08:23:11 UTC  CROP  P24 P24_c01.jpg scan_box=476,2003,780,2144 size=700x325
2026-12-02 08:23:11 UTC  CROP  P24 P24_c02.jpg scan_box=816,1966,1480,2076 size=700x116
2026-12-02 08:23:11 UTC  CROP  P25 P25_c01.jpg scan_box=584,2072,1019,2174 size=700x164
2026-12-02 08:23:11 UTC  CROP  P26 P26_c01.jpg scan_box=883,2146,1003,2225 size=700x461
2026-12-02 08:23:11 UTC  CROP  P26 P26_c02.jpg scan_box=472,2237,748,2317 size=700x203
2026-12-02 08:23:11 UTC  CROP  P26 P26_c03.jpg scan_box=1027,2215,1228,2286 size=700x247
2026-12-02 08:25:50 UTC  READINGS  places=19 letters=37 seen_sha256=b19b3803d9cef1694d65d3cb2bb058b4b11c1b7163e2a796ad101c03bb1debd1
2026-12-02 08:31:40 UTC  APPLY  places=19 changed=12 page_sha256=14630d0d91ff1cbf6bea99d4716d9a8fe1b8ffdf615a1dac48006de847b0a713 answers_sha256=2e36f3d5e9da8b9cd8619d8cf0555f60b66eb4850034fc7e5f2d12bed6748f9e unknown_commands=0
2026-12-02 08:31:40 UTC  DONE  all conditions hold
2026-12-02 08:33:15 UTC  DONE  all conditions hold
```
