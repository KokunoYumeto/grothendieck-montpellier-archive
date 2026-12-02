# How the run worked: Q4_08_4_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q4_08_4_010

Page: cote 4, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:56 UTC.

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
| a letter | 13 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 9 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:05:40 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=27
2026-12-02 12:06:47 UTC  CROP  P04 P04_c01.jpg scan_box=462,411,670,481 size=700x236
2026-12-02 12:06:47 UTC  CROP  P05 P05_c01.jpg scan_box=1552,412,1680,474 size=700x339
2026-12-02 12:06:47 UTC  CROP  P06 P06_c01.jpg scan_box=233,560,428,619 size=700x212
2026-12-02 12:06:48 UTC  CROP  P08 P08_c01.jpg scan_box=1309,711,1529,760 size=700x156
2026-12-02 12:06:48 UTC  CROP  P09 P09_c01.jpg scan_box=527,746,782,829 size=700x228
2026-12-02 12:06:48 UTC  CROP  P10 P10_c01.jpg scan_box=1117,780,1242,828 size=700x269
2026-12-02 12:06:48 UTC  CROP  P11 P11_c01.jpg scan_box=1319,776,1522,829 size=700x183
2026-12-02 12:06:48 UTC  CROP  P12 P12_c01.jpg scan_box=737,814,1269,873 size=700x78
2026-12-02 12:06:48 UTC  CROP  P13 P13_c01.jpg scan_box=545,994,866,1048 size=700x118
2026-12-02 12:06:49 UTC  CROP  P14 P14_c01.jpg scan_box=1061,990,1141,1050 size=700x525
2026-12-02 12:06:49 UTC  CROP  P15 P15_c01.jpg scan_box=1535,994,1678,1050 size=700x274
2026-12-02 12:06:49 UTC  CROP  P16 P16_c01.jpg scan_box=1357,1059,1434,1125 size=700x600
2026-12-02 12:06:49 UTC  CROP  P17 P17_c01.jpg scan_box=330,1123,748,1194 size=700x119
2026-12-02 12:06:49 UTC  CROP  P18 P18_c01.jpg scan_box=1389,1130,1677,1190 size=700x146
2026-12-02 12:06:49 UTC  CROP  P19 P19_c01.jpg scan_box=447,1197,543,1259 size=700x452
2026-12-02 12:06:49 UTC  CROP  P20 P20_c01.jpg scan_box=689,1185,966,1258 size=700x184
2026-12-02 12:06:50 UTC  CROP  P21 P21_c01.jpg scan_box=871,1197,1032,1257 size=700x261
2026-12-02 12:06:50 UTC  CROP  P22 P22_c01.jpg scan_box=557,1351,647,1409 size=700x451
2026-12-02 12:06:50 UTC  CROP  P23 P23_c01.jpg scan_box=796,1344,864,1411 size=700x690
2026-12-02 12:06:50 UTC  CROP  P24 P24_c01.jpg scan_box=997,1343,1061,1414 size=631x700
2026-12-02 12:06:50 UTC  CROP  P25 P25_c01.jpg scan_box=1098,1309,1307,1397 size=700x295
2026-12-02 12:06:50 UTC  CROP  P27 P27_c01.jpg scan_box=1047,1550,1173,1626 size=700x422
2026-12-02 12:06:51 UTC  CROP  P27 P27_c02.jpg scan_box=913,1897,1139,1970 size=700x226
2026-12-02 12:07:43 UTC  READINGS  places=23 letters=44 seen_sha256=5bef5d02dc24e042e2f73441109d01f484fd5d5a706f0985cea49f3f21473af3
2026-12-02 12:08:21 UTC  CROP  P15 P15_c02.jpg scan_box=224,1056,353,1119 size=700x342
2026-12-02 12:08:21 UTC  CROP  P27 P27_c03.jpg scan_box=510,1838,648,1906 size=700x345
2026-12-02 12:10:45 UTC  APPLY  places=23 changed=8 page_sha256=c2049b7b2b4e5f63203a22b468fabc3ba53f65ef47171e1e4ffd4b6a8c71d6c2 answers_sha256=06e874a4f5783028303af34a64ce55b3e6b4e3bbe20d6f13b5df882f11df534e unknown_commands=0
2026-12-02 12:10:45 UTC  DONE  all conditions hold
2026-12-02 12:19:56 UTC  DONE  all conditions hold
```
