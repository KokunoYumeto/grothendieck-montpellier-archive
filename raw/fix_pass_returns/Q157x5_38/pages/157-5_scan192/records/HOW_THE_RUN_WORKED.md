# How the run worked: Q157x5_38_157-5_192

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_38_157-5_192

Page: cote 157-5, scan 192. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:39 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=21
2026-12-03 15:54:21 UTC  CROP  P01 P01_c01.jpg scan_box=561,193,797,389 size=700x581
2026-12-03 15:54:22 UTC  CROP  P01 P01_c02.jpg scan_box=862,264,1101,348 size=700x246
2026-12-03 15:54:22 UTC  CROP  P07 P07_c01.jpg scan_box=1447,739,1616,818 size=700x327 on=G01
2026-12-03 15:54:23 UTC  CROP  P11 P11_c01.jpg scan_box=1148,885,1314,999 size=700x481
2026-12-03 15:54:23 UTC  CROP  P12 P12_c01.jpg scan_box=1406,859,1570,987 size=700x546
2026-12-03 15:54:24 UTC  CROP  P13 P13_c01.jpg scan_box=468,1127,613,1262 size=700x652 on=G03
2026-12-03 15:54:24 UTC  CROP  P13 P13_c02.jpg scan_box=659,1175,1031,1300 size=700x235 on=G03
2026-12-03 15:54:25 UTC  CROP  P14 P14_c01.jpg scan_box=922,1348,1134,1431 size=700x274 on=G03
2026-12-03 15:54:25 UTC  CROP  P15 P15_c01.jpg scan_box=728,1454,873,1557 size=700x497 on=G03
2026-12-03 15:54:26 UTC  CROP  P19 P19_c01.jpg scan_box=964,1725,1593,1823 size=700x109 on=G03
2026-12-03 15:54:26 UTC  CROP  P21 P21_c01.jpg scan_box=491,2188,944,2301 size=700x175
2026-12-03 15:54:27 UTC  CROP  P22 P22_c01.jpg scan_box=12,571,427,1042 size=617x700 on=G02
2026-12-03 15:54:27 UTC  CROP  P23 P23_c01.jpg scan_box=6,893,300,1226 size=618x700 on=G02
2026-12-03 15:56:48 UTC  READINGS  places=11 letters=11 seen_sha256=decd0eae6e164ae8e92c2d881622c85bf438514a67bac41b613f2da6a531a550
2026-12-03 15:57:42 UTC  CROP-REFUSED  P23 used=13 cap=13
2026-12-03 15:59:15 UTC  CROP  P03 P03_c01.jpg scan_box=686,512,793,574 size=700x406
2026-12-03 16:00:36 UTC  APPLY  places=11 changed=9 page_sha256=c57e5fe7eb5c837008fe94e04ce5ab0a3fe30ddd33217cd8776df2400edea588 answers_sha256=22a388ba9c2a6c536d34e6224a52169c0af858e318ae90f7d41e38433f33a161 unknown_commands=0
2026-12-03 16:00:36 UTC  DONE  all conditions hold
```
