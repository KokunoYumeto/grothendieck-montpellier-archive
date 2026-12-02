# How the run worked: P79_31_79_278

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_31_79_278

Page: cote 79, scan 278. Written by tools/done.py from out/progress.log, 2026-12-02 08:33:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 16 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:07:54 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=32
2026-12-02 08:09:45 UTC  CROP  P01 P01_c01.jpg scan_box=976,46,1501,132 size=700x115
2026-12-02 08:09:45 UTC  CROP  P04 P04_c01.jpg scan_box=1067,187,1250,260 size=700x279
2026-12-02 08:09:45 UTC  CROP  P05 P05_c01.jpg scan_box=1337,141,1654,245 size=700x230
2026-12-02 08:09:45 UTC  CROP  P06 P06_c01.jpg scan_box=546,244,1121,361 size=700x142
2026-12-02 08:09:45 UTC  CROP  P07 P07_c01.jpg scan_box=637,363,844,445 size=700x277
2026-12-02 08:09:46 UTC  CROP  P08 P08_c01.jpg scan_box=603,425,1009,540 size=700x198
2026-12-02 08:09:46 UTC  CROP  P09 P09_c01.jpg scan_box=294,558,406,642 size=700x525
2026-12-02 08:09:46 UTC  CROP  P11 P11_c01.jpg scan_box=291,626,463,711 size=700x346
2026-12-02 08:09:46 UTC  CROP  P12 P12_c01.jpg scan_box=630,674,943,758 size=700x188
2026-12-02 08:09:46 UTC  CROP  P13 P13_c01.jpg scan_box=260,781,350,857 size=700x591
2026-12-02 08:09:46 UTC  CROP  P15 P15_c01.jpg scan_box=468,915,790,1033 size=700x257
2026-12-02 08:09:47 UTC  CROP  P15 P15_c02.jpg scan_box=798,894,1265,987 size=700x139
2026-12-02 08:09:47 UTC  CROP  P17 P17_c01.jpg scan_box=321,1169,703,1277 size=700x198
2026-12-02 08:09:47 UTC  CROP  P17 P17_c02.jpg scan_box=821,1134,1241,1212 size=700x130
2026-12-02 08:09:47 UTC  CROP  P17 P17_c03.jpg scan_box=517,1384,926,1501 size=700x200
2026-12-02 08:09:47 UTC  CROP  P17 P17_c04.jpg scan_box=1231,1362,1488,1457 size=700x259
2026-12-02 08:09:48 UTC  CROP  P20 P20_c01.jpg scan_box=839,1531,1081,1622 size=700x263
2026-12-02 08:09:48 UTC  CROP  P22 P22_c01.jpg scan_box=643,1640,853,1743 size=700x343
2026-12-02 08:09:48 UTC  CROP  P24 P24_c01.jpg scan_box=483,1702,941,1837 size=700x206
2026-12-02 08:09:48 UTC  CROP  P25 P25_c01.jpg scan_box=1172,1726,1313,1800 size=700x367
2026-12-02 08:09:48 UTC  CROP  P27 P27_c01.jpg scan_box=886,1848,984,1919 size=700x507
2026-12-02 08:09:48 UTC  CROP  P28 P28_c01.jpg scan_box=1310,1788,1489,1896 size=700x422
2026-12-02 08:09:48 UTC  CROP  P29 P29_c01.jpg scan_box=624,1929,832,2011 size=700x276 on=G04
2026-12-02 08:09:49 UTC  CROP  P31 P31_c01.jpg scan_box=356,2025,494,2081 size=700x284 on=G04
2026-12-02 08:09:49 UTC  CROP  P32 P32_c01.jpg scan_box=519,2062,640,2130 size=700x393
2026-12-02 08:09:49 UTC  CROP  P32 P32_c02.jpg scan_box=634,2055,826,2144 size=700x324
2026-12-02 08:09:49 UTC  CROP  P32 P32_c03.jpg scan_box=826,2239,984,2306 size=700x297
2026-12-02 08:09:49 UTC  CROP  P32 P32_c04.jpg scan_box=1056,2025,1413,2109 size=700x165 on=G03
2026-12-02 08:11:22 UTC  CROP  P20 P20_c02.jpg scan_box=1031,1519,1160,1602 size=700x450
2026-12-02 08:11:22 UTC  CROP  P06 P06_c02.jpg scan_box=1107,227,1577,316 size=700x133
2026-12-02 08:12:13 UTC  READINGS  places=24 letters=47 seen_sha256=e3b0b028dc9e30010e9f96d74c3bbdaacc2142d901ae625df333ca7aef6280ea
2026-12-02 08:21:32 UTC  APPLY  places=24 changed=5 page_sha256=288a12cb3118fce097f9e2cfcea22abbd0dca2109d6b8fdd4c7d972aac7bef46 answers_sha256=13c9de860ec4d3ba1dcd6c40f49ba52e79443e6649490d91ebc4c96da8cfb39c unknown_commands=0
2026-12-02 08:21:32 UTC  DONE  all conditions hold
2026-12-02 08:33:15 UTC  DONE  all conditions hold
```
