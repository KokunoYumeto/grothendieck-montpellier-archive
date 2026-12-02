# How the run worked: P84_03_84_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_03_84_015

Page: cote 84, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 08:43:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 20 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:36:56 UTC  PLACES  places=27 pictures=4 his=0 placed_by_map=29
2026-12-01 18:38:13 UTC  CROP  P03 P03_c01.jpg scan_box=1034,168,1352,257 size=700x196
2026-12-01 18:38:14 UTC  CROP  P04 P04_c01.jpg scan_box=790,297,1244,359 size=700x96
2026-12-01 18:38:15 UTC  CROP  P05 P05_c01.jpg scan_box=319,349,993,427 size=700x81
2026-12-01 18:38:15 UTC  CROP  P06 P06_c01.jpg scan_box=411,420,740,502 size=700x174
2026-12-01 18:38:16 UTC  CROP  P08 P08_c01.jpg scan_box=498,702,811,791 size=700x199
2026-12-01 18:38:17 UTC  CROP  P08 P08_c02.jpg scan_box=499,794,772,884 size=700x231
2026-12-01 18:38:18 UTC  CROP  P09 P09_c01.jpg scan_box=890,944,1181,1036 size=700x221
2026-12-01 18:38:18 UTC  CROP  P11 P11_c01.jpg scan_box=555,1101,1077,1251 size=700x201
2026-12-01 18:38:19 UTC  CROP  P12 P12_c01.jpg scan_box=712,1288,854,1364 size=700x375
2026-12-01 18:38:20 UTC  CROP  P14 P14_c01.jpg scan_box=647,1512,825,1600 size=700x346
2026-12-01 18:38:20 UTC  CROP  P17 P17_c01.jpg scan_box=1238,1644,1591,1709 size=700x129
2026-12-01 18:38:20 UTC  CROP  P20 P20_c01.jpg scan_box=1142,1810,1225,1889 size=700x666
2026-12-01 18:38:21 UTC  CROP  P21 P21_c01.jpg scan_box=406,1945,771,2039 size=700x180 on=G04
2026-12-01 18:38:22 UTC  CROP  P22 P22_c01.jpg scan_box=841,1934,1029,2008 size=700x276 on=G04
2026-12-01 18:38:22 UTC  CROP  P23 P23_c01.jpg scan_box=1458,1934,1587,1991 size=700x309 on=G04
2026-12-01 18:38:23 UTC  CROP  P24 P24_c01.jpg scan_box=1174,1913,1592,2025 size=700x188
2026-12-01 18:38:23 UTC  CROP  P25 P25_c01.jpg scan_box=769,2012,1525,2124 size=700x104
2026-12-01 18:38:24 UTC  CROP  P26 P26_c01.jpg scan_box=870,2068,1252,2173 size=700x192
2026-12-01 18:38:24 UTC  CROP  P27 P27_c01.jpg scan_box=1569,2189,1660,2265 size=700x585
2026-12-01 18:38:25 UTC  CROP  P28 P28_c01.jpg scan_box=444,2266,541,2341 size=700x541
2026-12-01 18:38:25 UTC  CROP  P30 P30_c01.jpg scan_box=16,1762,346,2059 size=700x630 on=G04
2026-12-01 18:39:27 UTC  CROP  P30 P30_c02.jpg scan_box=26,1906,243,2047 size=700x455 on=G04
2026-12-01 18:40:34 UTC  READINGS  places=27 letters=54 seen_sha256=328dd8def668cc80e19463a30bd47223cd1f4a14a30a735efdbaaf706440ec48
2026-12-01 18:41:02 UTC  CROP  P08 P08_c03.jpg scan_box=608,795,766,884 size=700x394
2026-12-01 18:41:04 UTC  CROP  P23 P23_c02.jpg scan_box=1285,1896,1588,1953 size=700x132 on=G04
2026-12-01 18:41:05 UTC  CROP  P24 P24_c02.jpg scan_box=261,1951,805,2042 size=700x117
2026-12-01 18:42:47 UTC  CROP  P21 P21_c02.jpg scan_box=292,1948,946,2013 size=700x70 on=G04
2026-12-01 18:42:47 UTC  CROP  P30 P30_c03.jpg scan_box=35,2000,119,2083 size=700x692 on=G04
2026-12-01 18:44:41 UTC  APPLY  places=27 changed=12 page_sha256=9c8525618f6a5475e9454a01411533016ced140a9ae442a037992f177e15180c answers_sha256=1ee011275ad41c3da83c332087eacc9ac831bd38846a86c2fe5e0b217d6c44e1 unknown_commands=0
2026-12-01 18:44:41 UTC  DONE  all conditions hold
2026-12-02 08:12:01 UTC  DONE  all conditions hold
2026-12-02 08:16:36 UTC  APPLY  places=27 changed=12 page_sha256=9c8525618f6a5475e9454a01411533016ced140a9ae442a037992f177e15180c answers_sha256=1ee011275ad41c3da83c332087eacc9ac831bd38846a86c2fe5e0b217d6c44e1 unknown_commands=0
2026-12-02 08:16:36 UTC  DONE  all conditions hold
2026-12-02 08:38:59 UTC  DONE  all conditions hold
2026-12-02 08:40:59 UTC  CROP  X02 X02_c01.jpg scan_box=595,1935,1142,2032 size=700x124 on=G04
2026-12-02 08:40:59 UTC  CROP  X03 X03_c01.jpg scan_box=1287,1892,1503,1953 size=700x198 on=G04
2026-12-02 08:41:41 UTC  APPLY  places=27 changed=12 page_sha256=9c8525618f6a5475e9454a01411533016ced140a9ae442a037992f177e15180c answers_sha256=9db829eb5b16008bd951c1110acc641362cd9f6c1d1a4bec74dcbca80641185e unknown_commands=0
2026-12-02 08:41:42 UTC  DONE  all conditions hold
2026-12-02 08:41:43 UTC  DONE  all conditions hold
2026-12-02 08:43:25 UTC  DONE  all conditions hold
```
