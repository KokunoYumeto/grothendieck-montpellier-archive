# How the run worked: Q93_33_93_130

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_33_93_130

Page: cote 93, scan 130. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| changed, without a close-up | 3 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: X03 (none (G03 x1.00)), X04 (none (G04 x0.87)), P19 (none (G05 x0.90)).

## The log

```
2026-12-02 09:03:43 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=37
2026-12-02 09:05:41 UTC  CROP  P11 P11_c01.jpg scan_box=897,1109,1112,1170 size=700x199
2026-12-02 09:05:41 UTC  CROP  P12 P12_c01.jpg scan_box=1121,1103,1252,1161 size=700x310
2026-12-02 09:05:41 UTC  CROP  P14 P14_c01.jpg scan_box=283,1205,555,1276 size=700x183
2026-12-02 09:05:42 UTC  CROP  P15 P15_c01.jpg scan_box=1079,1188,1312,1251 size=700x189
2026-12-02 09:05:42 UTC  CROP  P16 P16_c01.jpg scan_box=387,1257,890,1367 size=700x153
2026-12-02 09:05:42 UTC  CROP  P17 P17_c01.jpg scan_box=942,1366,1035,1429 size=700x474
2026-12-02 09:05:42 UTC  CROP  P18 P18_c01.jpg scan_box=1020,1368,1241,1426 size=700x184
2026-12-02 09:05:43 UTC  CROP  P20 P20_c01.jpg scan_box=1189,1414,1318,1524 size=700x597
2026-12-02 09:05:43 UTC  CROP  P21 P21_c01.jpg scan_box=1134,1517,1260,1576 size=700x328
2026-12-02 09:05:43 UTC  CROP  P24 P24_c01.jpg scan_box=350,1680,667,1750 size=700x155
2026-12-02 09:05:43 UTC  CROP  P26 P26_c01.jpg scan_box=895,1671,1104,1770 size=700x332
2026-12-02 09:05:44 UTC  CROP  P28 P28_c01.jpg scan_box=1149,1755,1385,1841 size=700x255
2026-12-02 09:05:44 UTC  CROP  P29 P29_c01.jpg scan_box=314,1833,426,1914 size=700x506
2026-12-02 09:05:44 UTC  CROP  P31 P31_c01.jpg scan_box=955,1833,1141,1906 size=700x275
2026-12-02 09:05:44 UTC  CROP  P34 P34_c01.jpg scan_box=534,1973,613,2038 size=700x576
2026-12-02 09:05:45 UTC  CROP  P35 P35_c01.jpg scan_box=1109,2042,1363,2118 size=700x209
2026-12-02 09:05:45 UTC  CROP  P37 P37_c01.jpg scan_box=751,2109,975,2183 size=700x231
2026-12-02 09:05:45 UTC  CROP  P38 P38_c01.jpg scan_box=83,1357,285,1560 size=697x700 on=G04
2026-12-02 09:06:38 UTC  CROP  P21 P21_c02.jpg scan_box=324,1595,558,1673 size=700x233
2026-12-02 09:06:39 UTC  CROP  P29 P29_c02.jpg scan_box=431,1839,566,1909 size=700x363
2026-12-02 09:06:39 UTC  CROP  P37 P37_c02.jpg scan_box=961,2099,1265,2185 size=700x198
2026-12-02 09:07:10 UTC  READINGS  places=20 letters=40 seen_sha256=eb13559facd20b2ae56a0a20f236a09ffbeaf61989f04f2a594b7e14a3d4eabf
2026-12-02 09:09:12 UTC  CROP  X01 X01_c01.jpg scan_box=917,547,1047,639 size=700x495 on=G02
2026-12-02 09:09:13 UTC  CROP  X02 X02_c01.jpg scan_box=922,730,1029,813 size=700x543 on=G03
2026-12-02 09:09:13 UTC  CROP  X05 X05_c01.jpg scan_box=782,2039,1125,2111 size=700x147 on=G06
2026-12-02 09:11:10 UTC  APPLY  places=20 changed=17 page_sha256=6e0cb73174dd92d82e2ed0558518d038e73f1761537c69a047c78aef1c113d3c answers_sha256=caff33f073d7e5aa5df93907705c4e608338fb1a15881450f1ef563fe2b92651 unknown_commands=0
2026-12-02 09:11:10 UTC  DONE  all conditions hold
2026-12-02 09:45:56 UTC  APPLY  places=20 changed=19 page_sha256=6148a76ab3ae8083ecb9f4e3aaaee8843e81d344748535d20b7808eb3fea4122 answers_sha256=4163a0396c4ee059c1b47eb9266792b7598038a9752f24d39cc3489aee8ba7af unknown_commands=0
2026-12-02 09:45:56 UTC  DONE  all conditions hold
2026-12-02 09:48:25 UTC  DONE  all conditions hold
```
