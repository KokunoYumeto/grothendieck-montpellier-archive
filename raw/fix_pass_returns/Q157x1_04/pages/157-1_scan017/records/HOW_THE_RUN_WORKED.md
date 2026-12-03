# How the run worked: Q157x1_04_157-1_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_04_157-1_017

Page: cote 157-1, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 18:13:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:08:25 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=11
2026-12-03 18:09:24 UTC  CROP  P02 P02_c01.jpg scan_box=635,268,794,365 size=700x427
2026-12-03 18:09:24 UTC  CROP  P03 P03_c01.jpg scan_box=739,397,990,467 size=700x195
2026-12-03 18:09:24 UTC  CROP  P04 P04_c01.jpg scan_box=1095,462,1185,532 size=700x544
2026-12-03 18:09:24 UTC  CROP  P05 P05_c01.jpg scan_box=904,528,1141,610 size=700x242
2026-12-03 18:09:24 UTC  CROP  P06 P06_c01.jpg scan_box=1365,590,1545,653 size=700x245
2026-12-03 18:09:24 UTC  CROP  P08 P08_c01.jpg scan_box=865,1303,1005,1403 size=700x500
2026-12-03 18:09:25 UTC  CROP  P08 P08_c02.jpg scan_box=1215,1276,1345,1378 size=700x549
2026-12-03 18:09:25 UTC  CROP  P12 P12_c01.jpg scan_box=11,1597,436,2057 size=647x700 on=page.jpg
2026-12-03 18:09:25 UTC  CROP  P12 P12_c02.jpg scan_box=259,1349,688,1769 size=700x685 on=page.jpg
2026-12-03 18:09:25 UTC  CROP  P13 P13_c01.jpg scan_box=11,1920,444,2312 size=700x634 on=page.jpg
2026-12-03 18:09:25 UTC  CROP  P13 P13_c02.jpg scan_box=303,1761,736,2084 size=700x522 on=page.jpg
2026-12-03 18:10:43 UTC  READINGS  places=8 letters=8 seen_sha256=bef08500ccda82e7a035ab16deff68ae91df3a2c4328221c2ebfd6b37e91fcad
2026-12-03 18:11:44 UTC  CROP  X01 X01_c01.jpg scan_box=801,731,949,788 size=700x270 on=G02
2026-12-03 18:11:44 UTC  CROP  X02 X02_c01.jpg scan_box=828,903,949,953 size=700x289 on=G02
2026-12-03 18:13:15 UTC  APPLY  places=8 changed=9 page_sha256=07a44f5f29d4953c7acd5e75f296e4ecdb39c3b11a1fe2e2ad7ca212b85546b3 answers_sha256=9bf2d48606ba6f979248d5193d88abcd78dc47c79282dbd48f9cef440abec7f5 unknown_commands=0
2026-12-03 18:13:15 UTC  DONE  all conditions hold
```
