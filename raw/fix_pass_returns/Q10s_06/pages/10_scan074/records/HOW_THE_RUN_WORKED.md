# How the run worked: Q10s_06_10_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_06_10_074

Page: cote 10, scan 74. Written by tools/done.py from out/progress.log, 2026-12-02 15:44:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 8 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 12 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:36:53 UTC  PLACES  places=20 pictures=8 his=0 placed_by_map=42
2026-12-02 15:38:33 UTC  CROP  P01 P01_c01.jpg scan_box=622,99,826,163 size=700x220
2026-12-02 15:38:34 UTC  CROP  P02 P02_c01.jpg scan_box=325,233,447,294 size=700x350
2026-12-02 15:38:34 UTC  CROP  P05 P05_c01.jpg scan_box=789,424,1128,515 size=700x188
2026-12-02 15:38:34 UTC  CROP  P08 P08_c01.jpg scan_box=1118,750,1385,819 size=700x181
2026-12-02 15:38:34 UTC  CROP  P10 P10_c01.jpg scan_box=258,822,375,906 size=700x503
2026-12-02 15:38:34 UTC  CROP  P13 P13_c01.jpg scan_box=341,892,641,957 size=700x152
2026-12-02 15:38:34 UTC  CROP  P14 P14_c01.jpg scan_box=1155,884,1517,962 size=700x151
2026-12-02 15:38:35 UTC  CROP  P16 P16_c01.jpg scan_box=935,1025,1063,1088 size=700x345
2026-12-02 15:38:35 UTC  CROP  P17 P17_c01.jpg scan_box=1501,1028,1563,1078 size=700x565
2026-12-02 15:38:35 UTC  CROP  P21 P21_c01.jpg scan_box=799,1210,937,1298 size=700x446
2026-12-02 15:38:35 UTC  CROP  P24 P24_c01.jpg scan_box=1361,1368,1471,1424 size=700x356
2026-12-02 15:38:35 UTC  CROP  P26 P26_c01.jpg scan_box=357,1426,441,1476 size=700x417
2026-12-02 15:38:35 UTC  CROP  P27 P27_c01.jpg scan_box=800,1431,871,1483 size=700x513
2026-12-02 15:38:35 UTC  CROP  P28 P28_c01.jpg scan_box=871,1426,1248,1500 size=700x137
2026-12-02 15:38:36 UTC  CROP  P29 P29_c01.jpg scan_box=522,1495,732,1569 size=700x247
2026-12-02 15:38:36 UTC  CROP  P30 P30_c01.jpg scan_box=1110,1495,1172,1562 size=648x700
2026-12-02 15:38:36 UTC  CROP  P34 P34_c01.jpg scan_box=583,1597,1042,1651 size=700x82
2026-12-02 15:38:36 UTC  CROP  P34 P34_c02.jpg scan_box=1025,1602,1467,1656 size=700x86
2026-12-02 15:38:36 UTC  CROP  P38 P38_c01.jpg scan_box=642,1823,763,1886 size=700x364
2026-12-02 15:38:37 UTC  CROP  P40 P40_c01.jpg scan_box=557,1887,633,1952 size=700x599
2026-12-02 15:38:37 UTC  CROP  P43 P43_c01.jpg scan_box=15,1897,312,2129 size=700x547 on=page.jpg
2026-12-02 15:38:37 UTC  CROP  P43 P43_c02.jpg scan_box=243,2041,878,2137 size=700x106 on=page.jpg
2026-12-02 15:40:40 UTC  READINGS  places=20 letters=21 seen_sha256=532c92aa21ae49ffb6794679584a54c91cef701a36744a9aeb3127b37fc92a9a
2026-12-02 15:44:36 UTC  APPLY  places=20 changed=15 page_sha256=8cf11e0c51fad732b46a59fbfc2aecd1f98bb1fdc4320cd79ff433eb3f81da7a answers_sha256=a11a673deeed2bf67bf477abe0379a5ee3719c4b4eb29d12e5f7cf06c9f75ec9 unknown_commands=0
2026-12-02 15:44:36 UTC  DONE  all conditions hold
```
