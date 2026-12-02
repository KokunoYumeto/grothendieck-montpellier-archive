# How the run worked: Q149s_01_149_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_01_149_026

Page: cote 149, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:48 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=24
2026-12-02 15:58:15 UTC  CROP  P02 P02_c01.jpg scan_box=457,338,998,465 size=700x164
2026-12-02 15:58:15 UTC  CROP  P03 P03_c01.jpg scan_box=1186,578,1609,679 size=700x167
2026-12-02 15:58:16 UTC  CROP  P04 P04_c01.jpg scan_box=650,867,1008,983 size=700x227
2026-12-02 15:58:16 UTC  CROP  P05 P05_c01.jpg scan_box=1114,812,1505,924 size=700x201
2026-12-02 15:58:16 UTC  CROP  P06 P06_c01.jpg scan_box=321,1082,451,1186 size=700x560
2026-12-02 15:58:17 UTC  CROP  P07 P07_c01.jpg scan_box=461,1116,688,1200 size=700x259
2026-12-02 15:58:17 UTC  CROP  P08 P08_c01.jpg scan_box=615,1160,760,1238 size=700x377
2026-12-02 15:58:18 UTC  CROP  P09 P09_c01.jpg scan_box=766,1236,921,1329 size=700x420
2026-12-02 15:58:18 UTC  CROP  P10 P10_c01.jpg scan_box=1266,1302,1565,1448 size=700x342
2026-12-02 15:58:18 UTC  CROP  P11 P11_c01.jpg scan_box=1124,1520,1536,1646 size=700x214
2026-12-02 15:58:19 UTC  CROP  P12 P12_c01.jpg scan_box=728,1789,812,1841 size=700x433 on=G05
2026-12-02 15:58:19 UTC  CROP  P13 P13_c01.jpg scan_box=897,1755,1011,1844 size=700x546 on=G05
2026-12-02 15:58:20 UTC  CROP  P14 P14_c01.jpg scan_box=1433,1687,1564,1788 size=700x540 on=G05
2026-12-02 15:58:20 UTC  CROP  P15 P15_c01.jpg scan_box=499,1908,661,1997 size=700x385
2026-12-02 15:58:20 UTC  CROP  P16 P16_c01.jpg scan_box=1256,1836,1474,1930 size=700x302
2026-12-02 15:58:21 UTC  CROP  P17 P17_c01.jpg scan_box=1483,1829,1628,1912 size=700x401
2026-12-02 15:58:21 UTC  CROP  P18 P18_c01.jpg scan_box=819,1922,1057,2008 size=700x253
2026-12-02 15:58:22 UTC  CROP  P19 P19_c01.jpg scan_box=589,1996,766,2091 size=700x376
2026-12-02 15:58:22 UTC  CROP  P19 P19_c02.jpg scan_box=903,1980,1045,2071 size=700x449
2026-12-02 15:58:23 UTC  CROP  P21 P21_c01.jpg scan_box=619,2145,770,2236 size=700x422
2026-12-02 15:58:23 UTC  CROP  P21 P21_c02.jpg scan_box=926,2115,1063,2207 size=700x470
2026-12-02 15:58:23 UTC  CROP  P22 P22_c01.jpg scan_box=468,2268,539,2342 size=672x700
2026-12-02 15:58:24 UTC  CROP  P23 P23_c01.jpg scan_box=653,2256,921,2341 size=700x222
2026-12-02 16:00:21 UTC  READINGS  places=22 letters=39 seen_sha256=7473a3c97678685bc93e85680317f35c504e217d2653b48d851bb0682a07928b
2026-12-02 16:01:54 UTC  CROP  P02 P02_c02.jpg scan_box=827,484,954,557 size=700x402 on=G01
2026-12-02 16:03:05 UTC  APPLY  places=22 changed=11 page_sha256=a02b87506522b72ddd2b6ae86171fe171d3f134d6b18649c289a78974f9980fc answers_sha256=df17327246d42f9d8c0b5ff2417fd7d9b5632615de4161f74ae22bb0e8a4a7ee unknown_commands=0
2026-12-02 16:03:05 UTC  DONE  all conditions hold
```
