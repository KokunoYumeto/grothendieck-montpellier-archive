# How the run worked: Q34_07_34_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_07_34_077

Page: cote 34, scan 77. Written by tools/done.py from out/progress.log, 2026-12-03 14:56:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: X01 (none (G02 x0.97)).

## The log

```
2026-12-03 14:51:37 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=23
2026-12-03 14:52:46 UTC  CROP  P01 P01_c01.jpg scan_box=1019,16,1330,224 size=700x468
2026-12-03 14:52:46 UTC  CROP  P01 P01_c02.jpg scan_box=436,105,637,204 size=700x345
2026-12-03 14:52:46 UTC  CROP  P01 P01_c03.jpg scan_box=451,261,643,354 size=700x339
2026-12-03 14:52:46 UTC  CROP  P06 P06_c01.jpg scan_box=261,769,693,835 size=700x107
2026-12-03 14:52:47 UTC  CROP  P07 P07_c01.jpg scan_box=267,882,733,974 size=700x138
2026-12-03 14:52:47 UTC  CROP  P08 P08_c01.jpg scan_box=1052,1031,1183,1105 size=700x395
2026-12-03 14:52:47 UTC  CROP  P10 P10_c01.jpg scan_box=1262,1109,1599,1191 size=700x170
2026-12-03 14:52:47 UTC  CROP  P11 P11_c01.jpg scan_box=527,1215,647,1308 size=700x542
2026-12-03 14:52:47 UTC  CROP  P13 P13_c01.jpg scan_box=719,1478,1241,1555 size=700x103
2026-12-03 14:52:48 UTC  CROP  P14 P14_c01.jpg scan_box=1230,1546,1450,1633 size=700x277
2026-12-03 14:52:48 UTC  CROP  P15 P15_c01.jpg scan_box=292,1803,493,1854 size=700x178
2026-12-03 14:52:48 UTC  CROP  P16 P16_c01.jpg scan_box=605,1746,1178,1845 size=700x121
2026-12-03 14:52:48 UTC  CROP  P18 P18_c01.jpg scan_box=615,1844,956,1927 size=700x170
2026-12-03 14:52:48 UTC  CROP  P19 P19_c01.jpg scan_box=572,1945,661,2011 size=700x519
2026-12-03 14:54:03 UTC  READINGS  places=12 letters=23 seen_sha256=04482ecc93f2e29c4ecab7777bbafc3607ef9674a3bc89801a2be0a45fded04b
2026-12-03 14:56:57 UTC  APPLY  places=12 changed=7 page_sha256=db3327dd30deb825db94aee73e86490f1356dfacf5a1309c092d5999f78629bd answers_sha256=4ee4b1109a886be3dbb37949fd49632db00eeab9f73b6c6240d63032000f1bf9 unknown_commands=0
2026-12-03 14:56:57 UTC  DONE  all conditions hold
```
