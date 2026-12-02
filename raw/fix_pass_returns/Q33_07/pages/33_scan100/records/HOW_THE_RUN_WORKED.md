# How the run worked: Q33_07_33_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_07_33_100

Page: cote 33, scan 100. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:35:18 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=28
2026-12-02 12:36:52 UTC  CROP  P01 P01_c01.jpg scan_box=1204,63,1277,156 size=549x700
2026-12-02 12:36:52 UTC  CROP  P01 P01_c02.jpg scan_box=1435,88,1533,165 size=700x550
2026-12-02 12:36:52 UTC  CROP  P02 P02_c01.jpg scan_box=1176,395,1441,468 size=700x193
2026-12-02 12:36:52 UTC  CROP  P03 P03_c01.jpg scan_box=716,520,1161,582 size=700x98
2026-12-02 12:36:52 UTC  CROP  P06 P06_c01.jpg scan_box=1494,661,1698,754 size=700x319 on=G03
2026-12-02 12:36:52 UTC  CROP  P07 P07_c01.jpg scan_box=558,756,929,837 size=700x153
2026-12-02 12:36:53 UTC  CROP  P08 P08_c01.jpg scan_box=1086,765,1213,833 size=700x375
2026-12-02 12:36:53 UTC  CROP  P09 P09_c01.jpg scan_box=1213,756,1407,831 size=700x271
2026-12-02 12:36:53 UTC  CROP  P10 P10_c01.jpg scan_box=1527,748,1631,823 size=700x505
2026-12-02 12:36:53 UTC  CROP  P11 P11_c01.jpg scan_box=354,818,732,872 size=700x100 on=G03
2026-12-02 12:36:53 UTC  CROP  P13 P13_c01.jpg scan_box=361,932,732,1021 size=700x168
2026-12-02 12:36:54 UTC  CROP  P14 P14_c01.jpg scan_box=800,948,1099,1031 size=700x194
2026-12-02 12:36:54 UTC  CROP  P15 P15_c01.jpg scan_box=1149,1005,1227,1067 size=700x556
2026-12-02 12:36:54 UTC  CROP  P16 P16_c01.jpg scan_box=527,1146,620,1206 size=700x452
2026-12-02 12:36:54 UTC  CROP  P17 P17_c01.jpg scan_box=1085,1110,1164,1175 size=700x576
2026-12-02 12:36:54 UTC  CROP  P18 P18_c01.jpg scan_box=965,1258,1220,1370 size=700x307
2026-12-02 12:36:55 UTC  CROP  P19 P19_c01.jpg scan_box=1370,1450,1490,1530 size=700x467
2026-12-02 12:36:55 UTC  CROP  P21 P21_c01.jpg scan_box=381,1733,899,1814 size=700x109
2026-12-02 12:36:55 UTC  CROP  P22 P22_c01.jpg scan_box=773,1762,1003,1861 size=700x301
2026-12-02 12:36:55 UTC  CROP  P25 P25_c01.jpg scan_box=385,1946,620,2061 size=700x343
2026-12-02 12:36:55 UTC  CROP  P26 P26_c01.jpg scan_box=708,2065,924,2148 size=700x269
2026-12-02 12:36:55 UTC  CROP  P27 P27_c01.jpg scan_box=1004,2049,1253,2125 size=700x214
2026-12-02 12:36:56 UTC  CROP  P28 P28_c01.jpg scan_box=905,2127,1124,2200 size=700x233
2026-12-02 12:38:07 UTC  CROP  P08 P08_c02.jpg scan_box=1056,760,1217,830 size=700x304 on=G03
2026-12-02 12:38:07 UTC  CROP  P14 P14_c02.jpg scan_box=567,944,1101,1074 size=700x170
2026-12-02 12:38:07 UTC  CROP  P29 P29_c01.jpg scan_box=43,11,173,110 size=700x533 on=page.jpg
2026-12-02 12:38:07 UTC  CROP  P01 P01_c03.jpg scan_box=39,196,145,303 size=693x700 on=page.jpg
2026-12-02 12:39:50 UTC  READINGS  places=22 letters=43 seen_sha256=23257c41baf3415eb1c2c69492d4f664e8d691f266b82270565c79aec4735270
2026-12-02 12:43:58 UTC  APPLY  places=22 changed=15 page_sha256=93284ea4646b3e5be23e46a0cbb6a66cd1550c10d7836353d8e1fa2ae4243dfd answers_sha256=00481b5c273dbbd20ef7b421c78090877096c119c346b6f004148926669d5f50 unknown_commands=0
2026-12-02 12:43:58 UTC  DONE  all conditions hold
2026-12-02 12:57:34 UTC  APPLY  places=22 changed=15 page_sha256=a2f0eb8fd320c4d0f93670cec0bbd7cd1399216915cf1bd76eca8ea1710f0651 answers_sha256=b1ced36317094dd423104d323a8327700585bccd36d4b90ff3adb46954d24aed unknown_commands=0
2026-12-02 12:57:34 UTC  DONE  all conditions hold
2026-12-02 13:00:20 UTC  DONE  all conditions hold
2026-12-02 13:04:28 UTC  DONE  all conditions hold
```
