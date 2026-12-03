# How the run worked: Q57_42_57_313

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_42_57_313

Page: cote 57, scan 313. Written by tools/done.py from out/progress.log, 2026-12-03 18:18:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:14:33 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=20
2026-12-03 18:15:23 UTC  CROP  P01 P01_c01.jpg scan_box=256,89,474,177 size=700x283
2026-12-03 18:15:24 UTC  CROP  P04 P04_c01.jpg scan_box=884,208,1147,295 size=700x232
2026-12-03 18:15:24 UTC  CROP  P07 P07_c01.jpg scan_box=351,359,513,447 size=700x380
2026-12-03 18:15:24 UTC  CROP  P08 P08_c01.jpg scan_box=489,599,1159,668 size=700x72
2026-12-03 18:15:24 UTC  CROP  P11 P11_c01.jpg scan_box=1183,771,1276,836 size=700x489
2026-12-03 18:15:24 UTC  CROP  P13 P13_c01.jpg scan_box=294,904,482,981 size=700x287
2026-12-03 18:15:24 UTC  CROP  P14 P14_c01.jpg scan_box=751,906,872,985 size=700x457
2026-12-03 18:15:25 UTC  CROP  P15 P15_c01.jpg scan_box=275,1030,549,1139 size=700x278
2026-12-03 18:15:25 UTC  CROP  P16 P16_c01.jpg scan_box=876,1140,1116,1240 size=700x292
2026-12-03 18:15:25 UTC  CROP  P16 P16_c02.jpg scan_box=1141,1152,1454,1245 size=700x208
2026-12-03 18:15:25 UTC  CROP  P21 P21_c01.jpg scan_box=1401,601,1675,759 size=700x404 on=G02
2026-12-03 18:16:31 UTC  READINGS  places=11 letters=22 seen_sha256=f4013f534f9ea3018bfdaf65d1db4fe1ab4a2c8878a62c8b830692374770a156
2026-12-03 18:17:48 UTC  CROP  P08 P08_c02.jpg scan_box=680,605,800,659 size=700x315
2026-12-03 18:17:48 UTC  CROP  P09 P09_c01.jpg scan_box=967,610,1121,668 size=700x264
2026-12-03 18:18:31 UTC  APPLY  places=11 changed=3 page_sha256=0d65a888243e1cd905d5c96f688ab8a33536c65c827e0a634041baee02cc29b5 answers_sha256=33b18130a22431fa3e663d99e18cd362e251ffc4eea61b0c6c8c0accc26a48cc unknown_commands=0
2026-12-03 18:18:31 UTC  DONE  all conditions hold
```
