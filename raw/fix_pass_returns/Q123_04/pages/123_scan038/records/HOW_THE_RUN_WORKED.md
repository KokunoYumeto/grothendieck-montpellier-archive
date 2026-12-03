# How the run worked: Q123_04_123_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_04_123_038

Page: cote 123, scan 38. Written by tools/done.py from out/progress.log, 2026-12-03 12:32:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 6 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:12:36 UTC  PLACES  places=19 pictures=3 his=4 placed_by_map=16
2026-12-03 12:13:31 UTC  CROP  P02 P02_c01.jpg scan_box=726,224,1159,294 size=700x113
2026-12-03 12:13:31 UTC  CROP  P02 P02_c02.jpg scan_box=751,299,1154,465 size=700x288
2026-12-03 12:13:31 UTC  CROP  P03 P03_c01.jpg scan_box=733,582,929,886 size=451x700
2026-12-03 12:13:31 UTC  CROP  P03 P03_c02.jpg scan_box=800,779,1261,989 size=700x319
2026-12-03 12:13:31 UTC  CROP  P05 P05_c01.jpg scan_box=429,1002,579,1095 size=700x434
2026-12-03 12:13:31 UTC  CROP  P06 P06_c01.jpg scan_box=1195,988,1315,1071 size=700x484
2026-12-03 12:13:31 UTC  CROP  P07 P07_c01.jpg scan_box=1360,939,1650,1035 size=700x232
2026-12-03 12:13:32 UTC  CROP  P08 P08_c01.jpg scan_box=583,1088,687,1150 size=700x417
2026-12-03 12:13:32 UTC  CROP  P09 P09_c01.jpg scan_box=668,1086,948,1152 size=700x165
2026-12-03 12:13:32 UTC  CROP  P10 P10_c01.jpg scan_box=474,1179,630,1243 size=700x287
2026-12-03 12:13:32 UTC  CROP  P11 P11_c01.jpg scan_box=602,1142,833,1203 size=700x185
2026-12-03 12:13:32 UTC  CROP  P12 P12_c01.jpg scan_box=861,1114,1027,1220 size=700x447
2026-12-03 12:13:32 UTC  CROP  P13 P13_c01.jpg scan_box=864,1218,979,1302 size=700x511
2026-12-03 12:13:32 UTC  CROP  P14 P14_c01.jpg scan_box=1286,1210,1483,1282 size=700x256
2026-12-03 12:13:33 UTC  CROP  P15 P15_c01.jpg scan_box=847,1360,1083,1598 size=694x700
2026-12-03 12:13:33 UTC  CROP  P16 P16_c01.jpg scan_box=647,1566,1083,1798 size=700x372
2026-12-03 12:13:33 UTC  CROP  P17 P17_c01.jpg scan_box=1270,231,1642,299 size=700x128 on=page.jpg
2026-12-03 12:13:33 UTC  CROP  P18 P18_c01.jpg scan_box=1075,1151,1618,1283 size=700x170 on=G03
2026-12-03 12:13:33 UTC  CROP  P19 P19_c01.jpg scan_box=1106,1374,1624,1542 size=700x227 on=G03
2026-12-03 12:13:33 UTC  CROP  P20 P20_c01.jpg scan_box=1107,1528,1623,1686 size=700x214 on=G03
2026-12-03 12:13:34 UTC  CROP  P21 P21_c01.jpg scan_box=1101,1673,1452,1758 size=700x170 on=G03
2026-12-03 12:15:13 UTC  READINGS  places=19 letters=36 seen_sha256=a13ee709da4ec6028e78b65406ee6fb48d4397ed872a79387cfb90e5188bd385
2026-12-03 12:18:36 UTC  APPLY  places=19 changed=8 page_sha256=c45cf3d9879aefb7a7a3d05807809d3b2aee3caa6bebf85308970ca0a3dbcb11 answers_sha256=fd7f3c851db48c9d286bea8a3d63077da322be628d6d320d0afd843104b92d26 unknown_commands=1
2026-12-03 12:18:36 UTC  DONE  all conditions hold
2026-12-03 12:19:04 UTC  APPLY  places=19 changed=8 page_sha256=06ef4a3efc328684ac049cb942e9c0b625a191be283d0121c0a8825eb4404ce4 answers_sha256=b53de9aa630c2c93b718b285d9f5686ddedab7e8b1d3c2e3ce4685562439f88c unknown_commands=0
2026-12-03 12:19:04 UTC  DONE  all conditions hold
2026-12-03 12:25:52 UTC  APPLY  places=19 changed=8 page_sha256=06ef4a3efc328684ac049cb942e9c0b625a191be283d0121c0a8825eb4404ce4 answers_sha256=27e63d71093e2d7ea6a6d39160d535202870a10ad1132d230cb0d6bd84584981 unknown_commands=0
2026-12-03 12:25:52 UTC  DONE  all conditions hold
2026-12-03 12:32:38 UTC  DONE  all conditions hold
```
