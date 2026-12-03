# How the run worked: Q157x5a_02_157-5_535

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_02_157-5_535

Page: cote 157-5, scan 535. Written by tools/done.py from out/progress.log, 2026-12-03 18:17:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:10:47 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=26
2026-12-03 18:11:45 UTC  CROP  P02 P02_c01.jpg scan_box=732,65,902,173 size=700x445
2026-12-03 18:11:45 UTC  CROP  P04 P04_c01.jpg scan_box=1070,167,1396,306 size=700x298
2026-12-03 18:11:46 UTC  CROP  P05 P05_c01.jpg scan_box=464,287,635,411 size=700x508
2026-12-03 18:11:46 UTC  CROP  P08 P08_c01.jpg scan_box=1017,387,1517,490 size=700x144
2026-12-03 18:11:46 UTC  CROP  P13 P13_c01.jpg scan_box=1145,956,1426,1046 size=700x224
2026-12-03 18:11:46 UTC  CROP  P14 P14_c01.jpg scan_box=617,1105,739,1192 size=700x499
2026-12-03 18:11:46 UTC  CROP  P16 P16_c01.jpg scan_box=685,1204,880,1277 size=700x262
2026-12-03 18:11:46 UTC  CROP  P18 P18_c01.jpg scan_box=481,1407,888,1547 size=700x241
2026-12-03 18:11:47 UTC  CROP  P20 P20_c01.jpg scan_box=997,1363,1621,1568 size=700x230
2026-12-03 18:11:47 UTC  CROP  P24 P24_c01.jpg scan_box=1172,1760,1423,1892 size=700x368
2026-12-03 18:11:47 UTC  CROP  P26 P26_c01.jpg scan_box=467,1983,1128,2219 size=700x250
2026-12-03 18:12:55 UTC  CROP  P18 P18_c02.jpg scan_box=266,1419,483,1557 size=700x445
2026-12-03 18:12:55 UTC  CROP  P11 P11_c01.jpg scan_box=737,643,1057,790 size=700x322
2026-12-03 18:13:21 UTC  READINGS  places=11 letters=11 seen_sha256=c6fbb5185f5e163e27bcf0e8e73d5ccee62793124f1ca4165bf33b043750cd03
2026-12-03 18:15:25 UTC  CROP  X01 X01_c01.jpg scan_box=270,1282,948,1459 size=700x183 on=G03
2026-12-03 18:17:57 UTC  APPLY  places=11 changed=8 page_sha256=52c0fc65d1bffd06b3accc296407e47e2286423901587842322ee21d36b35ae1 answers_sha256=e4208e7cd19c5befd05289a14b6ed420c4752d54a492e87e4dcd2711af9f6e5a unknown_commands=0
2026-12-03 18:17:57 UTC  DONE  all conditions hold
```
