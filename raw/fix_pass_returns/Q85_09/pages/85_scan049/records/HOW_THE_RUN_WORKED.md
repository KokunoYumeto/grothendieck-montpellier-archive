# How the run worked: Q85_09_85_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_09_85_049

Page: cote 85, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:50 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=35
2026-12-02 11:39:39 UTC  CROP  P01 P01_c01.jpg scan_box=399,177,619,273 size=700x305
2026-12-02 11:39:39 UTC  CROP  P01 P01_c02.jpg scan_box=746,180,950,273 size=700x319
2026-12-02 11:39:40 UTC  CROP  P08 P08_c01.jpg scan_box=704,680,1043,783 size=700x213
2026-12-02 11:39:40 UTC  CROP  P14 P14_c01.jpg scan_box=336,1135,564,1209 size=700x227
2026-12-02 11:39:40 UTC  CROP  P18 P18_c01.jpg scan_box=597,1393,859,1462 size=700x184
2026-12-02 11:39:40 UTC  CROP  P19 P19_c01.jpg scan_box=506,1504,578,1566 size=700x603
2026-12-02 11:39:40 UTC  CROP  P20 P20_c01.jpg scan_box=646,1546,853,1637 size=700x308
2026-12-02 11:39:40 UTC  CROP  P20 P20_c02.jpg scan_box=841,1542,1215,1637 size=700x178
2026-12-02 11:39:41 UTC  CROP  P21 P21_c01.jpg scan_box=357,1668,637,1748 size=700x200
2026-12-02 11:39:41 UTC  CROP  P23 P23_c01.jpg scan_box=693,1765,1127,1880 size=700x185
2026-12-02 11:39:41 UTC  CROP  P23 P23_c02.jpg scan_box=1109,1763,1648,1885 size=700x158
2026-12-02 11:39:41 UTC  CROP  P26 P26_c01.jpg scan_box=1345,1879,1420,1934 size=700x513
2026-12-02 11:39:41 UTC  CROP  P27 P27_c01.jpg scan_box=814,1949,1059,2056 size=700x306
2026-12-02 11:39:41 UTC  CROP  P28 P28_c01.jpg scan_box=1027,1973,1073,2040 size=481x700
2026-12-02 11:39:42 UTC  CROP  P31 P31_c01.jpg scan_box=801,2070,1294,2150 size=700x114
2026-12-02 11:39:42 UTC  CROP  P33 P33_c01.jpg scan_box=700,2155,975,2243 size=700x224 on=G05
2026-12-02 11:41:05 UTC  READINGS  places=13 letters=23 seen_sha256=9e494da2eb9e070f77fb76257473387f0b018bbd43f1c04012cde23c038d3525
2026-12-02 11:42:05 UTC  CROP  P08 P08_c02.jpg scan_box=835,890,1118,969 size=700x195
2026-12-02 11:42:05 UTC  CROP  P14 P14_c02.jpg scan_box=342,305,555,368 size=700x207 on=G01
2026-12-02 11:42:05 UTC  CROP  P20 P20_c03.jpg scan_box=408,1398,487,1454 size=700x496
2026-12-02 11:43:25 UTC  APPLY  places=13 changed=8 page_sha256=aa75fdd3292abb49eb2fa90b8bd59880a7c978c9795335596504f870258101b9 answers_sha256=36327f3eaed635333d5ef3cf5833889a8eb9059addc71a93ab1ac2e4b1b7f0da unknown_commands=0
2026-12-02 11:43:25 UTC  DONE  all conditions hold
2026-12-02 12:07:20 UTC  DONE  all conditions hold
```
