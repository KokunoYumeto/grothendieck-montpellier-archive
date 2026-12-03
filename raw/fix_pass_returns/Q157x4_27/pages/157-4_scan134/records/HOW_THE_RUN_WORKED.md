# How the run worked: Q157x4_27_157-4_134

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_27_157-4_134

Page: cote 157-4, scan 134. Written by tools/done.py from out/progress.log, 2026-12-03 20:17:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:08:47 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=13
2026-12-03 20:09:06 UTC  CROP  P02 P02_c01.jpg scan_box=917,350,1144,452 size=700x315
2026-12-03 20:09:06 UTC  CROP  P04 P04_c01.jpg scan_box=1177,410,1297,499 size=700x519
2026-12-03 20:09:06 UTC  CROP  P05 P05_c01.jpg scan_box=349,561,492,638 size=700x377
2026-12-03 20:09:06 UTC  CROP  P06 P06_c01.jpg scan_box=703,529,880,621 size=700x364
2026-12-03 20:09:06 UTC  CROP  P07 P07_c01.jpg scan_box=469,692,798,803 size=700x236
2026-12-03 20:09:06 UTC  CROP  P08 P08_c01.jpg scan_box=627,879,1145,1033 size=700x208
2026-12-03 20:09:07 UTC  CROP  P08 P08_c02.jpg scan_box=1100,789,1647,1001 size=700x271
2026-12-03 20:09:07 UTC  CROP  P08 P08_c03.jpg scan_box=637,999,1096,1166 size=700x255
2026-12-03 20:09:07 UTC  CROP  P10 P10_c01.jpg scan_box=330,1235,672,1348 size=700x231
2026-12-03 20:09:07 UTC  CROP  P11 P11_c01.jpg scan_box=940,1259,1133,1380 size=700x439
2026-12-03 20:09:07 UTC  CROP  P12 P12_c01.jpg scan_box=531,1441,775,1545 size=700x298
2026-12-03 20:09:07 UTC  CROP  P13 P13_c01.jpg scan_box=1026,1865,1473,2047 size=700x285
2026-12-03 20:09:07 UTC  CROP  P13 P13_c02.jpg scan_box=937,2201,1575,2347 size=700x160
2026-12-03 20:09:07 UTC  CROP  P14 P14_c01.jpg scan_box=15,829,439,1539 size=418x700
2026-12-03 20:09:07 UTC  CROP  P16 P16_c01.jpg scan_box=43,2014,595,2349 size=700x425
2026-12-03 20:11:00 UTC  READINGS  places=12 letters=12 seen_sha256=8f11a44f0549b062847797369c6fa84f01055f30b4143ea50f96c913ba11502b
2026-12-03 20:11:12 UTC  CROP-REFUSED  P08 used=15 cap=15
2026-12-03 20:11:54 UTC  APPLY  places=12 changed=8 page_sha256=f46755323d03fb35037da765aabd45ea1bca6fa19bf009c2c4dfde781ff99ec3 answers_sha256=8e6e076cfde85db9f514ca665dde6a94a213f780601d9a517e4d07ea02c74a13 unknown_commands=1
2026-12-03 20:11:54 UTC  DONE  all conditions hold
2026-12-03 20:17:58 UTC  DONE  all conditions hold
```
