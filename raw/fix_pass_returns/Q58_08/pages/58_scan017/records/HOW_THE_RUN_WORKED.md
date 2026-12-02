# How the run worked: Q58_08_58_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_08_58_017

Page: cote 58, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:34:19 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=24
2026-12-02 08:35:11 UTC  CROP  P01 P01_c01.jpg scan_box=910,134,1660,316 size=700x170
2026-12-02 08:35:11 UTC  CROP  P02 P02_c01.jpg scan_box=952,431,1571,521 size=700x102
2026-12-02 08:35:11 UTC  CROP  P03 P03_c01.jpg scan_box=1467,513,1630,589 size=700x326
2026-12-02 08:35:11 UTC  CROP  P04 P04_c01.jpg scan_box=771,585,881,653 size=700x433
2026-12-02 08:35:11 UTC  CROP  P05 P05_c01.jpg scan_box=975,607,1104,690 size=700x450
2026-12-02 08:35:11 UTC  CROP  P06 P06_c01.jpg scan_box=939,717,1182,791 size=700x213
2026-12-02 08:35:12 UTC  CROP  P07 P07_c01.jpg scan_box=929,777,1116,889 size=700x419
2026-12-02 08:35:12 UTC  CROP  P08 P08_c01.jpg scan_box=406,891,680,977 size=700x220
2026-12-02 08:35:12 UTC  CROP  P13 P13_c01.jpg scan_box=1015,1244,1164,1331 size=700x409
2026-12-02 08:35:12 UTC  CROP  P14 P14_c01.jpg scan_box=613,1386,947,1474 size=700x184
2026-12-02 08:35:12 UTC  CROP  P15 P15_c01.jpg scan_box=1241,1389,1624,1474 size=700x155
2026-12-02 08:35:12 UTC  CROP  P16 P16_c01.jpg scan_box=765,1573,1011,1681 size=700x307
2026-12-02 08:35:12 UTC  CROP  P17 P17_c01.jpg scan_box=1376,1568,1655,1665 size=700x243
2026-12-02 08:35:13 UTC  CROP  P18 P18_c01.jpg scan_box=473,1697,852,1803 size=700x196
2026-12-02 08:35:13 UTC  CROP  P19 P19_c01.jpg scan_box=506,1837,716,1902 size=700x217 on=G05
2026-12-02 08:35:13 UTC  CROP  P20 P20_c01.jpg scan_box=827,1816,1139,1890 size=700x166 on=G05
2026-12-02 08:35:13 UTC  CROP  P21 P21_c01.jpg scan_box=1305,1818,1525,1882 size=700x204 on=G05
2026-12-02 08:35:13 UTC  CROP  P23 P23_c01.jpg scan_box=541,1908,835,1983 size=700x179 on=G05
2026-12-02 08:35:13 UTC  CROP  P24 P24_c01.jpg scan_box=1278,1885,1546,1985 size=700x261
2026-12-02 08:36:58 UTC  READINGS  places=19 letters=38 seen_sha256=3cbb67898dba7c06e5d6bfea73bf7e64b33af9ee9b46e61619004266a16a9c11
2026-12-02 08:38:56 UTC  CROP  P01 P01_c02.jpg scan_box=1392,144,1664,234 size=700x232
2026-12-02 08:41:03 UTC  APPLY  places=19 changed=15 page_sha256=10a1cdb88ed43192e84867ad9dfae0753b2e1786828ce0516e0b3c1f938ff03e answers_sha256=4b419bfe37d077f7e1eb03417e6fbda2e57599547fcaa9c1421b0b06442fd0cb unknown_commands=0
2026-12-02 08:41:03 UTC  DONE  all conditions hold
2026-12-02 09:01:24 UTC  DONE  all conditions hold
```
