# How the run worked: Q133_06_133_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_06_133_042

Page: cote 133, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:56:46 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=31
2026-12-02 12:58:19 UTC  CROP  P01 P01_c01.jpg scan_box=150,165,248,248 size=700x593
2026-12-02 12:58:19 UTC  CROP  P01 P01_c02.jpg scan_box=347,169,443,235 size=700x481
2026-12-02 12:58:19 UTC  CROP  P03 P03_c01.jpg scan_box=321,343,535,410 size=700x219
2026-12-02 12:58:20 UTC  CROP  P05 P05_c01.jpg scan_box=993,417,1307,490 size=700x163
2026-12-02 12:58:20 UTC  CROP  P06 P06_c01.jpg scan_box=529,533,1021,866 size=700x474
2026-12-02 12:58:21 UTC  CROP  P07 P07_c01.jpg scan_box=727,581,837,697 size=664x700
2026-12-02 12:58:21 UTC  CROP  P08 P08_c01.jpg scan_box=737,562,953,632 size=700x227
2026-12-02 12:58:21 UTC  CROP  P09 P09_c01.jpg scan_box=807,530,986,706 size=700x688
2026-12-02 12:58:22 UTC  CROP  P10 P10_c01.jpg scan_box=538,635,757,749 size=700x364
2026-12-02 12:58:22 UTC  CROP  P11 P11_c01.jpg scan_box=661,713,785,815 size=700x576
2026-12-02 12:58:22 UTC  CROP  P12 P12_c01.jpg scan_box=740,668,853,807 size=569x700
2026-12-02 12:58:23 UTC  CROP  P13 P13_c01.jpg scan_box=763,745,959,817 size=700x257
2026-12-02 12:58:24 UTC  CROP  P14 P14_c01.jpg scan_box=196,874,327,939 size=700x347
2026-12-02 12:58:24 UTC  CROP  P15 P15_c01.jpg scan_box=1063,874,1246,948 size=700x283
2026-12-02 12:58:24 UTC  CROP  P16 P16_c01.jpg scan_box=1143,965,1403,1028 size=700x170
2026-12-02 12:58:25 UTC  CROP  P17 P17_c01.jpg scan_box=725,1166,1281,1238 size=700x91
2026-12-02 12:58:25 UTC  CROP  P18 P18_c01.jpg scan_box=1448,1172,1664,1241 size=700x224
2026-12-02 12:58:26 UTC  CROP  P19 P19_c01.jpg scan_box=1370,1270,1661,1365 size=700x229
2026-12-02 12:58:27 UTC  CROP  P20 P20_c01.jpg scan_box=300,1368,603,1423 size=700x127
2026-12-02 12:58:27 UTC  CROP  P22 P22_c01.jpg scan_box=964,1571,1063,1642 size=700x502
2026-12-02 12:58:28 UTC  CROP  P23 P23_c01.jpg scan_box=470,1633,609,1726 size=700x468
2026-12-02 12:58:28 UTC  CROP  P25 P25_c01.jpg scan_box=515,1710,673,1796 size=700x381
2026-12-02 12:58:28 UTC  CROP  P26 P26_c01.jpg scan_box=661,1730,761,1787 size=700x399
2026-12-02 12:58:29 UTC  CROP  P28 P28_c01.jpg scan_box=508,1876,656,1952 size=700x359
2026-12-02 12:58:29 UTC  CROP  P29 P29_c01.jpg scan_box=988,1894,1085,1956 size=700x447
2026-12-02 12:58:29 UTC  CROP  P33 P33_c01.jpg scan_box=1112,2064,1429,2147 size=700x183
2026-12-02 12:58:29 UTC  CROP  P36 P36_c01.jpg scan_box=1337,2250,1627,2335 size=700x205
2026-12-02 13:00:37 UTC  READINGS  places=26 letters=50 seen_sha256=9b534a9e32afb48a2ea5468618ac5f8ba8e9a56c7273e94af8b44817b630308a
2026-12-02 13:04:03 UTC  CROP  P01 P01_c03.jpg scan_box=918,164,998,238 size=700x648
2026-12-02 13:04:03 UTC  CROP  X01 X01_c01.jpg scan_box=580,870,708,944 size=700x405 on=G02
2026-12-02 13:07:19 UTC  APPLY  places=26 changed=11 page_sha256=774b7c492b64cb57e5fd89236c4ff7d738cda9954bb4a578e1024c1b3690bc47 answers_sha256=ee74f6de896610d54c8152774f8f9346199f580d3b8ea30023f03565cc753b37 unknown_commands=0
2026-12-02 13:07:19 UTC  DONE  all conditions hold
2026-12-02 13:10:16 UTC  APPLY  places=26 changed=12 page_sha256=c5570bc5d9ad7e4115feb86ea5d40506ef299119da3453b026b48a692453ab97 answers_sha256=1acfb11428c3e3ab4b176a0d57573e7bf17e32bb4b49a3881da71f8c0a313cb7 unknown_commands=0
2026-12-02 13:10:16 UTC  DONE  all conditions hold
2026-12-02 13:11:08 UTC  DONE  all conditions hold
```
