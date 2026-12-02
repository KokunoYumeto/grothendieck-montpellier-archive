# How the run worked: P79_06_79_152

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_06_79_152

Page: cote 79, scan 152. Written by tools/done.py from out/progress.log, 2026-12-02 08:37:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:31 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=15
2026-12-02 08:18:15 UTC  CROP  P01 P01_c01.jpg scan_box=612,56,1158,166 size=700x141
2026-12-02 08:18:15 UTC  CROP  P01 P01_c02.jpg scan_box=623,159,819,303 size=700x514
2026-12-02 08:18:15 UTC  CROP  P01 P01_c03.jpg scan_box=787,237,1231,343 size=700x167
2026-12-02 08:18:15 UTC  CROP  P03 P03_c01.jpg scan_box=1457,488,1631,562 size=700x298
2026-12-02 08:18:16 UTC  CROP  P04 P04_c01.jpg scan_box=394,699,732,808 size=700x226
2026-12-02 08:18:16 UTC  CROP  P04 P04_c02.jpg scan_box=743,916,1150,1034 size=700x203
2026-12-02 08:18:16 UTC  CROP  P04 P04_c03.jpg scan_box=1149,800,1438,949 size=700x361
2026-12-02 08:18:16 UTC  CROP  P05 P05_c01.jpg scan_box=313,1076,701,1198 size=700x220
2026-12-02 08:18:16 UTC  CROP  P06 P06_c01.jpg scan_box=609,1173,979,1293 size=700x227 on=G03
2026-12-02 08:18:16 UTC  CROP  P06 P06_c02.jpg scan_box=1073,1187,1656,1380 size=700x232 on=G03
2026-12-02 08:18:17 UTC  CROP  P07 P07_c01.jpg scan_box=500,1508,1086,1716 size=700x248
2026-12-02 08:18:17 UTC  CROP  P07 P07_c02.jpg scan_box=999,1460,1571,1640 size=700x220
2026-12-02 08:18:17 UTC  CROP  P10 P10_c01.jpg scan_box=726,1748,888,1851 size=700x445
2026-12-02 08:18:17 UTC  CROP  P11 P11_c01.jpg scan_box=507,1854,669,1981 size=700x549
2026-12-02 08:18:17 UTC  CROP  P12 P12_c01.jpg scan_box=777,1804,968,1919 size=700x421
2026-12-02 08:18:17 UTC  CROP  P13 P13_c01.jpg scan_box=1035,1745,1645,1871 size=700x145
2026-12-02 08:18:17 UTC  CROP  P14 P14_c01.jpg scan_box=568,1947,1062,2179 size=700x329 on=G04
2026-12-02 08:18:17 UTC  CROP  P14 P14_c02.jpg scan_box=1080,1904,1442,2152 size=700x480 on=G04
2026-12-02 08:18:18 UTC  CROP  P15 P15_c01.jpg scan_box=457,2190,888,2332 size=700x231
2026-12-02 08:18:18 UTC  CROP  P15 P15_c02.jpg scan_box=1069,2124,1680,2329 size=700x235
2026-12-02 08:18:18 UTC  CROP  P16 P16_c01.jpg scan_box=186,936,637,1113 size=700x275
2026-12-02 08:18:18 UTC  CROP  P17 P17_c01.jpg scan_box=25,1623,283,1833 size=700x570
2026-12-02 08:18:18 UTC  CROP  P17 P17_c02.jpg scan_box=15,1800,254,2080 size=598x700
2026-12-02 08:20:15 UTC  READINGS  places=14 letters=28 seen_sha256=4ea0ef3ff6a728d8fa26c5285e4a728372bad860cfb66c888d4af771238da3c6
2026-12-02 08:24:01 UTC  APPLY  places=14 changed=4 page_sha256=41e0f3ccb517aeec2730087d8acfd515d9e62ee9c7faa6ffe10d6f4ac7dc6fb2 answers_sha256=c6f545b127cb2e7320439dcb9101adb7a14db920cc2f7a8c482afb17a4dec159 unknown_commands=0
2026-12-02 08:24:01 UTC  DONE  all conditions hold
2026-12-02 08:37:36 UTC  DONE  all conditions hold
```
