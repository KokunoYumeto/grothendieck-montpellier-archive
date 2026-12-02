# How the run worked: Q154_01_154_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_01_154_050

Page: cote 154, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 08:54:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:27 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=30
2026-12-02 08:45:31 UTC  CROP  P04 P04_c01.jpg scan_box=590,463,833,579 size=700x334
2026-12-02 08:45:31 UTC  CROP  P05 P05_c01.jpg scan_box=725,546,1226,623 size=700x108
2026-12-02 08:45:32 UTC  CROP  P06 P06_c01.jpg scan_box=667,557,936,658 size=700x263
2026-12-02 08:45:32 UTC  CROP  P07 P07_c01.jpg scan_box=1114,589,1241,641 size=700x287
2026-12-02 08:45:32 UTC  CROP  P08 P08_c01.jpg scan_box=599,646,861,751 size=700x281
2026-12-02 08:45:32 UTC  CROP  P11 P11_c01.jpg scan_box=239,754,781,852 size=700x127
2026-12-02 08:45:32 UTC  CROP  P12 P12_c01.jpg scan_box=942,978,1171,1048 size=700x214
2026-12-02 08:45:32 UTC  CROP  P13 P13_c01.jpg scan_box=1086,918,1586,999 size=700x113
2026-12-02 08:45:32 UTC  CROP  P15 P15_c01.jpg scan_box=1285,1076,1525,1149 size=700x213
2026-12-02 08:45:33 UTC  CROP  P16 P16_c01.jpg scan_box=612,1172,901,1241 size=700x167
2026-12-02 08:45:33 UTC  CROP  P17 P17_c01.jpg scan_box=1088,1164,1298,1240 size=700x253
2026-12-02 08:45:33 UTC  CROP  P19 P19_c01.jpg scan_box=861,1258,1067,1338 size=700x272
2026-12-02 08:45:33 UTC  CROP  P22 P22_c01.jpg scan_box=974,1568,1084,1636 size=700x433
2026-12-02 08:45:33 UTC  CROP  P23 P23_c01.jpg scan_box=644,1624,1198,1717 size=700x118
2026-12-02 08:45:34 UTC  CROP  P24 P24_c01.jpg scan_box=648,1718,783,1786 size=700x353
2026-12-02 08:45:34 UTC  CROP  P25 P25_c01.jpg scan_box=1115,1684,1365,1776 size=700x258
2026-12-02 08:45:34 UTC  CROP  P27 P27_c01.jpg scan_box=770,1986,880,2051 size=700x414
2026-12-02 08:45:34 UTC  CROP  P28 P28_c01.jpg scan_box=188,2056,786,2133 size=700x90
2026-12-02 08:45:34 UTC  CROP  P29 P29_c01.jpg scan_box=574,2108,713,2181 size=700x368
2026-12-02 08:45:34 UTC  CROP  P30 P30_c01.jpg scan_box=961,2092,1356,2178 size=700x152
2026-12-02 08:45:35 UTC  CROP  P31 P31_c01.jpg scan_box=1627,570,2296,887 size=700x332 on=M01
2026-12-02 08:45:35 UTC  CROP  P32 P32_c01.jpg scan_box=2313,348,2876,844 size=700x617 on=M01
2026-12-02 08:45:35 UTC  CROP  P33 P33_c01.jpg scan_box=1775,953,2442,1210 size=700x270 on=M01
2026-12-02 08:45:35 UTC  CROP  P34 P34_c01.jpg scan_box=2109,1153,2877,1533 size=700x346 on=M01
2026-12-02 08:46:05 UTC  CROP  P32 P32_c02.jpg scan_box=2520,734,2964,1210 size=653x700 on=M01
2026-12-02 08:46:05 UTC  CROP  P31 P31_c02.jpg scan_box=1815,715,2381,907 size=700x237 on=M01
2026-12-02 08:46:05 UTC  CROP  P34 P34_c02.jpg scan_box=2334,1153,2906,1553 size=700x490 on=M01
2026-12-02 08:46:05 UTC  CROP  P29 P29_c02.jpg scan_box=335,2112,599,2184 size=700x191 on=G05
2026-12-02 08:46:51 UTC  READINGS  places=25 letters=49 seen_sha256=4047e91f0260ecf3a36d878eba5f858c5e83c9cae8a092bec73a754d9f96a137
2026-12-02 08:48:39 UTC  CROP  P13 P13_c02.jpg scan_box=1708,911,2044,1010 size=700x206 on=G03
2026-12-02 08:48:39 UTC  CROP  P26 P26_c01.jpg scan_box=250,1819,513,1897 size=700x208 on=G04
2026-12-02 08:48:39 UTC  CROP  X01 X01_c01.jpg scan_box=1182,573,1481,665 size=700x215 on=G02
2026-12-02 08:48:39 UTC  CROP  X02 X02_c01.jpg scan_box=458,1708,676,1803 size=700x305 on=G04
2026-12-02 08:48:40 UTC  CROP  X03 X03_c01.jpg scan_box=756,1711,1118,1788 size=700x149 on=G04
2026-12-02 08:48:40 UTC  CROP  X04 X04_c01.jpg scan_box=1230,1714,1407,1787 size=700x289 on=G04
2026-12-02 08:48:40 UTC  CROP  X05 X05_c01.jpg scan_box=923,1819,1122,1890 size=700x250 on=G04
2026-12-02 08:48:40 UTC  CROP  X06 X06_c01.jpg scan_box=913,1997,1288,2056 size=700x110 on=G05
2026-12-02 08:51:02 UTC  APPLY  places=25 changed=21 page_sha256=7533107376b09441b8c4eb589609078f98ed8689c7835134ac729f3f292822f1 answers_sha256=41a35dfce4474f5a87f45e60b3a2c1d8f8bc7125ac62c4edbb345704e87656c0 unknown_commands=0
2026-12-02 08:51:02 UTC  DONE  all conditions hold
2026-12-02 08:52:59 UTC  APPLY  places=25 changed=21 page_sha256=7533107376b09441b8c4eb589609078f98ed8689c7835134ac729f3f292822f1 answers_sha256=5ad81fcb1ca64064df1d10e9f7471bc22b9949fc73dce7d0b258a29617578681 unknown_commands=0
2026-12-02 08:52:59 UTC  DONE  all conditions hold
2026-12-02 08:54:47 UTC  DONE  all conditions hold
```
