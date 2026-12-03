# How the run worked: Q64_11_64_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_11_64_005

Page: cote 64, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 12:58:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 15 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:40:48 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=29
2026-12-03 12:41:52 UTC  CROP  P01 P01_c01.jpg scan_box=1198,121,1265,185 size=700x669
2026-12-03 12:41:52 UTC  CROP  P02 P02_c01.jpg scan_box=589,207,814,266 size=700x184
2026-12-03 12:41:52 UTC  CROP  P05 P05_c01.jpg scan_box=486,368,607,427 size=700x341
2026-12-03 12:41:52 UTC  CROP  P07 P07_c01.jpg scan_box=306,612,697,714 size=700x183
2026-12-03 12:41:53 UTC  CROP  P09 P09_c01.jpg scan_box=1284,568,1427,676 size=700x529
2026-12-03 12:41:53 UTC  CROP  P09 P09_c02.jpg scan_box=1445,559,1668,673 size=700x358
2026-12-03 12:41:53 UTC  CROP  P10 P10_c01.jpg scan_box=788,679,946,782 size=700x456
2026-12-03 12:41:53 UTC  CROP  P11 P11_c01.jpg scan_box=1044,684,1279,756 size=700x214
2026-12-03 12:41:53 UTC  CROP  P13 P13_c01.jpg scan_box=299,1031,672,1116 size=700x160
2026-12-03 12:41:53 UTC  CROP  P13 P13_c02.jpg scan_box=674,990,1223,1099 size=700x139
2026-12-03 12:41:54 UTC  CROP  P14 P14_c01.jpg scan_box=733,1096,871,1183 size=700x441
2026-12-03 12:41:54 UTC  CROP  P15 P15_c01.jpg scan_box=635,1237,745,1282 size=700x286
2026-12-03 12:41:54 UTC  CROP  P16 P16_c01.jpg scan_box=272,1421,589,1530 size=700x241
2026-12-03 12:41:54 UTC  CROP  P17 P17_c01.jpg scan_box=736,1416,847,1500 size=700x530
2026-12-03 12:41:54 UTC  CROP  P20 P20_c01.jpg scan_box=1161,1696,1269,1784 size=700x570
2026-12-03 12:41:54 UTC  CROP  P21 P21_c01.jpg scan_box=1286,1683,1536,1787 size=700x291
2026-12-03 12:41:54 UTC  CROP  P22 P22_c01.jpg scan_box=593,1903,923,1988 size=700x180
2026-12-03 12:41:55 UTC  CROP  P22 P22_c02.jpg scan_box=600,1982,955,2087 size=700x207
2026-12-03 12:41:55 UTC  CROP  P23 P23_c01.jpg scan_box=1011,1978,1207,2054 size=700x271
2026-12-03 12:41:55 UTC  CROP  P24 P24_c01.jpg scan_box=1104,2027,1224,2101 size=700x432
2026-12-03 12:41:55 UTC  CROP  P25 P25_c01.jpg scan_box=462,2096,867,2197 size=700x175
2026-12-03 12:41:55 UTC  CROP  P26 P26_c01.jpg scan_box=1276,2076,1548,2170 size=700x242
2026-12-03 12:41:55 UTC  CROP  P27 P27_c01.jpg scan_box=265,2185,579,2273 size=700x196
2026-12-03 12:41:55 UTC  CROP  P28 P28_c01.jpg scan_box=1129,2159,1462,2259 size=700x210
2026-12-03 12:41:56 UTC  CROP  P29 P29_c01.jpg scan_box=924,2231,1193,2311 size=700x208
2026-12-03 12:43:17 UTC  READINGS  places=22 letters=44 seen_sha256=12104dfcb24c5c08b087028cd4454f7c72a4c8fd82a149b2c55d664080e55db5
2026-12-03 12:45:12 UTC  CROP  X01 X01_c01.jpg scan_box=911,1716,1010,1803 size=700x615 on=G04
2026-12-03 12:46:49 UTC  APPLY  places=22 changed=18 page_sha256=442159f0b12f9b52023d5fbe6cf08b2ea52d88cde5989b17bb88931cb2116ea1 answers_sha256=11d7d1f92bf4bc7da49714fa0ca92fdd0cf252465cdcd409190b12a9883f6e77 unknown_commands=0
2026-12-03 12:46:49 UTC  DONE  all conditions hold
2026-12-03 12:58:21 UTC  DONE  all conditions hold
```
