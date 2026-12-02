# How the run worked: Q85_01_85_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_01_85_005

Page: cote 85, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 14 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 7 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:40 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=44
2026-12-02 08:32:35 UTC  CROP  P02 P02_c01.jpg scan_box=818,22,886,64 size=700x432
2026-12-02 08:32:36 UTC  CROP  P04 P04_c01.jpg scan_box=1513,21,1660,68 size=700x224
2026-12-02 08:32:36 UTC  CROP  P07 P07_c01.jpg scan_box=1205,67,1474,109 size=700x109
2026-12-02 08:32:36 UTC  CROP  P08 P08_c01.jpg scan_box=547,52,652,102 size=700x333
2026-12-02 08:32:36 UTC  CROP  P09 P09_c01.jpg scan_box=559,81,1152,147 size=700x78
2026-12-02 08:32:36 UTC  CROP  P09 P09_c02.jpg scan_box=1196,93,1628,167 size=700x120
2026-12-02 08:32:37 UTC  CROP  P10 P10_c01.jpg scan_box=204,179,375,220 size=700x168
2026-12-02 08:32:37 UTC  CROP  P19 P19_c01.jpg scan_box=318,477,831,738 size=700x356
2026-12-02 08:32:37 UTC  CROP  P19 P19_c02.jpg scan_box=82,566,831,673 size=700x100
2026-12-02 08:32:37 UTC  CROP  P20 P20_c01.jpg scan_box=104,704,532,844 size=700x229
2026-12-02 08:32:37 UTC  CROP  P22 P22_c01.jpg scan_box=241,906,636,1002 size=700x170
2026-12-02 08:32:37 UTC  CROP  P23 P23_c01.jpg scan_box=566,973,1121,1098 size=700x158
2026-12-02 08:32:38 UTC  CROP  P24 P24_c01.jpg scan_box=726,1150,800,1212 size=700x586
2026-12-02 08:32:38 UTC  CROP  P25 P25_c01.jpg scan_box=580,1217,1026,1315 size=700x154
2026-12-02 08:32:38 UTC  CROP  P26 P26_c01.jpg scan_box=663,1331,933,1407 size=700x197
2026-12-02 08:32:38 UTC  CROP  P27 P27_c01.jpg scan_box=708,1413,939,1463 size=700x152
2026-12-02 08:32:38 UTC  CROP  P31 P31_c01.jpg scan_box=1490,1674,1656,1753 size=700x333
2026-12-02 08:32:38 UTC  CROP  P32 P32_c01.jpg scan_box=578,1756,670,1821 size=700x495
2026-12-02 08:32:38 UTC  CROP  P33 P33_c01.jpg scan_box=842,1742,1278,1819 size=700x124
2026-12-02 08:32:39 UTC  CROP  P33 P33_c02.jpg scan_box=1253,1740,1656,1818 size=700x135
2026-12-02 08:32:39 UTC  CROP  P36 P36_c01.jpg scan_box=387,2098,453,2161 size=700x668
2026-12-02 08:32:39 UTC  CROP  P37 P37_c01.jpg scan_box=523,2071,751,2130 size=700x181
2026-12-02 08:32:39 UTC  CROP  P38 P38_c01.jpg scan_box=465,2094,515,2157 size=556x700
2026-12-02 08:32:39 UTC  CROP  P40 P40_c01.jpg scan_box=807,2094,884,2140 size=700x418
2026-12-02 08:32:39 UTC  CROP  P42 P42_c01.jpg scan_box=550,2161,648,2247 size=700x614
2026-12-02 08:32:40 UTC  CROP  P45 P45_c01.jpg scan_box=0,637,315,1033 size=557x700
2026-12-02 08:34:00 UTC  READINGS  places=23 letters=46 seen_sha256=e7185896717a22d92ccdf72a56b614dacfe13780d0fe5b09ea4a5b273d33c3fa
2026-12-02 08:34:53 UTC  CROP  P05 P05_c01.jpg scan_box=1522,55,1648,89 size=700x189 on=G01
2026-12-02 08:34:53 UTC  CROP  P20 P20_c02.jpg scan_box=346,584,840,673 size=700x126 on=G02
2026-12-02 08:37:09 UTC  APPLY  places=23 changed=14 page_sha256=f209cadf6f589073f1d4dceaf662b98f12cb4c7d885579e49a05601a9a5942cb answers_sha256=0cf1b7846668ca41a877a48f458b6d86904c1a18d318817ead3bd8d430aa7af0 unknown_commands=0
2026-12-02 08:37:09 UTC  DONE  all conditions hold
2026-12-02 08:55:47 UTC  DONE  all conditions hold
2026-12-02 09:01:23 UTC  DONE  all conditions hold
```
