# How the run worked: Q156x7_09_156-7_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_09_156-7_050

Page: cote 156-7, scan 50. Written by tools/done.py from out/progress.log, 2026-12-03 08:54:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:46:39 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=24
2026-12-03 08:47:59 UTC  CROP  P01 P01_c01.jpg scan_box=389,136,506,235 size=700x592
2026-12-03 08:47:59 UTC  CROP  P08 P08_c01.jpg scan_box=635,446,1398,577 size=700x120 on=G02
2026-12-03 08:47:59 UTC  CROP  P10 P10_c01.jpg scan_box=1012,608,1168,701 size=700x417
2026-12-03 08:47:59 UTC  CROP  P11 P11_c01.jpg scan_box=991,782,1384,882 size=700x178
2026-12-03 08:48:00 UTC  CROP  P12 P12_c01.jpg scan_box=1483,898,1595,980 size=700x512
2026-12-03 08:48:00 UTC  CROP  P13 P13_c01.jpg scan_box=913,1012,1580,1098 size=700x90 on=G03
2026-12-03 08:48:00 UTC  CROP  P14 P14_c01.jpg scan_box=1522,1124,1667,1211 size=700x420
2026-12-03 08:48:00 UTC  CROP  P17 P17_c01.jpg scan_box=486,1678,578,1810 size=488x700
2026-12-03 08:48:00 UTC  CROP  P18 P18_c01.jpg scan_box=307,1806,405,1913 size=641x700
2026-12-03 08:48:00 UTC  CROP  P19 P19_c01.jpg scan_box=432,1767,853,1881 size=700x190
2026-12-03 08:48:00 UTC  CROP  P20 P20_c01.jpg scan_box=1126,2036,1534,2105 size=700x118 on=G05
2026-12-03 08:48:00 UTC  CROP  P22 P22_c01.jpg scan_box=798,2167,1158,2280 size=700x220
2026-12-03 08:48:01 UTC  CROP  P23 P23_c01.jpg scan_box=1008,2156,1611,2335 size=700x208
2026-12-03 08:48:01 UTC  CROP  P24 P24_c01.jpg scan_box=1264,2307,1602,2349 size=700x87
2026-12-03 08:49:02 UTC  CROP  P14 P14_c02.jpg scan_box=786,1206,1580,1341 size=700x119
2026-12-03 08:49:02 UTC  CROP  P11 P11_c02.jpg scan_box=1164,764,1481,846 size=700x181
2026-12-03 08:49:02 UTC  CROP  P13 P13_c02.jpg scan_box=736,1031,954,1102 size=700x228
2026-12-03 08:49:02 UTC  CROP  P09 P09_c01.jpg scan_box=1330,531,1437,613 size=700x536 on=G02
2026-12-03 08:50:01 UTC  READINGS  places=17 letters=33 seen_sha256=67cb32fd67bb94ceea4761dee47983092ba9b2bace56b430e47b2d5e1a3de60a
2026-12-03 08:52:02 UTC  CROP  P24 P24_c02.jpg scan_box=1214,2276,1612,2351 size=700x132
2026-12-03 08:52:02 UTC  CROP  X01 X01_c01.jpg scan_box=760,138,904,221 size=700x403 on=G01
2026-12-03 08:52:02 UTC  CROP  X02 X02_c01.jpg scan_box=1268,1005,1373,1083 size=700x520 on=G02
2026-12-03 08:54:12 UTC  APPLY  places=17 changed=9 page_sha256=fd9f4f92791ea410c75146f9480d86d4b84841d60c2ed97d3c8b0d9761547bd9 answers_sha256=94d0ce7db6e9c5e0559f827e1e7c5edf47418d963f7042f0bacbfc1685216103 unknown_commands=0
2026-12-03 08:54:12 UTC  DONE  all conditions hold
```
