# How the run worked: P84_05_84_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_05_84_025

Page: cote 84, scan 25. Written by tools/done.py from out/progress.log, 2026-12-01 18:41:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:37:05 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=25
2026-12-01 18:37:58 UTC  CROP  P01 P01_c01.jpg scan_box=323,48,405,138 size=638x700
2026-12-01 18:37:59 UTC  CROP  P03 P03_c01.jpg scan_box=1003,276,1052,325 size=700x700
2026-12-01 18:37:59 UTC  CROP  P05 P05_c01.jpg scan_box=736,369,984,441 size=700x203
2026-12-01 18:38:00 UTC  CROP  P07 P07_c01.jpg scan_box=1345,548,1569,628 size=700x250
2026-12-01 18:38:01 UTC  CROP  P08 P08_c01.jpg scan_box=857,655,1121,772 size=700x310
2026-12-01 18:38:01 UTC  CROP  P12 P12_c01.jpg scan_box=389,1159,502,1251 size=700x570
2026-12-01 18:38:02 UTC  CROP  P19 P19_c01.jpg scan_box=1369,1553,1601,1643 size=700x272
2026-12-01 18:38:03 UTC  CROP  P20 P20_c01.jpg scan_box=270,1835,471,1949 size=700x397
2026-12-01 18:38:04 UTC  CROP  P22 P22_c01.jpg scan_box=947,1896,1115,1976 size=700x333
2026-12-01 18:38:05 UTC  CROP  P23 P23_c01.jpg scan_box=1135,1855,1250,1964 size=700x663
2026-12-01 18:38:06 UTC  CROP  P24 P24_c01.jpg scan_box=859,1980,1034,2067 size=700x348
2026-12-01 18:38:06 UTC  CROP  P24 P24_c02.jpg scan_box=1205,1970,1418,2047 size=700x253
2026-12-01 18:38:07 UTC  CROP  P24 P24_c03.jpg scan_box=847,2063,1099,2141 size=700x217
2026-12-01 18:38:07 UTC  CROP  P24 P24_c04.jpg scan_box=1241,2119,1488,2205 size=700x244
2026-12-01 18:38:08 UTC  CROP  P25 P25_c01.jpg scan_box=1110,2197,1234,2292 size=700x536
2026-12-01 18:38:36 UTC  CROP  P24 P24_c05.jpg scan_box=873,2140,1203,2235 size=700x202
2026-12-01 18:39:00 UTC  READINGS  places=14 letters=28 seen_sha256=bb890d169b982b928e66ee180ea06558eadca90ce113163b92d9fef4b1a7fada
2026-12-01 18:41:07 UTC  APPLY  places=14 changed=4 page_sha256=5f3f904f109d16f803799dcd8668e98891c9552465b9e67a97dbd2c73a7de993 answers_sha256=3e988e2a52f50461ca493e8ea9a5a9a4303f8f93704c45ff5765be807f8be256 unknown_commands=0
2026-12-01 18:41:08 UTC  DONE  all conditions hold
```
