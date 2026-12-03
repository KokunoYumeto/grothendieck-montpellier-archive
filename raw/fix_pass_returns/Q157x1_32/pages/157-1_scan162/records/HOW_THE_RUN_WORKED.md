# How the run worked: Q157x1_32_157-1_162

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_32_157-1_162

Page: cote 157-1, scan 162. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 1 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:59 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=17
2026-12-03 15:37:28 UTC  CROP  P02 P02_c01.jpg scan_box=402,169,516,266 size=700x596
2026-12-03 15:37:28 UTC  CROP  P03 P03_c01.jpg scan_box=465,346,583,426 size=700x475
2026-12-03 15:37:29 UTC  CROP  P07 P07_c01.jpg scan_box=513,548,904,669 size=700x217
2026-12-03 15:37:29 UTC  CROP  P10 P10_c01.jpg scan_box=768,715,1397,903 size=700x209
2026-12-03 15:37:29 UTC  CROP  P11 P11_c01.jpg scan_box=786,795,1619,945 size=700x126
2026-12-03 15:37:30 UTC  CROP  P15 P15_c01.jpg scan_box=671,1418,931,1593 size=700x471
2026-12-03 15:37:30 UTC  CROP  P15 P15_c02.jpg scan_box=685,1561,900,1671 size=700x358
2026-12-03 15:37:30 UTC  CROP  P16 P16_c01.jpg scan_box=404,1780,568,1848 size=700x290
2026-12-03 15:37:30 UTC  CROP  P17 P17_c01.jpg scan_box=1082,1989,1300,2100 size=700x356
2026-12-03 15:37:31 UTC  CROP  P18 P18_c01.jpg scan_box=13,797,376,1170 size=681x700
2026-12-03 15:37:31 UTC  CROP  P19 P19_c01.jpg scan_box=1178,841,1646,1147 size=700x458 on=G02
2026-12-03 15:38:09 UTC  CROP  P17 P17_c02.jpg scan_box=386,2047,1121,2351 size=700x290 on=page.jpg
2026-12-03 15:38:48 UTC  READINGS  places=10 letters=10 seen_sha256=fe852079de5c730bf007b9b31f143bc361fcec28b68f6e30b62b50f710778aff
2026-12-03 15:41:05 UTC  CROP  X01 X01_c01.jpg scan_box=1398,73,1601,154 size=700x279 on=G01
2026-12-03 15:42:25 UTC  APPLY  places=10 changed=10 page_sha256=8bcfe280f16897d335aaed890a2a5a8fd22887e5b7d581f85747269c20225bc2 answers_sha256=e68c8fcf8bc65788a3dd7f654e6f22df51c20d4a4fe0fa4dec5cc677ce8d65e1 unknown_commands=0
2026-12-03 15:42:25 UTC  DONE  all conditions hold
2026-12-03 15:57:42 UTC  DONE  all conditions hold
```
