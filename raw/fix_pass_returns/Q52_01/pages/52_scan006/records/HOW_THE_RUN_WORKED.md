# How the run worked: Q52_01_52_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q52_01_52_006

Page: cote 52, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 16 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:46:11 UTC  PLACES  places=24 pictures=8 his=0 placed_by_map=26
2026-12-02 11:48:06 UTC  CROP  P01 P01_c01.jpg scan_box=574,384,888,512 size=700x285
2026-12-02 11:48:06 UTC  CROP  P02 P02_c01.jpg scan_box=260,563,935,670 size=700x111
2026-12-02 11:48:07 UTC  CROP  P03 P03_c01.jpg scan_box=1079,556,1495,662 size=700x178
2026-12-02 11:48:07 UTC  CROP  P04 P04_c01.jpg scan_box=1473,594,1611,662 size=700x345 on=G01
2026-12-02 11:48:07 UTC  CROP  P05 P05_c01.jpg scan_box=1058,871,1675,1048 size=700x201
2026-12-02 11:48:07 UTC  CROP  P06 P06_c01.jpg scan_box=657,995,852,1069 size=700x266
2026-12-02 11:48:07 UTC  CROP  P07 P07_c01.jpg scan_box=1138,975,1650,1048 size=700x100
2026-12-02 11:48:08 UTC  CROP  P08 P08_c01.jpg scan_box=324,1005,1018,1106 size=700x102
2026-12-02 11:48:08 UTC  CROP  P09 P09_c01.jpg scan_box=1173,1026,1660,1077 size=700x73
2026-12-02 11:48:08 UTC  CROP  P10 P10_c01.jpg scan_box=731,1050,936,1124 size=700x253
2026-12-02 11:48:08 UTC  CROP  P11 P11_c01.jpg scan_box=1090,1046,1551,1118 size=700x109
2026-12-02 11:48:08 UTC  CROP  P12 P12_c01.jpg scan_box=1464,1044,1663,1110 size=700x232
2026-12-02 11:48:40 UTC  CROP  P13 P13_c01.jpg scan_box=491,1178,1226,1455 size=700x264
2026-12-02 11:48:40 UTC  CROP  P15 P15_c01.jpg scan_box=561,1563,1174,1672 size=700x124
2026-12-02 11:48:40 UTC  CROP  P17 P17_c01.jpg scan_box=486,1814,1180,1950 size=700x137
2026-12-02 11:48:40 UTC  CROP  P18 P18_c01.jpg scan_box=815,1931,1149,2011 size=700x168
2026-12-02 11:48:41 UTC  CROP  P19 P19_c01.jpg scan_box=1324,1932,1495,2012 size=700x327
2026-12-02 11:48:41 UTC  CROP  P20 P20_c01.jpg scan_box=378,2012,458,2105 size=602x700 on=G08
2026-12-02 11:48:41 UTC  CROP  P22 P22_c01.jpg scan_box=880,1994,1091,2082 size=700x292
2026-12-02 11:48:41 UTC  CROP  P23 P23_c01.jpg scan_box=1078,2027,1564,2087 size=700x86
2026-12-02 11:48:41 UTC  CROP  P25 P25_c01.jpg scan_box=584,2079,880,2138 size=700x140
2026-12-02 11:48:41 UTC  CROP  P27 P27_c01.jpg scan_box=30,779,254,999 size=700x688 on=G03
2026-12-02 11:48:42 UTC  CROP  P28 P28_c01.jpg scan_box=3,1047,301,1726 size=307x700
2026-12-02 11:48:42 UTC  CROP  P29 P29_c01.jpg scan_box=79,1903,283,2106 size=700x697 on=G08
2026-12-02 11:49:35 UTC  CROP  P09 P09_c02.jpg scan_box=291,1044,712,1121 size=700x128
2026-12-02 11:49:36 UTC  CROP  P12 P12_c02.jpg scan_box=1491,1039,1678,1108 size=700x258 on=page.jpg
2026-12-02 11:49:36 UTC  CROP  P28 P28_c02.jpg scan_box=7,1051,294,1284 size=700x568
2026-12-02 11:51:04 UTC  READINGS  places=24 letters=45 seen_sha256=e6de9eb3978805a9b0810ce0984e799d9e06f0d86701540369373058f3dec804
2026-12-02 11:57:28 UTC  APPLY  places=24 changed=16 page_sha256=5e034df4a39a29619d83e72e2751f6a551fa2ea5dec1c4b34ab919640bed12bc answers_sha256=56951aa630fb207f6ac936dfe37e50a7faefce5f201f249eff8e7a926df67953 unknown_commands=0
2026-12-02 11:57:29 UTC  DONE  all conditions hold
2026-12-02 12:10:45 UTC  APPLY  places=24 changed=16 page_sha256=5e034df4a39a29619d83e72e2751f6a551fa2ea5dec1c4b34ab919640bed12bc answers_sha256=0f8afc98dd1f99e129690404725b9296bde9280a3511e3fac5977a777770dd39 unknown_commands=0
2026-12-02 12:10:45 UTC  DONE  all conditions hold
2026-12-02 12:14:09 UTC  DONE  all conditions hold
```
