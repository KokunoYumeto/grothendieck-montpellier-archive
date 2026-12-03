# How the run worked: Q157x5_13_157-5_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_13_157-5_067

Page: cote 157-5, scan 67. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:31 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=31
2026-12-03 15:47:16 UTC  CROP  P03 P03_c01.jpg scan_box=254,207,489,280 size=700x217
2026-12-03 15:47:17 UTC  CROP  P08 P08_c01.jpg scan_box=699,484,1073,588 size=700x195
2026-12-03 15:47:17 UTC  CROP  P11 P11_c01.jpg scan_box=1248,788,1585,881 size=700x193
2026-12-03 15:47:17 UTC  CROP  P18 P18_c01.jpg scan_box=267,1351,591,1452 size=700x218
2026-12-03 15:47:17 UTC  CROP  P21 P21_c01.jpg scan_box=675,1531,962,1629 size=700x239
2026-12-03 15:47:18 UTC  CROP  P22 P22_c01.jpg scan_box=1053,1499,1422,1579 size=700x152
2026-12-03 15:47:18 UTC  CROP  P23 P23_c01.jpg scan_box=308,1667,572,1766 size=700x262
2026-12-03 15:47:18 UTC  CROP  P27 P27_c01.jpg scan_box=321,1861,594,1953 size=700x236
2026-12-03 15:47:18 UTC  CROP  P31 P31_c01.jpg scan_box=1011,2212,1153,2295 size=700x409
2026-12-03 15:47:19 UTC  CROP  X01 X01_c01.jpg scan_box=1431,854,1582,927 size=700x338 on=G02
2026-12-03 15:47:19 UTC  CROP  X02 X02_c01.jpg scan_box=1381,1110,1594,1197 size=700x286 on=G02
2026-12-03 15:48:06 UTC  READINGS  places=9 letters=9 seen_sha256=bee6989937eb6c1e1d832384a5ff8b76b8f9f942cf78b2f6403d314c9bf1735a
2026-12-03 15:48:42 UTC  CROP  X03 X03_c01.jpg scan_box=680,1212,1022,1314 size=700x209 on=G03
2026-12-03 15:48:43 UTC  CROP  X04 X04_c01.jpg scan_box=610,1448,858,1532 size=700x237 on=G03
2026-12-03 15:48:43 UTC  CROP  X05 X05_c01.jpg scan_box=588,1653,791,1714 size=700x210 on=G04
2026-12-03 15:49:31 UTC  APPLY  places=9 changed=10 page_sha256=7edbb08eda9b25d338896acbc2f041ce1b8575f004033c103d235ac295491545 answers_sha256=d7dd6a8d4a63b27724a85310937872e6c2cbbed2f3514a8d5c004485b7bc7835 unknown_commands=0
2026-12-03 15:49:31 UTC  DONE  all conditions hold
2026-12-03 16:06:29 UTC  DONE  all conditions hold
```
