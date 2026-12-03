# How the run worked: Q137_16_137_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_16_137_078

Page: cote 137, scan 78. Written by tools/done.py from out/progress.log, 2026-12-03 12:41:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 17 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 21 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 24 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:14:00 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=33
2026-12-03 12:15:53 UTC  CROP  P01 P01_c01.jpg scan_box=271,44,687,158 size=700x192
2026-12-03 12:15:53 UTC  CROP  P04 P04_c01.jpg scan_box=1214,142,1284,205 size=700x630
2026-12-03 12:15:53 UTC  CROP  P05 P05_c01.jpg scan_box=912,241,1171,319 size=700x211
2026-12-03 12:15:54 UTC  CROP  P06 P06_c01.jpg scan_box=470,337,659,419 size=700x304
2026-12-03 12:15:54 UTC  CROP  P07 P07_c01.jpg scan_box=260,436,345,488 size=700x428
2026-12-03 12:15:54 UTC  CROP  P08 P08_c01.jpg scan_box=421,453,554,541 size=700x463
2026-12-03 12:15:54 UTC  CROP  P09 P09_c01.jpg scan_box=1137,542,1418,620 size=700x194
2026-12-03 12:15:54 UTC  CROP  P10 P10_c01.jpg scan_box=534,830,604,894 size=700x640
2026-12-03 12:15:54 UTC  CROP  P11 P11_c01.jpg scan_box=1177,816,1270,880 size=700x482
2026-12-03 12:15:55 UTC  CROP  P12 P12_c01.jpg scan_box=653,899,728,969 size=700x653
2026-12-03 12:15:55 UTC  CROP  P13 P13_c01.jpg scan_box=842,899,939,963 size=700x462
2026-12-03 12:15:55 UTC  CROP  P14 P14_c01.jpg scan_box=945,910,1043,961 size=700x364
2026-12-03 12:15:55 UTC  CROP  P15 P15_c01.jpg scan_box=700,975,947,1041 size=700x187
2026-12-03 12:15:56 UTC  CROP  P16 P16_c01.jpg scan_box=1230,959,1336,1038 size=700x522
2026-12-03 12:15:56 UTC  CROP  P19 P19_c01.jpg scan_box=728,1064,1165,1140 size=700x122
2026-12-03 12:15:56 UTC  CROP  P20 P20_c01.jpg scan_box=353,1189,443,1258 size=700x537
2026-12-03 12:15:56 UTC  CROP  P21 P21_c01.jpg scan_box=488,1185,678,1256 size=700x262
2026-12-03 12:15:56 UTC  CROP  P22 P22_c01.jpg scan_box=529,1256,851,1332 size=700x165
2026-12-03 12:15:56 UTC  CROP  P23 P23_c01.jpg scan_box=377,1336,439,1402 size=658x700
2026-12-03 12:15:57 UTC  CROP  P25 P25_c01.jpg scan_box=506,1474,577,1546 size=690x700
2026-12-03 12:15:57 UTC  CROP  P28 P28_c01.jpg scan_box=355,1618,524,1683 size=700x269
2026-12-03 12:15:57 UTC  CROP  P29 P29_c01.jpg scan_box=684,1609,738,1669 size=630x700
2026-12-03 12:15:57 UTC  CROP  P30 P30_c01.jpg scan_box=1245,1590,1340,1653 size=700x464
2026-12-03 12:15:58 UTC  CROP  P31 P31_c01.jpg scan_box=272,1694,513,1759 size=700x189
2026-12-03 12:15:58 UTC  CROP  P32 P32_c01.jpg scan_box=518,1747,644,1823 size=700x422
2026-12-03 12:15:58 UTC  CROP  P32 P32_c02.jpg scan_box=1031,1737,1184,1824 size=700x398
2026-12-03 12:15:58 UTC  CROP  P32 P32_c03.jpg scan_box=1293,1697,1438,1831 size=700x647 on=page.jpg
2026-12-03 12:15:58 UTC  CROP  P33 P33_c01.jpg scan_box=528,1965,646,2041 size=700x451
2026-12-03 12:15:58 UTC  CROP  P33 P33_c02.jpg scan_box=1264,1904,1438,2037 size=700x535 on=page.jpg
2026-12-03 12:17:43 UTC  READINGS  places=27 letters=45 seen_sha256=8369370bea49221b9b26c63320b29decd36458d064d676c06b8aafc9aa8a5591
2026-12-03 12:19:41 UTC  CROP  P19 P19_c02.jpg scan_box=809,1078,858,1130 size=660x700
2026-12-03 12:19:41 UTC  CROP  P32 P32_c04.jpg scan_box=731,1821,1025,1887 size=700x157
2026-12-03 12:19:41 UTC  CROP  X01 X01_c01.jpg scan_box=394,573,521,631 size=700x320 on=G02
2026-12-03 12:19:41 UTC  CROP  X02 X02_c01.jpg scan_box=728,1367,864,1454 size=700x448 on=G04
2026-12-03 12:19:42 UTC  CROP  X03 X03_c01.jpg scan_box=796,1461,920,1532 size=700x401 on=G04
2026-12-03 12:19:42 UTC  CROP  X04 X04_c01.jpg scan_box=1116,1456,1235,1532 size=700x447 on=G04
2026-12-03 12:23:35 UTC  APPLY  places=27 changed=24 page_sha256=7b557e1108693de1a0e6b3ab0f3d2ed09e03da1e2dbcaf1d517eb31ecf556ba7 answers_sha256=a4100dc345d36956cca87f9c4a05fcf89fe9b7f88307a5155856a2d5554c614d unknown_commands=0
2026-12-03 12:23:35 UTC  DONE  all conditions hold
2026-12-03 12:39:46 UTC  APPLY  places=27 changed=24 page_sha256=7b557e1108693de1a0e6b3ab0f3d2ed09e03da1e2dbcaf1d517eb31ecf556ba7 answers_sha256=d506f0e5efecf3c6590f41c0caa67fc6256b560e00736f6fcffa7d5888d7b772 unknown_commands=0
2026-12-03 12:39:46 UTC  DONE  all conditions hold
2026-12-03 12:41:20 UTC  DONE  all conditions hold
```
