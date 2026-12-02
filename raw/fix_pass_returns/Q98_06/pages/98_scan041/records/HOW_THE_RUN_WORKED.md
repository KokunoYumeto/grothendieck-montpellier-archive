# How the run worked: Q98_06_98_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_06_98_041

Page: cote 98, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:52:17 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=25
2026-12-02 11:53:10 UTC  CROP  P01 P01_c01.jpg scan_box=507,99,959,221 size=700x189
2026-12-02 11:53:10 UTC  CROP  P01 P01_c02.jpg scan_box=958,104,1479,222 size=700x159
2026-12-02 11:53:11 UTC  CROP  P02 P02_c01.jpg scan_box=1124,265,1288,337 size=700x307
2026-12-02 11:53:11 UTC  CROP  P04 P04_c01.jpg scan_box=370,606,599,686 size=700x245
2026-12-02 11:53:11 UTC  CROP  P05 P05_c01.jpg scan_box=940,617,1056,684 size=700x404
2026-12-02 11:53:11 UTC  CROP  P07 P07_c01.jpg scan_box=1073,661,1296,730 size=700x217
2026-12-02 11:53:12 UTC  CROP  P09 P09_c01.jpg scan_box=1494,716,1667,801 size=700x344
2026-12-02 11:53:12 UTC  CROP  P10 P10_c01.jpg scan_box=373,855,876,912 size=700x79
2026-12-02 11:53:12 UTC  CROP  P11 P11_c01.jpg scan_box=382,814,872,876 size=700x89
2026-12-02 11:53:12 UTC  CROP  P12 P12_c01.jpg scan_box=580,913,694,991 size=700x479
2026-12-02 11:53:13 UTC  CROP  P13 P13_c01.jpg scan_box=714,902,937,982 size=700x251
2026-12-02 11:53:13 UTC  CROP  P14 P14_c01.jpg scan_box=531,1002,988,1108 size=700x162
2026-12-02 11:53:13 UTC  CROP  P14 P14_c02.jpg scan_box=987,995,1330,1123 size=700x261
2026-12-02 11:53:13 UTC  CROP  P14 P14_c03.jpg scan_box=1333,1007,1658,1120 size=700x243
2026-12-02 11:53:14 UTC  CROP  P18 P18_c01.jpg scan_box=638,1645,842,1718 size=700x250
2026-12-02 11:53:14 UTC  CROP  P20 P20_c01.jpg scan_box=1169,1642,1344,1723 size=700x324
2026-12-02 11:53:14 UTC  CROP  P22 P22_c01.jpg scan_box=412,1756,652,1819 size=700x184
2026-12-02 11:53:14 UTC  CROP  P23 P23_c01.jpg scan_box=506,1824,636,1896 size=700x388
2026-12-02 11:53:14 UTC  CROP  P24 P24_c01.jpg scan_box=719,1954,1147,2054 size=700x164
2026-12-02 11:53:14 UTC  CROP  P24 P24_c02.jpg scan_box=1170,1953,1649,2053 size=700x146
2026-12-02 11:53:15 UTC  CROP  P25 P25_c01.jpg scan_box=655,2072,809,2128 size=700x255
2026-12-02 11:54:41 UTC  READINGS  places=17 letters=33 seen_sha256=294032a3aa2d2202868e2adace68278e12a86b3660349a54c7c5d8d0ffd25da1
2026-12-02 11:56:01 UTC  CROP  P20 P20_c02.jpg scan_box=1231,1654,1338,1718 size=700x419
2026-12-02 11:57:33 UTC  APPLY  places=17 changed=9 page_sha256=6d59be97e251e8ae831595ee291f20282b7a9e254d16f266a34255a9e82bfd03 answers_sha256=8abc0771f6e9f37893e9f38ed7b4522b3f0a8ec9904715b734f2cfdb79bd5d13 unknown_commands=0
2026-12-02 11:57:33 UTC  DONE  all conditions hold
2026-12-02 12:07:50 UTC  DONE  all conditions hold
```
