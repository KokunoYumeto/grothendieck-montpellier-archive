# How the run worked: Q91_13_91_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_13_91_089

Page: cote 91, scan 89. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:57:14 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=25
2026-12-02 08:59:55 UTC  CROP  P01 P01_c01.jpg scan_box=52,34,272,111 size=700x245
2026-12-02 08:59:55 UTC  CROP  P02 P02_c01.jpg scan_box=1173,136,1395,230 size=700x296
2026-12-02 08:59:55 UTC  CROP  P03 P03_c01.jpg scan_box=787,439,1050,540 size=700x269
2026-12-02 08:59:56 UTC  CROP  P04 P04_c01.jpg scan_box=328,508,953,615 size=700x120
2026-12-02 08:59:56 UTC  CROP  P05 P05_c01.jpg scan_box=132,748,325,836 size=700x319
2026-12-02 08:59:56 UTC  CROP  P06 P06_c01.jpg scan_box=752,1023,873,1093 size=700x405 on=G03
2026-12-02 08:59:56 UTC  CROP  P07 P07_c01.jpg scan_box=1045,1088,1369,1156 size=700x147
2026-12-02 08:59:56 UTC  CROP  P08 P08_c01.jpg scan_box=398,1166,554,1240 size=700x332
2026-12-02 08:59:56 UTC  CROP  P09 P09_c01.jpg scan_box=548,1262,600,1317 size=662x700
2026-12-02 08:59:57 UTC  CROP  P10 P10_c01.jpg scan_box=592,1245,957,1317 size=700x138
2026-12-02 08:59:57 UTC  CROP  P11 P11_c01.jpg scan_box=158,1574,388,1646 size=700x219 on=G04
2026-12-02 08:59:57 UTC  CROP  P12 P12_c01.jpg scan_box=232,1723,446,1809 size=700x281 on=G04
2026-12-02 08:59:57 UTC  CROP  P15 P15_c01.jpg scan_box=906,1761,1255,1812 size=700x102
2026-12-02 08:59:57 UTC  CROP  P16 P16_c01.jpg scan_box=517,1843,1198,1923 size=700x82
2026-12-02 08:59:58 UTC  CROP  P17 P17_c01.jpg scan_box=239,1910,451,1962 size=700x172
2026-12-02 08:59:58 UTC  CROP  P21 P21_c01.jpg scan_box=1451,1925,1632,2029 size=700x402 on=G05
2026-12-02 08:59:58 UTC  CROP  P22 P22_c01.jpg scan_box=1571,1980,1655,2036 size=700x467 on=G05
2026-12-02 08:59:58 UTC  CROP  P24 P24_c01.jpg scan_box=823,2035,1040,2086 size=700x165 on=G05
2026-12-02 08:59:58 UTC  CROP  P25 P25_c01.jpg scan_box=281,2073,833,2152 size=700x100
2026-12-02 08:59:59 UTC  CROP  P26 P26_c01.jpg scan_box=1010,846,1631,1031 size=700x209 on=G03
2026-12-02 08:59:59 UTC  CROP  P28 P28_c01.jpg scan_box=174,1907,268,2024 size=562x700 on=G05
2026-12-02 08:59:59 UTC  CROP  P29 P29_c01.jpg scan_box=38,2067,126,2142 size=700x597 on=G05
2026-12-02 09:02:21 UTC  READINGS  places=24 letters=45 seen_sha256=0d423f4d0ac43241dd1efcb34a0819999bba457faf235ef8f980050b01adf429
2026-12-02 09:03:26 UTC  CROP  P15 P15_c02.jpg scan_box=1199,1752,1560,1816 size=700x124
2026-12-02 09:03:26 UTC  CROP  P16 P16_c02.jpg scan_box=868,1840,1564,1904 size=700x64
2026-12-02 09:03:26 UTC  CROP  P18 P18_c01.jpg scan_box=328,1986,396,2026 size=700x412 on=G05
2026-12-02 09:03:26 UTC  CROP  P19 P19_c01.jpg scan_box=330,2011,404,2062 size=700x482 on=G05
2026-12-02 09:03:27 UTC  CROP  P26 P26_c02.jpg scan_box=129,129,227,249 size=572x700 on=G01
2026-12-02 09:03:27 UTC  CROP  P28 P28_c02.jpg scan_box=1491,903,1618,1001 size=700x540 on=G03
2026-12-02 09:03:27 UTC  CROP  P29 P29_c02.jpg scan_box=41,376,215,443 size=700x270 on=G01
2026-12-02 09:05:40 UTC  CROP  X02 X02_c01.jpg scan_box=184,1738,268,2126 size=152x700 on=G04
2026-12-02 09:07:21 UTC  APPLY  places=24 changed=15 page_sha256=bad8faedef983598f7bf640b4bf9b52aa5109af575bbefa7e1d64dbc18f0ad5c answers_sha256=c4fc5b024515f8d974be38972aa108aea0540d7eef577cd5431f1b313ff34894 unknown_commands=0
2026-12-02 09:07:21 UTC  DONE  all conditions hold
2026-12-02 09:40:28 UTC  DONE  all conditions hold
```
