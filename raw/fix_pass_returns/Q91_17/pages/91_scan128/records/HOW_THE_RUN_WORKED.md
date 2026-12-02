# How the run worked: Q91_17_91_128

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_17_91_128

Page: cote 91, scan 128. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:19:19 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=17
2026-12-02 12:20:56 UTC  CROP  P01 P01_c01.jpg scan_box=275,68,360,128 size=700x494
2026-12-02 12:20:56 UTC  CROP  P02 P02_c01.jpg scan_box=611,66,790,134 size=700x266
2026-12-02 12:20:56 UTC  CROP  P03 P03_c01.jpg scan_box=24,239,528,512 size=700x379
2026-12-02 12:20:56 UTC  CROP  P03 P03_c02.jpg scan_box=539,313,1136,449 size=700x159
2026-12-02 12:20:56 UTC  CROP  P06 P06_c01.jpg scan_box=576,711,1027,832 size=700x188
2026-12-02 12:20:57 UTC  CROP  P07 P07_c01.jpg scan_box=300,797,421,891 size=700x544
2026-12-02 12:20:57 UTC  CROP  P09 P09_c01.jpg scan_box=1529,778,1866,862 size=700x174 on=G04
2026-12-02 12:20:57 UTC  CROP  P10 P10_c01.jpg scan_box=1226,876,1392,974 size=700x413 on=G04
2026-12-02 12:20:57 UTC  CROP  P11 P11_c01.jpg scan_box=1524,884,1669,963 size=700x381 on=G04
2026-12-02 12:20:57 UTC  CROP  P12 P12_c01.jpg scan_box=1691,881,1881,959 size=700x287 on=G04
2026-12-02 12:20:58 UTC  CROP  P15 P15_c01.jpg scan_box=1387,1168,1514,1269 size=700x557
2026-12-02 12:20:58 UTC  CROP  P16 P16_c01.jpg scan_box=1629,1161,1858,1247 size=700x263
2026-12-02 12:20:58 UTC  CROP  P16 P16_c02.jpg scan_box=1854,1157,2057,1257 size=700x345
2026-12-02 12:20:58 UTC  CROP  P17 P17_c01.jpg scan_box=1434,1259,1519,1367 size=551x700
2026-12-02 12:20:58 UTC  CROP  P18 P18_c01.jpg scan_box=1522,1226,2058,1419 size=700x252 on=G05
2026-12-02 12:20:58 UTC  CROP  P19 P19_c01.jpg scan_box=1485,177,2129,309 size=700x143 on=G02
2026-12-02 12:20:59 UTC  CROP  P23 P23_c01.jpg scan_box=17,334,152,422 size=700x456 on=G02
2026-12-02 12:21:49 UTC  CROP  P03 P03_c03.jpg scan_box=387,241,922,340 size=700x130
2026-12-02 12:22:53 UTC  READINGS  places=15 letters=27 seen_sha256=48c4cf18e63b41ee65eee667971a8ea09b822a2ae1aff7f6948148039dd110b7
2026-12-02 12:28:48 UTC  APPLY  places=15 changed=9 page_sha256=12c2032cf2eb55c43577cbca9f7c3eeb92de981977b1957970d6f4a6315b3c6f answers_sha256=364e7aef90e773e5b0791ab427cd8c1a7cf9c90123c377d05ecc9be4061c7f97 unknown_commands=2
2026-12-02 12:28:48 UTC  DONE  all conditions hold
2026-12-02 12:31:09 UTC  APPLY  places=15 changed=9 page_sha256=9bdc1fb11ee0f45158d0cf15c682f463245637a16da91ab635b303acf9c434bd answers_sha256=866d1a3f629a006dd89e193f206e8bf51329b45e03ce53df3575db9e3a5855fc unknown_commands=1
2026-12-02 12:31:09 UTC  DONE  all conditions hold
2026-12-02 12:55:07 UTC  APPLY  places=15 changed=9 page_sha256=9bdc1fb11ee0f45158d0cf15c682f463245637a16da91ab635b303acf9c434bd answers_sha256=58f74438f16d924a0bc83673aa8bc9cf154b7ecd90dd34b85f81edff6b02391b unknown_commands=1
2026-12-02 12:55:07 UTC  DONE  all conditions hold
2026-12-02 13:01:46 UTC  DONE  all conditions hold
```
