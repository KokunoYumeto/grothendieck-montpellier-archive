# How the run worked: FIXA116_69_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA116_69_013

Page: cote 69, scan 13. Written by tools/done.py from out/progress.log, 2026-12-01 11:07:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:59:54 UTC  PLACES  places=22 pictures=2 his=0 placed_by_map=0
2026-12-01 11:02:46 UTC  CROP  P01 P01_c01.jpg scan_box=825,17,912,80 size=700x507
2026-12-01 11:02:46 UTC  CROP  P02 P02_c01.jpg scan_box=1181,59,1251,121 size=700x620
2026-12-01 11:02:47 UTC  CROP  P03 P03_c01.jpg scan_box=1245,25,1595,128 size=700x206
2026-12-01 11:02:47 UTC  CROP  P04 P04_c01.jpg scan_box=589,128,829,208 size=700x233
2026-12-01 11:02:47 UTC  CROP  P05 P05_c01.jpg scan_box=1532,154,1628,231 size=700x561
2026-12-01 11:02:48 UTC  CROP  P07 P07_c01.jpg scan_box=296,304,454,379 size=700x332
2026-12-01 11:02:48 UTC  CROP  P08 P08_c01.jpg scan_box=733,298,878,370 size=700x348
2026-12-01 11:02:48 UTC  CROP  P09 P09_c01.jpg scan_box=1328,326,1418,383 size=700x443
2026-12-01 11:02:48 UTC  CROP  P10 P10_c01.jpg scan_box=1412,336,1657,402 size=700x189
2026-12-01 11:02:49 UTC  CROP  P11 P11_c01.jpg scan_box=496,382,569,438 size=700x537
2026-12-01 11:02:49 UTC  CROP  P12 P12_c01.jpg scan_box=1167,369,1394,458 size=700x274
2026-12-01 11:02:49 UTC  CROP  P13 P13_c01.jpg scan_box=418,454,509,508 size=700x415
2026-12-01 11:02:50 UTC  CROP  P14 P14_c01.jpg scan_box=1017,440,1153,513 size=700x376
2026-12-01 11:02:50 UTC  CROP  P17 P17_c01.jpg scan_box=580,604,1044,682 size=700x118
2026-12-01 11:02:50 UTC  CROP  P18 P18_c01.jpg scan_box=948,695,1082,762 size=700x350
2026-12-01 11:02:50 UTC  CROP  P19 P19_c01.jpg scan_box=1118,708,1185,756 size=700x501
2026-12-01 11:02:51 UTC  CROP  P20 P20_c01.jpg scan_box=783,778,939,852 size=700x332
2026-12-01 11:02:51 UTC  CROP  P21 P21_c01.jpg scan_box=284,978,497,1030 size=700x171 on=page.jpg
2026-12-01 11:02:51 UTC  CROP  P22 P22_c01.jpg scan_box=276,1018,665,1086 size=700x122 on=page.jpg
2026-12-01 11:05:46 UTC  READINGS  places=22 letters=33 seen_sha256=35a0856e8299d9f42733962c36d51fdd69f1d32a20ab409299faf565d7703536
2026-12-01 11:06:24 UTC  CROP  P05 P05_c02.jpg scan_box=1522,147,1626,230 size=700x559
2026-12-01 11:06:25 UTC  CROP  P12 P12_c02.jpg scan_box=1216,375,1388,455 size=700x326
2026-12-01 11:06:25 UTC  CROP  P16 P16_c01.jpg scan_box=825,519,1114,589 size=700x170
2026-12-01 11:06:25 UTC  CROP  P19 P19_c02.jpg scan_box=1133,714,1178,756 size=700x653
2026-12-01 11:06:25 UTC  CROP  P21 P21_c02.jpg scan_box=292,978,497,1046 size=700x232 on=page.jpg
2026-12-01 11:07:24 UTC  APPLY  places=22 changed=5 page_sha256=7f05b019504b5d0155aa36d921d1ff62356355f64ce2b6b94b8317c19d67a649 answers_sha256=5e90f942720812e1e875a26f571f01e6de0f1137605f270219ef88527395ca7e unknown_commands=0
2026-12-01 11:07:51 UTC  DONE  all conditions hold
```
