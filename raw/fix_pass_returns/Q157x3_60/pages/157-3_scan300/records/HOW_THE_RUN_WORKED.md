# How the run worked: Q157x3_60_157-3_300

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_60_157-3_300

Page: cote 157-3, scan 300. Written by tools/done.py from out/progress.log, 2026-12-03 17:16:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 8 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |

Changed without a close-up: P21 (none (G03 x0.64)).

## The log

```
2026-12-03 17:11:53 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=21
2026-12-03 17:13:02 UTC  CROP  P04 P04_c01.jpg scan_box=973,690,1288,797 size=700x238
2026-12-03 17:13:02 UTC  CROP  P11 P11_c01.jpg scan_box=578,1388,838,1470 size=700x221
2026-12-03 17:13:03 UTC  CROP  P13 P13_c01.jpg scan_box=230,1598,550,1707 size=700x238
2026-12-03 17:13:03 UTC  CROP  P14 P14_c01.jpg scan_box=623,1568,939,1687 size=700x264
2026-12-03 17:13:03 UTC  CROP  P16 P16_c01.jpg scan_box=1242,1729,1338,1813 size=700x612
2026-12-03 17:13:03 UTC  CROP  P17 P17_c01.jpg scan_box=550,1875,957,2001 size=700x217
2026-12-03 17:13:03 UTC  CROP  P17 P17_c02.jpg scan_box=969,1832,1497,1943 size=700x147
2026-12-03 17:13:04 UTC  CROP  P19 P19_c01.jpg scan_box=597,2055,889,2190 size=700x324
2026-12-03 17:13:04 UTC  CROP  X01 X01_c01.jpg scan_box=375,94,723,352 size=700x519 on=G01
2026-12-03 17:13:04 UTC  CROP  X01 X01_c02.jpg scan_box=681,86,1166,377 size=700x420 on=G01
2026-12-03 17:13:04 UTC  CROP  X02 X02_c01.jpg scan_box=441,1150,723,1231 size=700x201 on=G02
2026-12-03 17:13:04 UTC  CROP  X03 X03_c01.jpg scan_box=947,1337,1346,1439 size=700x179 on=G03
2026-12-03 17:14:47 UTC  READINGS  places=8 letters=8 seen_sha256=8dac99f909c4fe32af1db37f1ec187ba45f6d5340b8d64bc51d38b0d637b3309
2026-12-03 17:16:40 UTC  APPLY  places=8 changed=11 page_sha256=3932ab86eb115e283af69c6f492ae681d9350e4a6c68054dfffa42c2553e3870 answers_sha256=6d5628e03876af8d7fe0ca1b437a28844e9ab8c79fea035076bc9cb561a86078 unknown_commands=0
2026-12-03 17:16:40 UTC  DONE  all conditions hold
```
