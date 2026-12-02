# How the run worked: Q101_02_101_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_02_101_011

Page: cote 101, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 12 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:33:06 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=32
2026-12-02 11:35:13 UTC  CROP  P01 P01_c01.jpg scan_box=932,122,1038,189 size=700x442
2026-12-02 11:35:13 UTC  CROP  P04 P04_c01.jpg scan_box=1145,520,1335,608 size=700x324
2026-12-02 11:35:13 UTC  CROP  P05 P05_c01.jpg scan_box=1266,521,1423,608 size=700x388
2026-12-02 11:35:13 UTC  CROP  P09 P09_c01.jpg scan_box=270,859,555,940 size=700x199
2026-12-02 11:35:14 UTC  CROP  P13 P13_c01.jpg scan_box=492,1063,700,1153 size=700x303
2026-12-02 11:35:14 UTC  CROP  P13 P13_c02.jpg scan_box=483,1156,706,1239 size=700x261
2026-12-02 11:35:14 UTC  CROP  P13 P13_c03.jpg scan_box=685,1158,912,1241 size=700x256
2026-12-02 11:35:14 UTC  CROP  P14 P14_c01.jpg scan_box=285,1262,393,1317 size=700x356
2026-12-02 11:35:14 UTC  CROP  P15 P15_c01.jpg scan_box=482,1271,597,1323 size=700x317
2026-12-02 11:35:14 UTC  CROP  P16 P16_c01.jpg scan_box=1374,1253,1519,1313 size=700x290
2026-12-02 11:35:14 UTC  CROP  P17 P17_c01.jpg scan_box=355,1337,485,1410 size=700x393
2026-12-02 11:35:15 UTC  CROP  P18 P18_c01.jpg scan_box=1040,1484,1212,1564 size=700x326
2026-12-02 11:35:15 UTC  CROP  P21 P21_c01.jpg scan_box=1119,1715,1265,1787 size=700x345
2026-12-02 11:35:15 UTC  CROP  P22 P22_c01.jpg scan_box=1409,1719,1589,1790 size=700x276
2026-12-02 11:35:15 UTC  CROP  P30 P30_c01.jpg scan_box=720,1994,884,2049 size=700x235
2026-12-02 11:35:15 UTC  CROP  P32 P32_c01.jpg scan_box=541,2122,963,2192 size=700x116
2026-12-02 11:35:16 UTC  CROP  P32 P32_c02.jpg scan_box=1336,2124,1632,2180 size=700x132
2026-12-02 11:35:16 UTC  CROP  P32 P32_c03.jpg scan_box=1371,2174,1652,2208 size=700x85
2026-12-02 11:35:16 UTC  CROP  P33 P33_c01.jpg scan_box=23,2140,135,2216 size=700x475 on=page.jpg
2026-12-02 11:36:18 UTC  READINGS  places=18 letters=35 seen_sha256=8226794e5e1f4481efd1193a71fd7771f56123feed81b059990b8bb3208a18cc
2026-12-02 11:38:23 UTC  CROP  P33 P33_c02.jpg scan_box=1321,2116,1739,2178 size=700x104 on=G06
2026-12-02 11:38:23 UTC  CROP  P30 P30_c02.jpg scan_box=471,1987,692,2053 size=700x209
2026-12-02 11:40:16 UTC  APPLY-STOPPED  row P33: the braces of the reading '\margin{$[H^0(X,F)\simeq M_0,\ H^i(X,F)=0\ i\ne0]$\\ $\deleted{\unsure{H^i(X,\underline O_X)=\operatorname{Ext}(F,\underline O_X)}}$' do not balance; mend the readi
2026-12-02 11:40:31 UTC  APPLY  places=18 changed=3 page_sha256=e9b4894b347c1bd4b9025c3c2584c0129153c7c80b87f24aceaf08bf9640aa1d answers_sha256=3dda21db10007da8a315387bad45156d4f5725fccc670d2127a51c2797cb179f unknown_commands=0
2026-12-02 11:40:31 UTC  DONE  all conditions hold
2026-12-02 12:19:20 UTC  DONE  all conditions hold
```
