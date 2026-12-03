# How the run worked: Q156x6_08_156-6_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_08_156-6_073

Page: cote 156-6, scan 73. Written by tools/done.py from out/progress.log, 2026-12-03 12:14:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 14 |
| open | 5 |

| decided by | places |
|---|---|
| HIS | 3 |
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 10 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |

Changed without a close-up: P08 (none (G02 x0.92)).

## The log

```
2026-12-03 12:02:51 UTC  PLACES  places=28 pictures=5 his=7 placed_by_map=31
2026-12-03 12:04:54 UTC  CROP  P02 P02_c01.jpg scan_box=457,109,1023,219 size=700x136
2026-12-03 12:04:54 UTC  CROP  P03 P03_c01.jpg scan_box=257,263,330,349 size=594x700
2026-12-03 12:04:55 UTC  CROP  P04 P04_c01.jpg scan_box=405,266,661,361 size=700x260
2026-12-03 12:04:55 UTC  CROP  P05 P05_c01.jpg scan_box=1318,216,1446,310 size=700x514
2026-12-03 12:04:55 UTC  CROP  P05 P05_c02.jpg scan_box=461,368,721,455 size=700x234
2026-12-03 12:04:55 UTC  CROP  P06 P06_c01.jpg scan_box=893,343,1192,473 size=700x304
2026-12-03 12:04:55 UTC  CROP  P07 P07_c01.jpg scan_box=460,484,922,565 size=700x123
2026-12-03 12:04:55 UTC  CROP  P07 P07_c02.jpg scan_box=481,571,756,676 size=700x267
2026-12-03 12:04:55 UTC  CROP  P07 P07_c03.jpg scan_box=841,553,1150,654 size=700x229
2026-12-03 12:04:56 UTC  CROP  P09 P09_c01.jpg scan_box=1052,633,1298,773 size=700x398
2026-12-03 12:04:56 UTC  CROP  P10 P10_c01.jpg scan_box=583,914,1295,1033 size=700x117
2026-12-03 12:04:56 UTC  CROP  P11 P11_c01.jpg scan_box=403,1056,479,1157 size=527x700
2026-12-03 12:04:56 UTC  CROP  P12 P12_c01.jpg scan_box=1174,1016,1263,1098 size=700x645
2026-12-03 12:04:56 UTC  CROP  P14 P14_c01.jpg scan_box=999,1266,1186,1342 size=700x284
2026-12-03 12:04:56 UTC  CROP  P15 P15_c01.jpg scan_box=253,1594,741,1749 size=700x222
2026-12-03 12:04:57 UTC  CROP  P16 P16_c01.jpg scan_box=544,1607,641,1733 size=539x700
2026-12-03 12:04:57 UTC  CROP  P17 P17_c01.jpg scan_box=249,1787,453,1855 size=700x233
2026-12-03 12:04:57 UTC  CROP  P18 P18_c01.jpg scan_box=260,1868,476,1964 size=700x311
2026-12-03 12:04:57 UTC  CROP  P19 P19_c01.jpg scan_box=888,1825,1073,1913 size=700x333
2026-12-03 12:04:57 UTC  CROP  P22 P22_c01.jpg scan_box=1486,1923,1648,2002 size=700x341
2026-12-03 12:04:57 UTC  CROP  P22 P22_c02.jpg scan_box=207,2085,330,2160 size=700x427
2026-12-03 12:04:57 UTC  CROP  P23 P23_c01.jpg scan_box=536,2050,712,2132 size=700x326
2026-12-03 12:04:58 UTC  CROP  P24 P24_c01.jpg scan_box=367,2195,651,2270 size=700x185
2026-12-03 12:04:58 UTC  CROP  P25 P25_c01.jpg scan_box=1383,2202,1604,2274 size=700x228
2026-12-03 12:04:58 UTC  CROP  P26 P26_c01.jpg scan_box=412,2279,686,2342 size=700x161
2026-12-03 12:04:58 UTC  CROP  P27 P27_c01.jpg scan_box=676,2271,897,2338 size=700x212
2026-12-03 12:04:58 UTC  CROP  P28 P28_c01.jpg scan_box=1213,2257,1567,2310 size=700x105
2026-12-03 12:04:58 UTC  CROP  P29 P29_c01.jpg scan_box=827,2310,996,2353 size=700x178
2026-12-03 12:04:58 UTC  CROP  P30 P30_c01.jpg scan_box=1002,2302,1210,2350 size=700x162
2026-12-03 12:04:59 UTC  CROP  P31 P31_c01.jpg scan_box=1255,2292,1546,2350 size=700x140
2026-12-03 12:04:59 UTC  CROP  P32 P32_c01.jpg scan_box=22,1573,221,1983 size=340x700 on=G05
2026-12-03 12:04:59 UTC  CROP  X01 X01_c01.jpg scan_box=677,1934,868,2041 size=700x392 on=G05
2026-12-03 12:07:26 UTC  READINGS  places=28 letters=45 seen_sha256=309d60ffd143baa9ceceb6b817abe48b60dafa0c689a8806856b2ba8a6ba6558
2026-12-03 12:10:56 UTC  CROP  P25 P25_c02.jpg scan_box=1231,2219,1432,2292 size=700x254
2026-12-03 12:10:56 UTC  CROP  P15 P15_c02.jpg scan_box=145,1624,243,2294 size=102x700 on=G05
2026-12-03 12:13:18 UTC  APPLY  places=28 changed=18 page_sha256=62949fa658073c38c37bde754c54e3b9b4e69085f46c5eceda0bd0ae5b625d73 answers_sha256=4aa967a7744acae4581550fa6d9350a8f37eef4808286e03f84df01b21effdd9 unknown_commands=1
2026-12-03 12:13:18 UTC  DONE  all conditions hold
2026-12-03 12:14:05 UTC  DONE  all conditions hold
```
