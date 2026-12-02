# How the run worked: Q121_10_121_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_10_121_013

Page: cote 121, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 13 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 7 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:04 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=35
2026-12-02 09:10:50 UTC  CROP  P01 P01_c01.jpg scan_box=254,40,718,104 size=700x97
2026-12-02 09:10:50 UTC  CROP  P02 P02_c01.jpg scan_box=252,119,397,191 size=700x348
2026-12-02 09:10:50 UTC  CROP  P05 P05_c01.jpg scan_box=1207,103,1439,188 size=700x256
2026-12-02 09:10:51 UTC  CROP  P08 P08_c01.jpg scan_box=1068,301,1329,359 size=700x156
2026-12-02 09:10:51 UTC  CROP  P10 P10_c01.jpg scan_box=947,353,1296,467 size=700x229
2026-12-02 09:10:51 UTC  CROP  P11 P11_c01.jpg scan_box=951,661,1108,739 size=700x348
2026-12-02 09:10:51 UTC  CROP  P12 P12_c01.jpg scan_box=604,756,696,820 size=700x487
2026-12-02 09:10:51 UTC  CROP  P13 P13_c01.jpg scan_box=745,744,1309,822 size=700x97
2026-12-02 09:10:51 UTC  CROP  P15 P15_c01.jpg scan_box=241,917,415,1022 size=700x422
2026-12-02 09:10:52 UTC  CROP  P16 P16_c01.jpg scan_box=783,913,1279,998 size=700x120
2026-12-02 09:10:52 UTC  CROP  P17 P17_c01.jpg scan_box=526,1008,744,1106 size=700x315
2026-12-02 09:10:52 UTC  CROP  P18 P18_c01.jpg scan_box=845,985,1038,1074 size=700x323
2026-12-02 09:10:52 UTC  CROP  P19 P19_c01.jpg scan_box=1207,985,1398,1075 size=700x330
2026-12-02 09:10:52 UTC  CROP  X01 X01_c01.jpg scan_box=1499,995,1636,1093 size=700x501 on=G02
2026-12-02 09:10:52 UTC  CROP  P22 P22_c01.jpg scan_box=527,1263,692,1327 size=700x272
2026-12-02 09:10:53 UTC  CROP  P23 P23_c01.jpg scan_box=1034,1253,1375,1319 size=700x135
2026-12-02 09:10:53 UTC  CROP  P26 P26_c01.jpg scan_box=435,1389,876,1498 size=700x173
2026-12-02 09:10:53 UTC  CROP  P29 P29_c01.jpg scan_box=1239,1475,1583,1569 size=700x191
2026-12-02 09:10:53 UTC  CROP  P30 P30_c01.jpg scan_box=252,1585,1043,1679 size=700x83
2026-12-02 09:10:53 UTC  CROP  P31 P31_c01.jpg scan_box=268,1748,832,2061 size=700x388
2026-12-02 09:10:53 UTC  CROP  P32 P32_c01.jpg scan_box=693,2120,833,2191 size=700x355
2026-12-02 09:10:53 UTC  CROP  P34 P34_c01.jpg scan_box=337,2264,795,2343 size=700x121
2026-12-02 09:10:54 UTC  CROP  P35 P35_c01.jpg scan_box=1172,2261,1268,2335 size=700x540
2026-12-02 09:11:56 UTC  READINGS  places=23 letters=45 seen_sha256=33259fcde2442f95c91d7bdcec5cdaa36a244d211cf27cb33c60d97ceeaded68
2026-12-02 09:13:01 UTC  CROP  P35 P35_c02.jpg scan_box=1156,2263,1455,2340 size=700x180
2026-12-02 09:13:01 UTC  CROP  X02 X02_c01.jpg scan_box=1114,2186,1441,2277 size=700x195 on=G05
2026-12-02 09:14:17 UTC  APPLY  places=23 changed=16 page_sha256=3dfae7d036b66955e0554e8631a62f52b3aa502bd58d9fa395abbeb0887e429a answers_sha256=49cdcc38d01dde5ad1f4c5b9fa32448db8abd557bcaddf57650aa4baa3b83ff9 unknown_commands=0
2026-12-02 09:14:17 UTC  DONE  all conditions hold
2026-12-02 09:34:40 UTC  APPLY  places=23 changed=15 page_sha256=e817b298c9ac1976ef291b14af8c029dd6acb8e883b14b7c2159881c74e0747f answers_sha256=8a9f8311b6ba66a7e0d07894bb014e9bbffd4bb5d3153ba212f42ee6a1d3c693 unknown_commands=0
2026-12-02 09:34:40 UTC  DONE  all conditions hold
2026-12-02 09:39:26 UTC  APPLY  places=23 changed=15 page_sha256=e817b298c9ac1976ef291b14af8c029dd6acb8e883b14b7c2159881c74e0747f answers_sha256=55765c7f3c4d5b3ce377be565512d1802fd143389f093494261ef1f2a66d2516 unknown_commands=0
2026-12-02 09:39:26 UTC  DONE  all conditions hold
2026-12-02 09:49:07 UTC  DONE  all conditions hold
```
