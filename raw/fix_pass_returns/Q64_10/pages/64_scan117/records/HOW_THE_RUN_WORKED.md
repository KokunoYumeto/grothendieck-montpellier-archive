# How the run worked: Q64_10_64_117

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_10_64_117

Page: cote 64, scan 117. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 8 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:30:44 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=25
2026-12-02 11:33:10 UTC  CROP  P01 P01_c01.jpg scan_box=1406,51,1483,117 size=700x600
2026-12-02 11:33:10 UTC  CROP  P02 P02_c01.jpg scan_box=1503,41,1656,147 size=700x485
2026-12-02 11:33:10 UTC  CROP  P03 P03_c01.jpg scan_box=921,119,1012,192 size=700x562
2026-12-02 11:33:10 UTC  CROP  P04 P04_c01.jpg scan_box=483,227,755,314 size=700x224
2026-12-02 11:33:11 UTC  CROP  P04 P04_c02.jpg scan_box=663,222,1189,402 size=700x240
2026-12-02 11:33:11 UTC  CROP  P05 P05_c01.jpg scan_box=633,410,889,520 size=700x301
2026-12-02 11:33:11 UTC  CROP  P07 P07_c01.jpg scan_box=626,540,870,615 size=700x215
2026-12-02 11:33:11 UTC  CROP  P08 P08_c01.jpg scan_box=1016,605,1165,685 size=700x376
2026-12-02 11:33:12 UTC  CROP  P09 P09_c01.jpg scan_box=1219,605,1331,672 size=700x419
2026-12-02 11:33:12 UTC  CROP  P10 P10_c01.jpg scan_box=584,746,820,836 size=700x267
2026-12-02 11:33:12 UTC  CROP  P12 P12_c01.jpg scan_box=1438,775,1541,854 size=700x537
2026-12-02 11:33:12 UTC  CROP  P13 P13_c01.jpg scan_box=587,912,855,1009 size=700x253
2026-12-02 11:33:12 UTC  CROP  P15 P15_c01.jpg scan_box=617,1131,771,1203 size=700x327
2026-12-02 11:33:13 UTC  CROP  P18 P18_c01.jpg scan_box=1033,1199,1116,1273 size=700x624
2026-12-02 11:33:13 UTC  CROP  P20 P20_c01.jpg scan_box=1060,1298,1384,1405 size=700x231
2026-12-02 11:33:13 UTC  CROP  P21 P21_c01.jpg scan_box=595,1542,753,1665 size=700x545
2026-12-02 11:33:13 UTC  CROP  P22 P22_c01.jpg scan_box=625,1749,1040,1927 size=700x300
2026-12-02 11:33:13 UTC  CROP  P22 P22_c02.jpg scan_box=515,1965,1155,2068 size=700x113
2026-12-02 11:33:13 UTC  CROP  P22 P22_c03.jpg scan_box=1199,1953,1508,2033 size=700x181
2026-12-02 11:33:14 UTC  CROP  P23 P23_c01.jpg scan_box=203,2112,321,2224 size=700x664
2026-12-02 11:33:14 UTC  CROP  P24 P24_c01.jpg scan_box=420,2109,534,2197 size=700x540
2026-12-02 11:36:19 UTC  READINGS  places=20 letters=39 seen_sha256=f0cd4626615b14fe7f60b54e6ebfe62f819c3bd2909bd43116b61152ef58a9bd
2026-12-02 11:38:45 UTC  CROP  P04 P04_c03.jpg scan_box=742,314,1165,402 size=700x146
2026-12-02 11:42:34 UTC  APPLY  places=20 changed=7 page_sha256=75d7cd3f13d482a5a0f8b986065f9ff925aba6182a4ed157a5e98dfb8f0bd018 answers_sha256=db09f8adeae90f8f86d60634ed074a6af33e4c950e19b2633769472f76f67d58 unknown_commands=0
2026-12-02 11:42:34 UTC  DONE  all conditions hold
2026-12-02 12:09:34 UTC  DONE  all conditions hold
```
