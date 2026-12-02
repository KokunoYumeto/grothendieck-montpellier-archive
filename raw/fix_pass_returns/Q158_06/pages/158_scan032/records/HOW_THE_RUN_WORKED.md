# How the run worked: Q158_06_158_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_06_158_032

Page: cote 158, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 12:35:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 7 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:10:05 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=30
2026-12-02 12:12:40 UTC  CROP  P02 P02_c01.jpg scan_box=750,212,902,303 size=700x419
2026-12-02 12:12:40 UTC  CROP  P03 P03_c01.jpg scan_box=237,346,541,443 size=700x223
2026-12-02 12:12:41 UTC  CROP  P04 P04_c01.jpg scan_box=460,594,622,693 size=700x428
2026-12-02 12:12:51 UTC  CROP  P05 P05_c01.jpg scan_box=1120,551,1399,632 size=700x203
2026-12-02 12:12:52 UTC  CROP  P06 P06_c01.jpg scan_box=269,690,681,800 size=700x187
2026-12-02 12:12:53 UTC  CROP  P07 P07_c01.jpg scan_box=742,643,1027,741 size=700x241
2026-12-02 12:12:53 UTC  CROP  P08 P08_c01.jpg scan_box=966,640,1170,726 size=700x295
2026-12-02 12:12:54 UTC  CROP  P09 P09_c01.jpg scan_box=1172,614,1371,718 size=700x366
2026-12-02 12:12:54 UTC  CROP  P10 P10_c01.jpg scan_box=1254,619,1469,713 size=700x306
2026-12-02 12:12:54 UTC  CROP  P11 P11_c01.jpg scan_box=349,755,773,845 size=700x149 on=G02
2026-12-02 12:12:55 UTC  CROP  P12 P12_c01.jpg scan_box=762,717,862,794 size=700x539 on=G02
2026-12-02 12:12:55 UTC  CROP  P13 P13_c01.jpg scan_box=1020,685,1512,768 size=700x118 on=G02
2026-12-02 12:12:55 UTC  CROP  P14 P14_c01.jpg scan_box=401,791,644,889 size=700x282
2026-12-02 12:12:55 UTC  CROP  P16 P16_c01.jpg scan_box=311,972,553,1125 size=700x443
2026-12-02 12:12:56 UTC  CROP  P16 P16_c02.jpg scan_box=1279,945,1623,1076 size=700x267
2026-12-02 12:12:56 UTC  CROP  P17 P17_c01.jpg scan_box=893,1128,1025,1210 size=700x435
2026-12-02 12:12:56 UTC  CROP  P18 P18_c01.jpg scan_box=1138,1096,1560,1241 size=700x241
2026-12-02 12:12:57 UTC  CROP  P19 P19_c01.jpg scan_box=593,1257,757,1373 size=700x495
2026-12-02 12:12:57 UTC  CROP  P20 P20_c01.jpg scan_box=1324,1210,1669,1352 size=700x288
2026-12-02 12:12:57 UTC  CROP  P22 P22_c01.jpg scan_box=862,1441,1202,1586 size=700x299
2026-12-02 12:12:57 UTC  CROP  P23 P23_c01.jpg scan_box=674,1587,947,1681 size=700x241
2026-12-02 12:12:58 UTC  CROP  P28 P28_c01.jpg scan_box=254,1937,445,2064 size=700x465
2026-12-02 12:12:58 UTC  CROP  P29 P29_c01.jpg scan_box=596,2011,887,2122 size=700x267
2026-12-02 12:14:38 UTC  READINGS  places=21 letters=39 seen_sha256=a60192202d9b5897e20021c7ba01994b2edfccf04e479417b64ac3d4adea2caa
2026-12-02 12:16:36 UTC  CROP  X01 X01_c01.jpg scan_box=693,577,881,683 size=700x395 on=G01
2026-12-02 12:18:33 UTC  APPLY  places=21 changed=5 page_sha256=45d89342b46bddf617c96cc90b951521f077b3b05b481090335599d10e8d6a26 answers_sha256=4d7014bfb97afcd022263ef20a4a395eb9741d2629777e8e9a6cca52cf846f53 unknown_commands=0
2026-12-02 12:18:33 UTC  DONE  all conditions hold
2026-12-02 12:35:08 UTC  DONE  all conditions hold
```
