# How the run worked: Q156x8_10_156-8_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_10_156-8_053

Page: cote 156-8, scan 53. Written by tools/done.py from out/progress.log, 2026-12-03 19:51:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:45:27 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=35
2026-12-03 19:46:36 UTC  CROP  P01 P01_c01.jpg scan_box=836,90,1050,198 size=700x353
2026-12-03 19:46:37 UTC  CROP  P01 P01_c02.jpg scan_box=1024,190,1212,265 size=700x279
2026-12-03 19:46:37 UTC  CROP  P07 P07_c01.jpg scan_box=1114,528,1505,613 size=700x152
2026-12-03 19:46:37 UTC  CROP  P10 P10_c01.jpg scan_box=1214,598,1596,675 size=700x141
2026-12-03 19:46:37 UTC  CROP  P10 P10_c02.jpg scan_box=286,701,546,780 size=700x213
2026-12-03 19:46:37 UTC  CROP  P11 P11_c01.jpg scan_box=593,711,1051,813 size=700x156
2026-12-03 19:46:37 UTC  CROP  P12 P12_c01.jpg scan_box=1272,697,1422,782 size=700x397
2026-12-03 19:46:38 UTC  CROP  P12 P12_c02.jpg scan_box=1145,758,1635,832 size=700x106
2026-12-03 19:46:38 UTC  CROP  P13 P13_c01.jpg scan_box=647,797,878,892 size=700x288
2026-12-03 19:46:38 UTC  CROP  P14 P14_c01.jpg scan_box=304,911,624,1001 size=700x197
2026-12-03 19:46:38 UTC  CROP  P15 P15_c01.jpg scan_box=575,906,871,988 size=700x194
2026-12-03 19:46:38 UTC  CROP  P16 P16_c01.jpg scan_box=921,855,1146,970 size=700x358
2026-12-03 19:46:38 UTC  CROP  P17 P17_c01.jpg scan_box=1372,889,1477,956 size=700x447
2026-12-03 19:46:48 UTC  CROP  P18 P18_c01.jpg scan_box=498,1006,1013,1159 size=700x208
2026-12-03 19:46:48 UTC  CROP  P19 P19_c01.jpg scan_box=304,1152,598,1252 size=700x238
2026-12-03 19:46:48 UTC  CROP  P21 P21_c01.jpg scan_box=1111,1156,1288,1283 size=700x502
2026-12-03 19:46:48 UTC  CROP  P22 P22_c01.jpg scan_box=1231,1192,1358,1282 size=700x496
2026-12-03 19:46:48 UTC  CROP  P28 P28_c01.jpg scan_box=1177,1619,1554,1869 size=700x464
2026-12-03 19:46:49 UTC  CROP  P30 P30_c01.jpg scan_box=671,1880,1351,1973 size=700x96
2026-12-03 19:46:49 UTC  CROP  P31 P31_c01.jpg scan_box=915,1967,1138,2037 size=700x220
2026-12-03 19:46:49 UTC  CROP  P32 P32_c01.jpg scan_box=299,2073,604,2161 size=700x202
2026-12-03 19:46:49 UTC  CROP  P34 P34_c01.jpg scan_box=556,2175,976,2336 size=700x268
2026-12-03 19:46:49 UTC  CROP  P35 P35_c01.jpg scan_box=983,2245,1358,2357 size=700x209
2026-12-03 19:46:49 UTC  CROP  P36 P36_c01.jpg scan_box=1009,506,1616,610 size=700x120 on=G02
2026-12-03 19:48:03 UTC  READINGS  places=21 letters=41 seen_sha256=512809b90e4bb1b2b95393e1173452d4691396fa6245606ff8e5c127eccc4e14
2026-12-03 19:48:57 UTC  CROP  P36 P36_c02.jpg scan_box=1200,1795,1422,1876 size=700x255 on=G04
2026-12-03 19:48:57 UTC  CROP  P07 P07_c02.jpg scan_box=1199,551,1316,601 size=700x299
2026-12-03 19:48:57 UTC  CROP  P31 P31_c02.jpg scan_box=948,1978,1066,2031 size=700x314
2026-12-03 19:48:57 UTC  CROP  P13 P13_c02.jpg scan_box=657,836,796,896 size=700x302
2026-12-03 19:48:57 UTC  CROP  X01 X01_c01.jpg scan_box=759,1720,872,1814 size=700x582 on=G04
2026-12-03 19:51:19 UTC  APPLY  places=21 changed=11 page_sha256=091004fa76ef52181338f5ea8dbea7647d84aef8949e24245b2003bcd3142b60 answers_sha256=cc7e489ae06fcbc3f4fde4554330efd5f488bcb49f4044290bcc2e100e277066 unknown_commands=0
2026-12-03 19:51:19 UTC  DONE  all conditions hold
```
