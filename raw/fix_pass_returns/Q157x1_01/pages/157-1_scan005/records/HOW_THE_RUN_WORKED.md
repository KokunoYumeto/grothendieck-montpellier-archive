# How the run worked: Q157x1_01_157-1_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_01_157-1_005

Page: cote 157-1, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 1 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:55:04 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=20
2026-12-03 15:56:36 UTC  CROP  P01 P01_c01.jpg scan_box=196,45,375,121 size=700x297
2026-12-03 15:56:36 UTC  CROP  P10 P10_c01.jpg scan_box=357,745,590,820 size=700x225
2026-12-03 15:56:37 UTC  CROP  P05 P05_c01.jpg scan_box=1242,354,1438,430 size=700x271
2026-12-03 15:56:37 UTC  CROP  P09 P09_c01.jpg scan_box=1477,565,1540,640 size=588x700
2026-12-03 15:56:37 UTC  CROP  P11 P11_c01.jpg scan_box=519,812,668,900 size=700x413
2026-12-03 15:56:37 UTC  CROP  P12 P12_c01.jpg scan_box=952,778,1046,854 size=700x566
2026-12-03 15:56:38 UTC  CROP  P13 P13_c01.jpg scan_box=561,1080,689,1183 size=700x563
2026-12-03 15:56:38 UTC  CROP  P13 P13_c02.jpg scan_box=875,1085,1015,1161 size=700x380
2026-12-03 15:56:38 UTC  CROP  P14 P14_c01.jpg scan_box=635,1422,759,1521 size=700x559
2026-12-03 15:56:38 UTC  CROP  P14 P14_c02.jpg scan_box=953,1414,1090,1495 size=700x414
2026-12-03 15:56:38 UTC  CROP  P15 P15_c01.jpg scan_box=889,1722,1010,1804 size=700x474
2026-12-03 15:56:39 UTC  CROP  P15 P15_c02.jpg scan_box=642,1880,804,1991 size=700x480
2026-12-03 15:56:39 UTC  CROP  P16 P16_c01.jpg scan_box=242,1850,316,1917 size=700x634
2026-12-03 15:56:39 UTC  CROP  P20 P20_c01.jpg scan_box=610,2173,775,2262 size=700x378
2026-12-03 15:56:48 UTC  CROP  P06 P06_c01.jpg scan_box=398,480,459,565 size=502x700
2026-12-03 15:58:11 UTC  READINGS  places=10 letters=10 seen_sha256=c10cd7757b5eacb14879851ff718d045ef01cf9b639b430ae457c51521068e5b
2026-12-03 16:00:43 UTC  CROP-REFUSED  P20 used=15 cap=14
2026-12-03 16:00:43 UTC  CROP  X01 X01_c01.jpg scan_box=751,743,833,806 size=700x538 on=G02
2026-12-03 16:00:44 UTC  CROP  X02 X02_c01.jpg scan_box=955,434,1071,519 size=700x513 on=G02
2026-12-03 16:02:42 UTC  APPLY  places=10 changed=10 page_sha256=9acb01e9288a29d15bc0e1d6323549b997500ee81e6dbcf66bd6d3b510f88ddd answers_sha256=0bd594363d0a103b48baa8669e8d8e7f12ba33414ac5dc439e6f7b2c912aaaee unknown_commands=0
2026-12-03 16:02:42 UTC  DONE  all conditions hold
```
