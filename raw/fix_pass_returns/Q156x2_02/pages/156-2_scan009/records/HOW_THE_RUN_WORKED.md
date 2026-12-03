# How the run worked: Q156x2_02_156-2_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_02_156-2_009

Page: cote 156-2, scan 9. Written by tools/done.py from out/progress.log, 2026-12-03 14:39:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:34:01 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=25
2026-12-03 14:34:49 UTC  CROP  P01 P01_c01.jpg scan_box=817,27,987,171 size=700x593
2026-12-03 14:34:49 UTC  CROP  P02 P02_c01.jpg scan_box=1202,27,1655,206 size=700x277
2026-12-03 14:34:50 UTC  CROP  P03 P03_c01.jpg scan_box=275,507,652,562 size=700x102 on=G02
2026-12-03 14:34:50 UTC  CROP  P05 P05_c01.jpg scan_box=225,761,316,855 size=678x700
2026-12-03 14:34:51 UTC  CROP  P09 P09_c01.jpg scan_box=1229,839,1395,918 size=700x333
2026-12-03 14:34:51 UTC  CROP  P12 P12_c01.jpg scan_box=251,1432,320,1521 size=543x700
2026-12-03 14:34:52 UTC  CROP  P13 P13_c01.jpg scan_box=1173,1307,1501,1463 size=700x333
2026-12-03 14:34:52 UTC  CROP  P15 P15_c01.jpg scan_box=251,1725,558,1870 size=700x331
2026-12-03 14:34:52 UTC  CROP  P16 P16_c01.jpg scan_box=589,1693,1295,1823 size=700x129
2026-12-03 14:34:53 UTC  CROP  P19 P19_c01.jpg scan_box=285,1973,954,2104 size=700x137
2026-12-03 14:34:53 UTC  CROP  P19 P19_c02.jpg scan_box=958,1922,1648,2056 size=700x136
2026-12-03 14:34:54 UTC  CROP  P20 P20_c01.jpg scan_box=385,2113,530,2200 size=700x420
2026-12-03 14:34:54 UTC  CROP  P21 P21_c01.jpg scan_box=1022,2064,1316,2146 size=700x195
2026-12-03 14:34:54 UTC  CROP  P22 P22_c01.jpg scan_box=921,2124,1078,2222 size=700x437
2026-12-03 14:34:55 UTC  CROP  P24 P24_c01.jpg scan_box=320,2297,471,2340 size=700x199
2026-12-03 14:34:55 UTC  CROP  P26 P26_c01.jpg scan_box=33,2107,300,2341 size=700x613 on=G06
2026-12-03 14:34:56 UTC  CROP  P27 P27_c01.jpg scan_box=1552,2261,1654,2347 size=700x590 on=G06
2026-12-03 14:35:54 UTC  CROP  P03 P03_c02.jpg scan_box=191,231,658,339 size=700x162 on=page.jpg
2026-12-03 14:35:54 UTC  CROP  P26 P26_c02.jpg scan_box=113,2276,177,2337 size=700x667 on=G06
2026-12-03 14:36:21 UTC  READINGS  places=17 letters=33 seen_sha256=4d54b2d05640884629161b54cd38601c7198360a48d1067ae2e00b4534e6c094
2026-12-03 14:37:35 UTC  CROP  P16 P16_c02.jpg scan_box=727,1725,820,1816 size=700x685
2026-12-03 14:37:36 UTC  CROP  X01 X01_c01.jpg scan_box=889,2234,994,2303 size=700x460 on=G06
2026-12-03 14:37:36 UTC  CROP  X02 X02_c01.jpg scan_box=1571,2271,1628,2342 size=562x700 on=G06
2026-12-03 14:39:25 UTC  APPLY  places=17 changed=6 page_sha256=c16012c420ab43bda8a0e89a89c67d5a1bd54ea7df2187e06b2b845841e46bad answers_sha256=85092f31c366bb4ad8d15a2411707c6109ffd7b756151ded41fc36e088a292c3 unknown_commands=0
2026-12-03 14:39:25 UTC  DONE  all conditions hold
```
