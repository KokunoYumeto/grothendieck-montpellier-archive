# How the run worked: Q157x3_13_157-3_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_13_157-3_064

Page: cote 157-3, scan 64. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:43 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=40
2026-12-03 15:35:59 UTC  CROP  P10 P10_c01.jpg scan_box=1586,804,1663,926 size=442x700
2026-12-03 15:35:59 UTC  CROP  P11 P11_c01.jpg scan_box=974,904,1455,988 size=700x122
2026-12-03 15:36:00 UTC  CROP  P14 P14_c01.jpg scan_box=611,1133,856,1197 size=700x183
2026-12-03 15:36:00 UTC  CROP  P16 P16_c01.jpg scan_box=501,1574,743,1662 size=700x255
2026-12-03 15:36:00 UTC  CROP  P20 P20_c01.jpg scan_box=362,1802,450,1876 size=700x589 on=G03
2026-12-03 15:36:01 UTC  CROP  P30 P30_c01.jpg scan_box=371,2067,443,2158 size=554x700
2026-12-03 15:36:01 UTC  CROP  P31 P31_c01.jpg scan_box=568,2050,774,2131 size=700x275
2026-12-03 15:36:02 UTC  CROP  P33 P33_c01.jpg scan_box=1324,2094,1571,2172 size=700x221
2026-12-03 15:36:03 UTC  CROP  P34 P34_c01.jpg scan_box=373,2193,450,2275 size=657x700
2026-12-03 15:36:03 UTC  CROP  P39 P39_c01.jpg scan_box=828,2201,970,2276 size=700x370
2026-12-03 15:36:04 UTC  CROP  P42 P42_c01.jpg scan_box=11,725,455,1267 size=573x700 on=page.jpg
2026-12-03 15:37:27 UTC  READINGS  places=11 letters=11 seen_sha256=e679cf34bd2c11259a10a2b0921ba6eca92259620b4e93ab87fcb42eca8b1421
2026-12-03 15:39:13 UTC  CROP  X01 X01_c01.jpg scan_box=1211,767,1509,854 size=700x204 on=G02
2026-12-03 15:39:13 UTC  CROP  P42 P42_c02.jpg scan_box=51,936,247,1124 size=700x671 on=page.jpg
2026-12-03 15:40:06 UTC  CROP  X02 X02_c01.jpg scan_box=459,1673,733,1767 size=700x240 on=G03
2026-12-03 15:40:07 UTC  CROP  X03 X03_c01.jpg scan_box=1059,2182,1184,2262 size=700x448 on=G03
2026-12-03 15:40:07 UTC  CROP  P26 P26_c01.jpg scan_box=1208,1882,1285,1979 size=556x700
2026-12-03 15:40:07 UTC  CROP  P28 P28_c01.jpg scan_box=384,2006,462,2077 size=700x637
2026-12-03 15:42:32 UTC  APPLY  places=11 changed=10 page_sha256=a80a0c123926004d7b3528e45e9e9340824f05bed217280c6c3b9cfaa5a48e28 answers_sha256=e33603aed1c01c710e884e80458064164ae086a560e4cbde024796c26ad155fc unknown_commands=0
2026-12-03 15:42:32 UTC  DONE  all conditions hold
2026-12-03 16:03:13 UTC  DONE  all conditions hold
```
