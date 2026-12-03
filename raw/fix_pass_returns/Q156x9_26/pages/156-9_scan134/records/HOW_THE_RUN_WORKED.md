# How the run worked: Q156x9_26_156-9_134

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_26_156-9_134

Page: cote 156-9, scan 134. Written by tools/done.py from out/progress.log, 2026-12-03 14:46:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:31:31 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=22
2026-12-03 14:32:58 UTC  CROP  P02 P02_c01.jpg scan_box=920,151,1102,239 size=700x338
2026-12-03 14:32:58 UTC  CROP  P03 P03_c01.jpg scan_box=1151,156,1344,244 size=700x319
2026-12-03 14:32:58 UTC  CROP  P05 P05_c01.jpg scan_box=533,246,839,347 size=700x231
2026-12-03 14:32:59 UTC  CROP  P06 P06_c01.jpg scan_box=309,353,637,483 size=700x277
2026-12-03 14:32:59 UTC  CROP  P07 P07_c01.jpg scan_box=843,350,1204,459 size=700x211
2026-12-03 14:32:59 UTC  CROP  P10 P10_c01.jpg scan_box=862,625,1101,772 size=700x431
2026-12-03 14:32:59 UTC  CROP  P10 P10_c02.jpg scan_box=1278,648,1589,802 size=700x347
2026-12-03 14:32:59 UTC  CROP  P11 P11_c01.jpg scan_box=347,1104,432,1172 size=700x560
2026-12-03 14:32:59 UTC  CROP  P12 P12_c01.jpg scan_box=338,1183,433,1280 size=686x700
2026-12-03 14:33:00 UTC  CROP  P13 P13_c01.jpg scan_box=441,1175,598,1265 size=700x401
2026-12-03 14:33:00 UTC  CROP  P14 P14_c01.jpg scan_box=884,1163,964,1234 size=700x621
2026-12-03 14:33:00 UTC  CROP  P15 P15_c01.jpg scan_box=329,1289,441,1371 size=700x512
2026-12-03 14:33:00 UTC  CROP  P16 P16_c01.jpg scan_box=237,1567,504,1673 size=700x278
2026-12-03 14:33:00 UTC  CROP  P17 P17_c01.jpg scan_box=546,1644,982,1746 size=700x164
2026-12-03 14:33:00 UTC  CROP  P17 P17_c02.jpg scan_box=1008,1635,1201,1746 size=700x403
2026-12-03 14:33:01 UTC  CROP  P18 P18_c01.jpg scan_box=245,1785,682,1891 size=700x170
2026-12-03 14:33:01 UTC  CROP  P19 P19_c01.jpg scan_box=836,1848,981,1972 size=700x599
2026-12-03 14:33:01 UTC  CROP  P21 P21_c01.jpg scan_box=379,2029,807,2136 size=700x175
2026-12-03 14:33:01 UTC  CROP  P21 P21_c02.jpg scan_box=831,2032,1176,2126 size=700x191
2026-12-03 14:33:01 UTC  CROP  P22 P22_c01.jpg scan_box=738,2178,1152,2271 size=700x157
2026-12-03 14:33:01 UTC  CROP  P23 P23_c01.jpg scan_box=21,1270,319,1807 size=388x700
2026-12-03 14:33:02 UTC  CROP  P24 P24_c01.jpg scan_box=1170,2068,1657,2259 size=700x275 on=G05
2026-12-03 14:35:27 UTC  READINGS  places=19 letters=36 seen_sha256=5d4507058bade12f39bba627e22c06282de4a13d4c4350e071d81171cde3cdb3
2026-12-03 14:37:02 UTC  CROP  P07 P07_c02.jpg scan_box=1232,339,1593,465 size=700x244
2026-12-03 14:39:45 UTC  APPLY  places=19 changed=15 page_sha256=8a06a31b52a6e6b0d9dff3dac5b4033f2c7dc2127ab8fe07a6ec0a29a4f8be40 answers_sha256=ec1cbca70f646c2588970f5ec6e2425421c79fbe77e07119d1ae1feb95edfd58 unknown_commands=0
2026-12-03 14:39:45 UTC  DONE  all conditions hold
2026-12-03 14:46:12 UTC  DONE  all conditions hold
```
