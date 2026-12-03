# How the run worked: Q157x2_56_157-2_280

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_56_157-2_280

Page: cote 157-2, scan 280. Written by tools/done.py from out/progress.log, 2026-12-03 18:27:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:21:33 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=20
2026-12-03 18:22:58 UTC  CROP  P01 P01_c01.jpg scan_box=359,135,506,207 size=700x343
2026-12-03 18:22:58 UTC  CROP  P02 P02_c01.jpg scan_box=535,138,751,208 size=700x227
2026-12-03 18:22:58 UTC  CROP  P09 P09_c01.jpg scan_box=606,881,1150,939 size=700x75
2026-12-03 18:22:58 UTC  CROP  P10 P10_c01.jpg scan_box=718,1019,847,1111 size=700x499
2026-12-03 18:22:58 UTC  CROP  P12 P12_c01.jpg scan_box=252,1375,415,1458 size=700x356
2026-12-03 18:22:58 UTC  CROP  P13 P13_c01.jpg scan_box=1272,1379,1591,1476 size=700x213
2026-12-03 18:22:59 UTC  CROP  P14 P14_c01.jpg scan_box=877,1530,1540,1627 size=700x102
2026-12-03 18:22:59 UTC  CROP  P15 P15_c01.jpg scan_box=528,1658,741,1747 size=700x292
2026-12-03 18:22:59 UTC  CROP  P19 P19_c01.jpg scan_box=729,2076,1268,2178 size=700x132 on=G05
2026-12-03 18:22:59 UTC  CROP  P20 P20_c01.jpg scan_box=501,2209,918,2340 size=700x220
2026-12-03 18:22:59 UTC  CROP  P20 P20_c02.jpg scan_box=1217,2162,1573,2263 size=700x199
2026-12-03 18:22:59 UTC  CROP  X01 X01_c01.jpg scan_box=715,313,813,389 size=700x543 on=G01
2026-12-03 18:23:00 UTC  CROP  X02 X02_c01.jpg scan_box=748,804,893,878 size=700x357 on=G02
2026-12-03 18:24:38 UTC  READINGS  places=10 letters=10 seen_sha256=697b32549494f4469c42c1f54a5eccf3a7e0433029a0c0b1d896f4d692ca34dc
2026-12-03 18:25:48 UTC  CROP  P11 P11_c01.jpg scan_box=1054,1247,1383,1337 size=700x191
2026-12-03 18:27:01 UTC  APPLY  places=10 changed=9 page_sha256=6e64d9ae988e9493eede53f2ad64955de2c015285f522bdb4d2c2df7697e5fa7 answers_sha256=c5fdd4f9951ce69ddfc5da61958994667ef07896aab3ad26f0e75a6a412bf585 unknown_commands=0
2026-12-03 18:27:01 UTC  DONE  all conditions hold
```
