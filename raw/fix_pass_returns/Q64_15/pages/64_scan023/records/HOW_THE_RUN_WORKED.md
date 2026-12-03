# How the run worked: Q64_15_64_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_15_64_023

Page: cote 64, scan 23. Written by tools/done.py from out/progress.log, 2026-12-03 15:08:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:58:12 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=27
2026-12-03 15:00:09 UTC  CROP  P02 P02_c01.jpg scan_box=518,364,1060,474 size=700x142
2026-12-03 15:00:09 UTC  CROP  P02 P02_c02.jpg scan_box=823,474,1028,550 size=700x260
2026-12-03 15:00:09 UTC  CROP  P03 P03_c01.jpg scan_box=232,615,370,758 size=676x700
2026-12-03 15:00:09 UTC  CROP  P04 P04_c01.jpg scan_box=508,696,1055,815 size=700x152
2026-12-03 15:00:09 UTC  CROP  P04 P04_c02.jpg scan_box=861,760,1178,855 size=700x210
2026-12-03 15:00:10 UTC  CROP  P05 P05_c01.jpg scan_box=544,830,804,918 size=700x237
2026-12-03 15:00:10 UTC  CROP  P10 P10_c01.jpg scan_box=473,1200,978,1345 size=700x201
2026-12-03 15:00:10 UTC  CROP  P13 P13_c01.jpg scan_box=584,1467,866,1602 size=700x335
2026-12-03 15:00:10 UTC  CROP  P14 P14_c01.jpg scan_box=1414,1403,1666,1512 size=700x303
2026-12-03 15:00:11 UTC  CROP  P15 P15_c01.jpg scan_box=260,1830,588,1904 size=700x158
2026-12-03 15:00:11 UTC  CROP  P17 P17_c01.jpg scan_box=250,1928,540,2027 size=700x239
2026-12-03 15:00:11 UTC  CROP  P18 P18_c01.jpg scan_box=889,1849,1060,1942 size=700x381
2026-12-03 15:00:11 UTC  CROP  P20 P20_c01.jpg scan_box=1150,1786,1520,1855 size=700x131
2026-12-03 15:00:12 UTC  CROP  P21 P21_c01.jpg scan_box=1061,1849,1187,1921 size=700x400
2026-12-03 15:00:12 UTC  CROP  P23 P23_c01.jpg scan_box=826,1960,977,2041 size=700x375
2026-12-03 15:00:12 UTC  CROP  P24 P24_c01.jpg scan_box=927,2025,1130,2131 size=700x366
2026-12-03 15:00:12 UTC  CROP  P25 P25_c01.jpg scan_box=272,2243,959,2344 size=700x103
2026-12-03 15:00:12 UTC  CROP  P26 P26_c01.jpg scan_box=379,2260,666,2346 size=700x210
2026-12-03 15:00:13 UTC  CROP  P27 P27_c01.jpg scan_box=997,2248,1290,2329 size=700x194
2026-12-03 15:00:13 UTC  CROP  P28 P28_c01.jpg scan_box=37,1797,374,1987 size=700x395 on=G04
2026-12-03 15:00:13 UTC  CROP  P28 P28_c02.jpg scan_box=261,1857,744,1970 size=700x164 on=G04
2026-12-03 15:01:45 UTC  CROP  P28 P28_c03.jpg scan_box=45,1742,479,1910 size=700x271 on=G04
2026-12-03 15:01:46 UTC  CROP  P17 P17_c02.jpg scan_box=510,1846,743,1933 size=700x261
2026-12-03 15:01:46 UTC  CROP  P19 P19_c01.jpg scan_box=1052,1793,1193,1864 size=700x352
2026-12-03 15:02:51 UTC  READINGS  places=21 letters=42 seen_sha256=7625e5d245fc48938f9f6e0ce6e5ad6808c39842f6a0915e1f9677fa0223236b
2026-12-03 15:05:48 UTC  CROP  P25 P25_c02.jpg scan_box=1329,2092,1577,2202 size=700x310
2026-12-03 15:08:01 UTC  APPLY  places=21 changed=10 page_sha256=1fd3e9ce986e1f254a41a711be282088e37017cfd7b976642d618178b377e6d4 answers_sha256=0f675196092daf79d96c75eac0fdf5d432b5f28fa3d33f02fe43194f6e66fc66 unknown_commands=0
2026-12-03 15:08:01 UTC  DONE  all conditions hold
```
