# How the run worked: Q105_05_105_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_05_105_022

Page: cote 105, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 3 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:22:55 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=24
2026-12-02 11:24:33 UTC  CROP  P01 P01_c01.jpg scan_box=1229,197,1621,321 size=700x221
2026-12-02 11:24:33 UTC  CROP  P02 P02_c01.jpg scan_box=444,388,551,480 size=700x602
2026-12-02 11:24:33 UTC  CROP  P03 P03_c01.jpg scan_box=781,486,933,606 size=700x553
2026-12-02 11:24:34 UTC  CROP  P04 P04_c01.jpg scan_box=1616,451,1983,578 size=700x242
2026-12-02 11:24:34 UTC  CROP  P05 P05_c01.jpg scan_box=307,587,718,706 size=700x203
2026-12-02 11:24:34 UTC  CROP  P06 P06_c01.jpg scan_box=1569,643,1751,697 size=700x208
2026-12-02 11:24:34 UTC  CROP  P09 P09_c01.jpg scan_box=562,759,1069,868 size=700x150
2026-12-02 11:24:34 UTC  CROP  P10 P10_c01.jpg scan_box=1494,749,1755,864 size=700x308
2026-12-02 11:24:34 UTC  CROP  P13 P13_c01.jpg scan_box=1292,1540,1734,1665 size=700x198
2026-12-02 11:24:35 UTC  CROP  P17 P17_c01.jpg scan_box=1412,2295,1584,2409 size=700x464
2026-12-02 11:24:35 UTC  CROP  P18 P18_c01.jpg scan_box=1875,2306,2071,2407 size=700x361
2026-12-02 11:24:35 UTC  CROP  P19 P19_c01.jpg scan_box=325,2415,745,2535 size=700x200
2026-12-02 11:24:35 UTC  CROP  P20 P20_c01.jpg scan_box=1022,2399,1477,2505 size=700x163
2026-12-02 11:24:36 UTC  CROP  P22 P22_c01.jpg scan_box=963,2768,1199,2859 size=700x270 on=G06
2026-12-02 11:24:36 UTC  CROP  P23 P23_c01.jpg scan_box=1485,2777,1653,2856 size=700x329
2026-12-02 11:24:36 UTC  CROP  P24 P24_c01.jpg scan_box=1289,2864,1583,2928 size=700x152
2026-12-02 11:26:01 UTC  READINGS  places=20 letters=39 seen_sha256=1bc037fcf87aea49fa74c96b0dec9d0fea52874c0c1d965ccb2c2d4411851f3f
2026-12-02 11:28:34 UTC  CROP  X01 X01_c01.jpg scan_box=1900,552,2185,684 size=700x324 on=G01
2026-12-02 11:28:34 UTC  CROP  X02 X02_c01.jpg scan_box=1942,549,2176,672 size=700x368 on=G01
2026-12-02 11:31:31 UTC  APPLY  places=20 changed=9 page_sha256=705d615246226dd4589299729a503b9eff11be267801a9cb077dccbaaba05dff answers_sha256=06677162b5453738e0eae3be41188eff2d8e6a22a04b2320916e80fc26177598 unknown_commands=0
2026-12-02 11:31:31 UTC  DONE  all conditions hold
2026-12-02 12:07:52 UTC  DONE  all conditions hold
```
