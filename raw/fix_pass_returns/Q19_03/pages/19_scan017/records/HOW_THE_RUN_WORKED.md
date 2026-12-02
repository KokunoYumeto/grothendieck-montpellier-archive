# How the run worked: Q19_03_19_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_03_19_017

Page: cote 19, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 12 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 16 |
| PAGE | 1 |
| PLAIN | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 12 |
| kept, without a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:43 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=35
2026-12-02 08:50:41 UTC  CROP  P01 P01_c01.jpg scan_box=381,34,530,111 size=700x362
2026-12-02 08:50:41 UTC  CROP  P02 P02_c01.jpg scan_box=909,35,1346,136 size=700x162
2026-12-02 08:50:41 UTC  CROP  P03 P03_c01.jpg scan_box=1352,60,1719,142 size=700x156
2026-12-02 08:50:41 UTC  CROP  P04 P04_c01.jpg scan_box=1213,139,1307,245 size=621x700
2026-12-02 08:50:41 UTC  CROP  P05 P05_c01.jpg scan_box=387,239,704,321 size=700x181
2026-12-02 08:50:41 UTC  CROP  P06 P06_c01.jpg scan_box=742,229,910,319 size=700x375
2026-12-02 08:50:42 UTC  CROP  P07 P07_c01.jpg scan_box=1482,257,1731,364 size=700x301
2026-12-02 08:50:42 UTC  CROP  P12 P12_c01.jpg scan_box=768,597,1027,706 size=700x295
2026-12-02 08:50:42 UTC  CROP  P13 P13_c01.jpg scan_box=593,697,794,778 size=700x282
2026-12-02 08:50:42 UTC  CROP  P15 P15_c01.jpg scan_box=838,778,925,842 size=700x515
2026-12-02 08:50:42 UTC  CROP  P16 P16_c01.jpg scan_box=1055,780,1145,864 size=700x653
2026-12-02 08:50:42 UTC  CROP  P18 P18_c01.jpg scan_box=425,918,496,994 size=654x700
2026-12-02 08:50:43 UTC  CROP  P20 P20_c01.jpg scan_box=920,942,1126,1030 size=700x299
2026-12-02 08:50:43 UTC  CROP  P22 P22_c01.jpg scan_box=826,1015,1060,1082 size=700x200
2026-12-02 08:50:43 UTC  CROP  P23 P23_c01.jpg scan_box=1207,1093,1392,1195 size=700x386
2026-12-02 08:50:43 UTC  CROP  P24 P24_c01.jpg scan_box=623,1193,1073,1269 size=700x118
2026-12-02 08:50:43 UTC  CROP  P26 P26_c01.jpg scan_box=1070,1254,1265,1344 size=700x323
2026-12-02 08:50:43 UTC  CROP  P27 P27_c01.jpg scan_box=986,1353,1304,1470 size=700x258
2026-12-02 08:50:44 UTC  CROP  P27 P27_c02.jpg scan_box=1461,1366,1702,1461 size=700x276
2026-12-02 08:50:44 UTC  CROP  P28 P28_c01.jpg scan_box=1002,1640,1263,1725 size=700x228
2026-12-02 08:50:44 UTC  CROP  P29 P29_c01.jpg scan_box=769,1710,1151,1778 size=700x125
2026-12-02 08:50:44 UTC  CROP  P31 P31_c01.jpg scan_box=395,1826,934,1916 size=700x117
2026-12-02 08:50:44 UTC  CROP  P32 P32_c01.jpg scan_box=818,1895,1170,2006 size=700x221
2026-12-02 08:50:44 UTC  CROP  P33 P33_c01.jpg scan_box=1128,2003,1280,2079 size=700x350
2026-12-02 08:50:44 UTC  CROP  P34 P34_c01.jpg scan_box=1000,2101,1410,2208 size=700x183
2026-12-02 08:50:45 UTC  CROP  P35 P35_c01.jpg scan_box=1286,2145,1703,2222 size=700x129
2026-12-02 08:50:45 UTC  CROP  P38 P38_c01.jpg scan_box=6,2038,355,2225 size=700x375 on=G06
2026-12-02 08:50:45 UTC  CROP  X01 X01_c01.jpg scan_box=11,190,310,696 size=414x700 on=page.jpg
2026-12-02 08:50:45 UTC  CROP  X02 X02_c01.jpg scan_box=29,563,219,955 size=339x700 on=G02
2026-12-02 08:50:45 UTC  CROP  X02 X02_c02.jpg scan_box=28,1043,220,1536 size=273x700 on=G04
2026-12-02 08:50:45 UTC  CROP  X02 X02_c03.jpg scan_box=7,1664,164,2101 size=251x700 on=G06
2026-12-02 08:52:32 UTC  READINGS  places=34 letters=68 seen_sha256=e77d0bef4333cc97e95a1df5f2c284f7f25beef5e57507fd089532f1f690e2fb
2026-12-02 08:53:13 UTC  CROP  P07 P07_c02.jpg scan_box=1309,257,1437,336 size=700x432
2026-12-02 08:53:14 UTC  CROP  P23 P23_c02.jpg scan_box=1010,1106,1148,1167 size=700x309
2026-12-02 08:53:14 UTC  CROP  P10 P10_c01.jpg scan_box=1538,352,1692,435 size=700x377
2026-12-02 08:53:14 UTC  CROP  P34 P34_c02.jpg scan_box=1373,2108,1483,2185 size=700x490
2026-12-02 08:53:14 UTC  CROP  X02 X02_c04.jpg scan_box=21,1389,203,1771 size=334x700 on=G05
2026-12-02 08:54:33 UTC  CROP  P23 P23_c03.jpg scan_box=309,1090,751,1168 size=700x124 on=G04
2026-12-02 08:56:25 UTC  APPLY  places=34 changed=16 page_sha256=c69c0f1ab4c3c77c0f9eb58100050a228cb63e25783d6ef39ce4e4dab3049d07 answers_sha256=1991039ff3d8812956c90612487ea57b965366b744c3a3775c4faa71f2e1993b unknown_commands=1
2026-12-02 08:56:25 UTC  DONE  all conditions hold
2026-12-02 08:58:19 UTC  APPLY  places=34 changed=16 page_sha256=bdbac673f09d0362d1deac5073d84ba8e239c1994e2ec6c0c1d2b43c38f54637 answers_sha256=a10b484975b58fdec5fdd6a27761a330e790d3005dfe041107159ace212ace77 unknown_commands=0
2026-12-02 08:58:19 UTC  DONE  all conditions hold
2026-12-02 09:02:18 UTC  APPLY  places=34 changed=15 page_sha256=3e720880df7b04fde41a9e002f7570b148ce2ff29618387bb55a81e6f19edb3e answers_sha256=18d58383c20b51fbb3ce6b5f2830423e7969c7c6d9150ccd21e4be4f307fa603 unknown_commands=0
2026-12-02 09:02:18 UTC  DONE  all conditions hold
2026-12-02 09:03:56 UTC  DONE  all conditions hold
```
