# How the run worked: Q31_08_31_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_08_31_096

Page: cote 31, scan 96. Written by tools/done.py from out/progress.log, 2026-12-02 09:09:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 12 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:11 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=21
2026-12-02 08:50:31 UTC  CROP  P01 P01_c01.jpg scan_box=342,330,531,399 size=700x256
2026-12-02 08:50:31 UTC  CROP  P02 P02_c01.jpg scan_box=1477,374,1638,440 size=700x287
2026-12-02 08:50:31 UTC  CROP  P03 P03_c01.jpg scan_box=348,433,443,506 size=700x538
2026-12-02 08:50:31 UTC  CROP  P04 P04_c01.jpg scan_box=584,437,921,510 size=700x152
2026-12-02 08:50:31 UTC  CROP  P05 P05_c01.jpg scan_box=1265,528,1471,601 size=700x248
2026-12-02 08:50:31 UTC  CROP  P06 P06_c01.jpg scan_box=850,718,1336,807 size=700x128
2026-12-02 08:50:32 UTC  CROP  P07 P07_c01.jpg scan_box=1093,950,1395,1035 size=700x197
2026-12-02 08:50:32 UTC  CROP  P09 P09_c01.jpg scan_box=1020,1084,1139,1144 size=700x353
2026-12-02 08:50:32 UTC  CROP  P10 P10_c01.jpg scan_box=1430,1066,1569,1145 size=700x398
2026-12-02 08:50:32 UTC  CROP  P11 P11_c01.jpg scan_box=978,1157,1559,1267 size=700x133
2026-12-02 08:50:33 UTC  CROP  P13 P13_c01.jpg scan_box=374,1430,612,1538 size=700x318
2026-12-02 08:50:33 UTC  CROP  P15 P15_c01.jpg scan_box=705,1688,1381,1773 size=700x88
2026-12-02 08:50:33 UTC  CROP  P16 P16_c01.jpg scan_box=1050,1748,1194,1814 size=700x321
2026-12-02 08:50:33 UTC  CROP  P18 P18_c01.jpg scan_box=853,1869,1095,1955 size=700x249
2026-12-02 08:50:33 UTC  CROP  P19 P19_c01.jpg scan_box=1090,1874,1223,1953 size=700x416
2026-12-02 08:50:33 UTC  CROP  P20 P20_c01.jpg scan_box=1462,2054,1611,2117 size=700x296
2026-12-02 08:50:34 UTC  CROP  P21 P21_c01.jpg scan_box=940,2105,996,2174 size=568x700
2026-12-02 08:50:34 UTC  CROP  P22 P22_c01.jpg scan_box=112,1532,527,1862 size=700x557 on=page.jpg
2026-12-02 08:50:34 UTC  CROP  P24 P24_c01.jpg scan_box=0,909,457,1401 size=650x700 on=page.jpg
2026-12-02 08:50:34 UTC  CROP  P24 P24_c02.jpg scan_box=0,1281,453,1707 size=700x658 on=page.jpg
2026-12-02 08:52:36 UTC  READINGS  places=22 letters=42 seen_sha256=db3b7ba91c20157c5675755b0cc4cb7c6152da7c2233e432ad36dd9875dcc998
2026-12-02 08:53:44 UTC  CROP  X01 X01_c01.jpg scan_box=368,1307,707,1431 size=700x256 on=G03
2026-12-02 08:53:45 UTC  CROP  P15 P15_c02.jpg scan_box=714,1746,1069,1823 size=700x152
2026-12-02 08:53:45 UTC  CROP  P09 P09_c02.jpg scan_box=986,1084,1122,1150 size=700x340
2026-12-02 08:55:39 UTC  APPLY  places=22 changed=9 page_sha256=d8c1f76c1e37ec5f335548b035bfbea08b5df9c18e0057598e1dbaf06ab36a83 answers_sha256=e9ca4e5e50aad3964814466ad8191685f04688f668de0928a8f7f156604d4097 unknown_commands=0
2026-12-02 08:55:39 UTC  DONE  all conditions hold
2026-12-02 09:08:43 UTC  APPLY  places=22 changed=8 page_sha256=879d764c9f6146e4c9caadadd417a8e53235fd782815c3ccad3dd65d6999eafa answers_sha256=3172bab029dd1a945c8156bd82f84498a053f86abc9f7686d3f9a0bdd1e23106 unknown_commands=0
2026-12-02 09:08:43 UTC  DONE  all conditions hold
2026-12-02 09:09:19 UTC  DONE  all conditions hold
```
