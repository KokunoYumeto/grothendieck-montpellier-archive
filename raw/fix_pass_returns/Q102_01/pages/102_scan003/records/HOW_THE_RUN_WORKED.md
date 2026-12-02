# How the run worked: Q102_01_102_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q102_01_102_003

Page: cote 102, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 08:48:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 15 |
| kept, without a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:41 UTC  PLACES  places=28 pictures=7 his=0 placed_by_map=33
2026-12-02 08:19:03 UTC  CROP  P02 P02_c01.jpg scan_box=1508,224,1679,311 size=700x356
2026-12-02 08:19:03 UTC  CROP  P04 P04_c01.jpg scan_box=922,417,1059,485 size=700x347
2026-12-02 08:19:04 UTC  CROP  P05 P05_c01.jpg scan_box=510,848,664,906 size=700x264
2026-12-02 08:19:04 UTC  CROP  P07 P07_c01.jpg scan_box=1040,836,1104,903 size=669x700
2026-12-02 08:19:04 UTC  CROP  P08 P08_c01.jpg scan_box=1133,789,1598,904 size=700x173
2026-12-02 08:19:04 UTC  CROP  P09 P09_c01.jpg scan_box=973,888,1245,938 size=700x129
2026-12-02 08:19:04 UTC  CROP  P10 P10_c01.jpg scan_box=270,907,718,987 size=700x125
2026-12-02 08:19:04 UTC  CROP  P11 P11_c01.jpg scan_box=1240,886,1410,940 size=700x222
2026-12-02 08:19:05 UTC  CROP  P12 P12_c01.jpg scan_box=839,925,1033,1014 size=700x321
2026-12-02 08:19:05 UTC  CROP  P21 P21_c01.jpg scan_box=1108,1412,1154,1482 size=460x700
2026-12-02 08:19:05 UTC  CROP  P22 P22_c01.jpg scan_box=1268,1412,1396,1484 size=700x394
2026-12-02 08:19:05 UTC  CROP  P26 P26_c01.jpg scan_box=423,1562,680,1645 size=700x226
2026-12-02 08:19:05 UTC  CROP  P27 P27_c01.jpg scan_box=271,1731,458,1792 size=700x228
2026-12-02 08:19:06 UTC  CROP  P30 P30_c01.jpg scan_box=991,1874,1172,1936 size=700x240
2026-12-02 08:19:06 UTC  CROP  P31 P31_c01.jpg scan_box=1576,1875,1671,1933 size=700x427
2026-12-02 08:19:06 UTC  CROP  P32 P32_c01.jpg scan_box=1244,1949,1398,2011 size=700x282
2026-12-02 08:19:06 UTC  CROP  P33 P33_c01.jpg scan_box=1500,1952,1613,2017 size=700x403
2026-12-02 08:19:06 UTC  CROP  P34 P34_c01.jpg scan_box=26,804,301,1151 size=555x700
2026-12-02 08:19:06 UTC  CROP  P34 P34_c02.jpg scan_box=26,1135,282,1555 size=427x700
2026-12-02 08:21:36 UTC  READINGS  places=28 letters=56 seen_sha256=b44b96591534a2c9f84e9391fee5df97c567c6bd363afcc3a1a6ab669f2756dc
2026-12-02 08:23:05 UTC  CROP  P09 P09_c02.jpg scan_box=275,908,563,985 size=700x187
2026-12-02 08:23:05 UTC  CROP  P11 P11_c02.jpg scan_box=1023,894,1176,932 size=700x174
2026-12-02 08:23:05 UTC  CROP  X01 X01_c01.jpg scan_box=638,1100,844,1164 size=700x217 on=G04
2026-12-02 08:24:46 UTC  APPLY  places=28 changed=3 page_sha256=bad1ee588d604d6fb38ac2ff1c5da3b4287d98462e748b51de68062e0fda7e67 answers_sha256=4c493b49852132edfc5c41ac30e05d94a01bf97042e5b94a05bc942911c51fb0 unknown_commands=0
2026-12-02 08:24:46 UTC  DONE  all conditions hold
2026-12-02 08:48:13 UTC  DONE  all conditions hold
```
