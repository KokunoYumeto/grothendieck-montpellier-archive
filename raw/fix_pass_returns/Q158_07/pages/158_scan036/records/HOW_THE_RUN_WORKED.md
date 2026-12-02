# How the run worked: Q158_07_158_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_07_158_036

Page: cote 158, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 09:17:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 18 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 28 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 24 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:36:00 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=42
2026-12-02 08:37:32 UTC  CROP  P01 P01_c01.jpg scan_box=545,42,785,158 size=700x338
2026-12-02 08:37:32 UTC  CROP  P02 P02_c01.jpg scan_box=396,143,478,237 size=611x700
2026-12-02 08:37:32 UTC  CROP  P03 P03_c01.jpg scan_box=162,192,366,375 size=700x628
2026-12-02 08:37:33 UTC  CROP  P04 P04_c01.jpg scan_box=822,201,1035,305 size=700x342
2026-12-02 08:37:33 UTC  CROP  P05 P05_c01.jpg scan_box=241,312,989,423 size=700x104
2026-12-02 08:37:33 UTC  CROP  P06 P06_c01.jpg scan_box=253,453,469,556 size=700x334 on=G02
2026-12-02 08:37:33 UTC  CROP  P07 P07_c01.jpg scan_box=600,423,714,550 size=628x700 on=G02
2026-12-02 08:37:33 UTC  CROP  P10 P10_c01.jpg scan_box=1208,453,1517,597 size=700x326
2026-12-02 08:37:34 UTC  CROP  P12 P12_c01.jpg scan_box=360,628,597,738 size=700x325
2026-12-02 08:37:34 UTC  CROP  P13 P13_c01.jpg scan_box=1439,621,1546,727 size=700x693
2026-12-02 08:37:34 UTC  CROP  P15 P15_c01.jpg scan_box=279,895,531,1015 size=700x333
2026-12-02 08:37:34 UTC  CROP  P16 P16_c01.jpg scan_box=606,901,847,986 size=700x247
2026-12-02 08:37:34 UTC  CROP  P17 P17_c01.jpg scan_box=946,884,1109,959 size=700x322
2026-12-02 08:37:35 UTC  CROP  P18 P18_c01.jpg scan_box=1313,882,1428,947 size=700x396
2026-12-02 08:37:35 UTC  CROP  P19 P19_c01.jpg scan_box=831,957,1096,1073 size=700x306
2026-12-02 08:37:35 UTC  CROP  P20 P20_c01.jpg scan_box=295,1115,522,1209 size=700x290
2026-12-02 08:37:35 UTC  CROP  P22 P22_c01.jpg scan_box=1034,1065,1187,1149 size=700x384
2026-12-02 08:37:36 UTC  CROP  P23 P23_c01.jpg scan_box=1257,1032,1562,1152 size=700x275
2026-12-02 08:37:36 UTC  CROP  P24 P24_c01.jpg scan_box=666,1160,773,1239 size=700x517
2026-12-02 08:37:36 UTC  CROP  P25 P25_c01.jpg scan_box=469,1265,602,1326 size=700x321
2026-12-02 08:37:36 UTC  CROP  P27 P27_c01.jpg scan_box=448,1543,586,1639 size=700x487
2026-12-02 08:37:37 UTC  CROP  P29 P29_c01.jpg scan_box=1212,1622,1392,1718 size=700x373
2026-12-02 08:37:37 UTC  CROP  P30 P30_c01.jpg scan_box=1484,1629,1638,1718 size=700x405
2026-12-02 08:38:37 UTC  CROP  P03 P03_c02.jpg scan_box=1418,56,1520,187 size=545x700
2026-12-02 08:38:37 UTC  CROP  P32 P32_c01.jpg scan_box=1040,2153,1619,2241 size=700x106 on=G06
2026-12-02 08:38:37 UTC  CROP  P33 P33_c01.jpg scan_box=665,2136,881,2224 size=700x285 on=G06
2026-12-02 08:38:37 UTC  CROP  P34 P34_c01.jpg scan_box=1116,2106,1537,2192 size=700x143
2026-12-02 08:38:37 UTC  CROP  P35 P35_c01.jpg scan_box=1147,1974,1517,2051 size=700x146
2026-12-02 08:38:37 UTC  CROP  P36 P36_c01.jpg scan_box=371,1995,778,2061 size=700x114
2026-12-02 08:38:38 UTC  CROP  P37 P37_c01.jpg scan_box=1218,1954,1447,2018 size=700x196
2026-12-02 08:38:38 UTC  CROP  P38 P38_c01.jpg scan_box=252,1965,886,2028 size=700x70
2026-12-02 08:38:38 UTC  CROP  P39 P39_c01.jpg scan_box=251,1924,887,1985 size=700x67
2026-12-02 08:38:38 UTC  CROP  P40 P40_c01.jpg scan_box=1156,1831,1491,1910 size=700x165 on=G05
2026-12-02 08:38:38 UTC  CROP  P41 P41_c01.jpg scan_box=1122,1754,1612,1836 size=700x117 on=G05
2026-12-02 08:38:38 UTC  CROP  P42 P42_c01.jpg scan_box=778,1767,924,1844 size=700x369 on=G05
2026-12-02 08:39:55 UTC  READINGS  places=34 letters=68 seen_sha256=82bc219302466ffb4281069e1f58078a5a7b6cd84d55a36454fbe661db861cbf
2026-12-02 08:44:15 UTC  APPLY  places=34 changed=12 page_sha256=d9b86be8e35888397fb45a949311e398a75a14f3ffc444df7fedcf1a2154dfac answers_sha256=75e67cddc7a66e6bf0f7b993f0e935bf9f734cd7637a4923bdb374a09336a603 unknown_commands=0
2026-12-02 08:44:15 UTC  DONE  all conditions hold
2026-12-02 09:13:18 UTC  APPLY  places=34 changed=10 page_sha256=52262bb7aaedce67accc6ce102da45686cd25275f3b61c8509e7d3f9c7a99e03 answers_sha256=bb714187e455e235cc7630e8edce34c0b24fe2e1419f31268d3f7cb86c679a03 unknown_commands=0
2026-12-02 09:13:18 UTC  DONE  all conditions hold
2026-12-02 09:17:27 UTC  DONE  all conditions hold
```
