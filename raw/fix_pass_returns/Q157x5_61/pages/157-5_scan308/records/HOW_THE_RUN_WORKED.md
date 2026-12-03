# How the run worked: Q157x5_61_157-5_308

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_61_157-5_308

Page: cote 157-5, scan 308. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 8 |
| low | 8 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 25 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:27 UTC  PLACES  places=24 pictures=9 his=0 placed_by_map=40
2026-12-03 15:20:11 UTC  CROP  P01 P01_c01.jpg scan_box=199,108,475,215 size=700x271
2026-12-03 15:20:12 UTC  CROP  P02 P02_c01.jpg scan_box=1116,98,1296,178 size=700x311
2026-12-03 15:20:12 UTC  CROP  P03 P03_c01.jpg scan_box=1021,200,1650,357 size=700x175
2026-12-03 15:20:12 UTC  CROP  P05 P05_c01.jpg scan_box=265,494,344,590 size=576x700
2026-12-03 15:20:13 UTC  CROP  P08 P08_c01.jpg scan_box=1070,722,1160,801 size=700x614
2026-12-03 15:20:13 UTC  CROP  P12 P12_c01.jpg scan_box=684,1019,801,1083 size=700x383
2026-12-03 15:20:14 UTC  CROP  P15 P15_c01.jpg scan_box=1140,929,1663,1070 size=700x189
2026-12-03 15:20:14 UTC  CROP  P16 P16_c01.jpg scan_box=679,1101,767,1170 size=700x549
2026-12-03 15:20:14 UTC  CROP  P17 P17_c01.jpg scan_box=774,1072,1069,1168 size=700x228
2026-12-03 15:20:14 UTC  CROP  P18 P18_c01.jpg scan_box=1216,1048,1510,1129 size=700x193
2026-12-03 15:20:14 UTC  CROP  P19 P19_c01.jpg scan_box=1518,1053,1579,1139 size=497x700
2026-12-03 15:20:15 UTC  CROP  P20 P20_c01.jpg scan_box=20,1100,389,1269 size=700x321
2026-12-03 15:20:16 UTC  CROP  P20 P20_c02.jpg scan_box=18,1268,452,1473 size=700x331
2026-12-03 15:20:16 UTC  CROP  P21 P21_c01.jpg scan_box=974,1168,1069,1232 size=700x472
2026-12-03 15:20:16 UTC  CROP  P22 P22_c01.jpg scan_box=1107,1159,1359,1228 size=700x192
2026-12-03 15:20:17 UTC  CROP  P23 P23_c01.jpg scan_box=1414,1146,1663,1226 size=700x225
2026-12-03 15:20:17 UTC  CROP  P25 P25_c01.jpg scan_box=1096,1266,1666,1363 size=700x119
2026-12-03 15:20:17 UTC  CROP  P27 P27_c01.jpg scan_box=679,1533,1194,1687 size=700x209
2026-12-03 15:20:17 UTC  CROP  P27 P27_c02.jpg scan_box=1150,1510,1664,1698 size=700x256
2026-12-03 15:20:18 UTC  CROP  P28 P28_c01.jpg scan_box=638,1689,1166,1788 size=700x131
2026-12-03 15:20:18 UTC  CROP  P28 P28_c02.jpg scan_box=1104,1646,1656,1796 size=700x190
2026-12-03 15:20:18 UTC  CROP  P29 P29_c01.jpg scan_box=692,1753,1035,1858 size=700x214
2026-12-03 15:20:19 UTC  CROP  P30 P30_c01.jpg scan_box=1066,1761,1215,1826 size=700x305
2026-12-03 15:20:19 UTC  CROP  P32 P32_c01.jpg scan_box=316,1946,889,2089 size=700x175
2026-12-03 15:20:19 UTC  CROP  P32 P32_c02.jpg scan_box=855,1990,1528,2155 size=700x172
2026-12-03 15:20:19 UTC  CROP  P41 P41_c01.jpg scan_box=16,44,348,555 size=455x700 on=G01
2026-12-03 15:20:20 UTC  CROP  P42 P42_c01.jpg scan_box=27,1531,328,2049 size=407x700
2026-12-03 15:24:29 UTC  READINGS  places=24 letters=24 seen_sha256=cd161d41902a7ccedbc07d807895b089adddc0716f0914756b678e4952d0342f
2026-12-03 15:28:56 UTC  CROP  X01 X01_c01.jpg scan_box=1048,2128,1286,2337 size=700x615 on=G08
2026-12-03 15:31:47 UTC  CROP  X02 X02_c01.jpg scan_box=396,2147,603,2277 size=700x440 on=G08
2026-12-03 15:31:47 UTC  CROP  X03 X03_c01.jpg scan_box=717,2141,1005,2221 size=700x194 on=G08
2026-12-03 15:31:47 UTC  CROP  X04 X04_c01.jpg scan_box=1064,2261,1206,2341 size=700x394 on=G08
2026-12-03 15:35:25 UTC  APPLY  places=24 changed=25 page_sha256=7edf827fb754fc7f0761013cd7c80958b6bcd57d7051ad72bfb2f19c328915e2 answers_sha256=e0be819d68c6955efc3365395045068b41852c53ec3fa4f4613c4709bfc88d62 unknown_commands=0
2026-12-03 15:35:25 UTC  DONE  all conditions hold
```
