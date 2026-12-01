# How the run worked: FIXA30_79_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA30_79_007

Page: cote 79, scan 7. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:12:53 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=11
2026-12-01 15:13:15 UTC  CROP  P01 P01_c01.jpg scan_box=325,102,453,186 size=700x459
2026-12-01 15:13:15 UTC  CROP  P02 P02_c01.jpg scan_box=783,203,881,262 size=700x421
2026-12-01 15:13:15 UTC  CROP  P03 P03_c01.jpg scan_box=511,261,806,332 size=700x168
2026-12-01 15:13:15 UTC  CROP  P03 P03_c02.jpg scan_box=500,333,881,422 size=700x164
2026-12-01 15:13:15 UTC  CROP  P03 P03_c03.jpg scan_box=1304,327,1598,413 size=700x205
2026-12-01 15:13:15 UTC  CROP  P04 P04_c01.jpg scan_box=563,553,978,697 size=700x243
2026-12-01 15:13:15 UTC  CROP  P04 P04_c02.jpg scan_box=1238,569,1651,688 size=700x202
2026-12-01 15:13:15 UTC  CROP  P04 P04_c03.jpg scan_box=1186,717,1651,863 size=700x220
2026-12-01 15:13:15 UTC  CROP  P05 P05_c01.jpg scan_box=562,883,878,1007 size=700x275
2026-12-01 15:13:15 UTC  CROP  P05 P05_c02.jpg scan_box=867,867,1220,999 size=700x262
2026-12-01 15:13:15 UTC  CROP  P06 P06_c01.jpg scan_box=600,996,720,1120 size=677x700
2026-12-01 15:13:15 UTC  CROP  P06 P06_c02.jpg scan_box=789,991,1074,1117 size=700x309
2026-12-01 15:13:15 UTC  CROP  P06 P06_c03.jpg scan_box=1090,988,1281,1081 size=700x341
2026-12-01 15:13:15 UTC  CROP  P07 P07_c01.jpg scan_box=984,1264,1455,1357 size=700x138
2026-12-01 15:13:15 UTC  CROP  P07 P07_c02.jpg scan_box=738,1373,968,1485 size=700x341
2026-12-01 15:13:15 UTC  CROP  P07 P07_c03.jpg scan_box=1240,1348,1430,1446 size=700x361
2026-12-01 15:13:15 UTC  CROP  P07 P07_c04.jpg scan_box=931,1485,1153,1630 size=700x457
2026-12-01 15:13:15 UTC  CROP  P08 P08_c01.jpg scan_box=498,1645,610,1760 size=682x700
2026-12-01 15:13:15 UTC  CROP  P09 P09_c01.jpg scan_box=795,1717,881,1808 size=662x700
2026-12-01 15:13:16 UTC  CROP  P10 P10_c01.jpg scan_box=942,1984,1244,2125 size=700x327
2026-12-01 15:13:16 UTC  CROP  P11 P11_c01.jpg scan_box=1085,2117,1293,2238 size=700x407
2026-12-01 15:13:37 UTC  READINGS  places=11 letters=17 seen_sha256=10e5228fdf2f6a0a17aa1c400967851587e3595837057030c29acc98a70a0fb9
2026-12-01 15:13:52 UTC  CROP  P06 P06_c04.jpg scan_box=292,1010,457,1129 size=700x505
2026-12-01 15:13:52 UTC  CROP  P10 P10_c02.jpg scan_box=1077,2003,1205,2104 size=700x552
2026-12-01 15:13:52 UTC  CROP  P04 P04_c04.jpg scan_box=887,545,982,638 size=700x685
2026-12-01 15:14:37 UTC  APPLY  places=11 changed=1 page_sha256=467b6b5896a93e2cf46bc728b8d10aa84906ec24385a0e9d61e79936dccf15b3 answers_sha256=48f6594cdee83c7294c1c0808e8c6505c71fdb1aa4fa1c4ec94f4db6528d8bd0 unknown_commands=0
2026-12-01 15:14:38 UTC  DONE  all conditions hold
2026-12-01 15:39:46 UTC  DONE  all conditions hold
```
