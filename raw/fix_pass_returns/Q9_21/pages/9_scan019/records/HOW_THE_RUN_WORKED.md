# How the run worked: Q9_21_9_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_21_9_019

Page: cote 9, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 08:52:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:33:59 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=19
2026-12-03 08:35:05 UTC  CROP  P02 P02_c01.jpg scan_box=576,287,680,371 size=700x565
2026-12-03 08:35:05 UTC  CROP  P03 P03_c01.jpg scan_box=830,415,938,489 size=700x480
2026-12-03 08:35:05 UTC  CROP  P04 P04_c01.jpg scan_box=520,523,946,658 size=700x222
2026-12-03 08:35:05 UTC  CROP  P04 P04_c02.jpg scan_box=1048,523,1518,658 size=700x201
2026-12-03 08:35:05 UTC  CROP  P05 P05_c01.jpg scan_box=400,694,506,785 size=700x601
2026-12-03 08:35:06 UTC  CROP  P06 P06_c01.jpg scan_box=571,689,685,785 size=700x589
2026-12-03 08:35:06 UTC  CROP  P08 P08_c01.jpg scan_box=1254,629,1710,766 size=700x210
2026-12-03 08:35:06 UTC  CROP  P09 P09_c01.jpg scan_box=877,785,1068,872 size=700x319
2026-12-03 08:35:06 UTC  CROP  P11 P11_c01.jpg scan_box=554,1001,877,1116 size=700x249
2026-12-03 08:35:06 UTC  CROP  P11 P11_c02.jpg scan_box=938,994,1620,1119 size=700x128
2026-12-03 08:35:06 UTC  CROP  P11 P11_c03.jpg scan_box=209,1138,728,1254 size=700x156
2026-12-03 08:35:07 UTC  CROP  P11 P11_c04.jpg scan_box=784,1139,1104,1248 size=700x238
2026-12-03 08:35:07 UTC  CROP  P12 P12_c01.jpg scan_box=491,1255,974,1470 size=700x312
2026-12-03 08:35:07 UTC  CROP  P13 P13_c01.jpg scan_box=455,1547,832,1663 size=700x215
2026-12-03 08:35:07 UTC  CROP  P13 P13_c02.jpg scan_box=1081,1526,1273,1661 size=700x492
2026-12-03 08:35:07 UTC  CROP  P13 P13_c03.jpg scan_box=463,1663,1044,1778 size=700x139
2026-12-03 08:35:07 UTC  CROP  P15 P15_c01.jpg scan_box=253,2049,508,2158 size=700x299
2026-12-03 08:35:07 UTC  CROP  P17 P17_c01.jpg scan_box=627,2114,1059,2206 size=700x149
2026-12-03 08:35:08 UTC  CROP  P19 P19_c01.jpg scan_box=1348,2177,1662,2250 size=700x163
2026-12-03 08:36:13 UTC  READINGS  places=17 letters=33 seen_sha256=887a7cf88a89397d919a95bd5c35ee381a94716c29e4e5ac72e3b957b98d8c00
2026-12-03 08:36:37 UTC  CROP  P11 P11_c05.jpg scan_box=940,1008,1168,1107 size=700x304
2026-12-03 08:36:37 UTC  CROP  P19 P19_c02.jpg scan_box=1411,2182,1536,2230 size=700x269
2026-12-03 08:38:27 UTC  APPLY  places=17 changed=9 page_sha256=d5cb4061b42c606f72aec2e175c677c5f9d8f5b440c97cc874ed700804cc07dc answers_sha256=eb0b7468d29f7490f11e25ad27cb51ab6676fa4e0805755d027b879d8d12af6f unknown_commands=0
2026-12-03 08:38:27 UTC  DONE  all conditions hold
2026-12-03 08:52:02 UTC  DONE  all conditions hold
```
