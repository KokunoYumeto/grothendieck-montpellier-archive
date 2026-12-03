# How the run worked: Q157x4_81_157-4_407

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_81_157-4_407

Page: cote 157-4, scan 407. Written by tools/done.py from out/progress.log, 2026-12-03 17:09:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:05:09 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=9
2026-12-03 17:05:51 UTC  CROP  P01 P01_c01.jpg scan_box=478,49,656,180 size=700x515
2026-12-03 17:05:51 UTC  CROP  P01 P01_c02.jpg scan_box=1088,58,1486,190 size=700x232
2026-12-03 17:05:52 UTC  CROP  P02 P02_c01.jpg scan_box=467,175,539,259 size=600x700
2026-12-03 17:05:52 UTC  CROP  P04 P04_c01.jpg scan_box=901,180,1163,273 size=700x248
2026-12-03 17:05:52 UTC  CROP  P05 P05_c01.jpg scan_box=258,406,716,521 size=700x176
2026-12-03 17:05:52 UTC  CROP  P06 P06_c01.jpg scan_box=635,761,714,821 size=700x532
2026-12-03 17:05:53 UTC  CROP  P07 P07_c01.jpg scan_box=439,1173,513,1313 size=370x700
2026-12-03 17:05:53 UTC  CROP  P08 P08_c01.jpg scan_box=743,1116,812,1206 size=537x700
2026-12-03 17:05:53 UTC  CROP  P08 P08_c02.jpg scan_box=729,1246,1112,1409 size=700x298
2026-12-03 17:05:54 UTC  CROP  P09 P09_c01.jpg scan_box=870,1778,1374,1946 size=700x233
2026-12-03 17:05:54 UTC  CROP  P09 P09_c02.jpg scan_box=996,1940,1630,2068 size=700x141
2026-12-03 17:07:14 UTC  READINGS  places=8 letters=8 seen_sha256=f19e7cd0a53e90ad99c1c9ce20ffd52791de5112fa085a45a02b87974804cc04
2026-12-03 17:08:26 UTC  CROP  X01 X01_c01.jpg scan_box=635,726,810,879 size=700x612 on=G02
2026-12-03 17:08:26 UTC  CROP  X02 X02_c01.jpg scan_box=901,938,1054,1028 size=700x412 on=G02
2026-12-03 17:08:26 UTC  CROP  X03 X03_c01.jpg scan_box=944,1485,1110,1570 size=700x358 on=G03
2026-12-03 17:09:48 UTC  APPLY  places=8 changed=9 page_sha256=91041f75c96aa3bc2b880e23d581c8b6df68b6bdb8ae5d97d16301828710f7f6 answers_sha256=93d857af8c16fb0dbba08bde01bbb7202a20352ec7ecd3a6844b815b0e385de8 unknown_commands=0
2026-12-03 17:09:48 UTC  DONE  all conditions hold
```
