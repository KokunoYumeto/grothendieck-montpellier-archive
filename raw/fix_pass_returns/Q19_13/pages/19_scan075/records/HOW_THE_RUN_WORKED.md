# How the run worked: Q19_13_19_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_13_19_075

Page: cote 19, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:52:43 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=20
2026-12-02 08:53:48 UTC  CROP  P01 P01_c01.jpg scan_box=164,55,347,135 size=700x306
2026-12-02 08:53:48 UTC  CROP  P02 P02_c01.jpg scan_box=552,263,629,328 size=700x591
2026-12-02 08:53:48 UTC  CROP  P03 P03_c01.jpg scan_box=1286,240,1355,321 size=596x700
2026-12-02 08:53:48 UTC  CROP  P04 P04_c01.jpg scan_box=208,469,257,551 size=418x700
2026-12-02 08:53:48 UTC  CROP  P05 P05_c01.jpg scan_box=1243,405,1438,485 size=700x287
2026-12-02 08:53:49 UTC  CROP  P06 P06_c01.jpg scan_box=1278,658,1485,782 size=700x419
2026-12-02 08:53:49 UTC  CROP  P08 P08_c01.jpg scan_box=786,1052,1251,1200 size=700x223
2026-12-02 08:53:49 UTC  CROP  P09 P09_c01.jpg scan_box=296,1368,772,1535 size=700x246
2026-12-02 08:53:49 UTC  CROP  P10 P10_c01.jpg scan_box=1226,1341,1540,1415 size=700x165
2026-12-02 08:53:49 UTC  CROP  P11 P11_c01.jpg scan_box=353,1502,644,1630 size=700x308
2026-12-02 08:53:49 UTC  CROP  P12 P12_c01.jpg scan_box=759,1599,1025,1696 size=700x255
2026-12-02 08:53:49 UTC  CROP  P13 P13_c01.jpg scan_box=463,1777,1074,1918 size=700x162
2026-12-02 08:53:50 UTC  CROP  P14 P14_c01.jpg scan_box=248,1935,445,2010 size=700x266
2026-12-02 08:53:50 UTC  CROP  P15 P15_c01.jpg scan_box=1176,1869,1526,1954 size=700x170
2026-12-02 08:53:50 UTC  CROP  P16 P16_c01.jpg scan_box=1322,1905,1545,1986 size=700x254
2026-12-02 08:53:50 UTC  CROP  P18 P18_c01.jpg scan_box=963,1987,1132,2067 size=700x331
2026-12-02 08:53:50 UTC  CROP  P19 P19_c01.jpg scan_box=1338,1992,1487,2065 size=700x343
2026-12-02 08:53:50 UTC  CROP  P21 P21_c01.jpg scan_box=28,1458,280,1596 size=700x383 on=G03
2026-12-02 08:54:53 UTC  READINGS  places=18 letters=35 seen_sha256=f9bf9075f9b6c1cbe3f123a41e99fae66c3da3ac99629231be295b698e4a559d
2026-12-02 08:56:00 UTC  CROP  P02 P02_c02.jpg scan_box=552,357,795,424 size=700x193
2026-12-02 08:56:00 UTC  CROP  P07 P07_c01.jpg scan_box=200,1042,463,1137 size=700x253
2026-12-02 08:56:01 UTC  CROP  P20 P20_c01.jpg scan_box=591,2065,1218,2130 size=700x73
2026-12-02 08:57:05 UTC  APPLY  places=18 changed=8 page_sha256=4bde680c58f225a49b1098de8e734bd0c65666ffa4dc41e57db9e0ff609892e7 answers_sha256=1cff15c0ac99a57813ed0715a6a61041a0f440191aa65f16b7130bba81716637 unknown_commands=0
2026-12-02 08:57:05 UTC  DONE  all conditions hold
2026-12-02 09:07:13 UTC  DONE  all conditions hold
```
