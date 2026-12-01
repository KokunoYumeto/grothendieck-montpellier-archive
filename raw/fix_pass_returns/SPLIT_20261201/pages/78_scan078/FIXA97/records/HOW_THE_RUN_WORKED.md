# How the run worked: FIXA97_78_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA97_78_078

Page: cote 78, scan 78. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:18:02 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=13
2026-12-01 15:18:28 UTC  CROP  P01 P01_c01.jpg scan_box=479,149,644,216 size=700x284
2026-12-01 15:18:29 UTC  CROP  P01 P01_c02.jpg scan_box=1017,136,1368,238 size=700x203
2026-12-01 15:18:29 UTC  CROP  P03 P03_c01.jpg scan_box=481,288,746,367 size=700x209
2026-12-01 15:18:30 UTC  CROP  P03 P03_c02.jpg scan_box=1108,293,1316,366 size=700x246
2026-12-01 15:18:31 UTC  CROP  P04 P04_c01.jpg scan_box=1304,441,1496,537 size=700x350
2026-12-01 15:18:31 UTC  CROP  P05 P05_c01.jpg scan_box=610,550,1102,631 size=700x115
2026-12-01 15:18:33 UTC  CROP  P05 P05_c02.jpg scan_box=611,635,1102,760 size=700x178
2026-12-01 15:18:35 UTC  CROP  P06 P06_c01.jpg scan_box=715,880,957,949 size=700x200
2026-12-01 15:18:38 UTC  CROP  P08 P08_c01.jpg scan_box=763,1095,855,1141 size=700x350
2026-12-01 15:18:39 UTC  CROP  P09 P09_c01.jpg scan_box=1085,1045,1523,1145 size=700x160
2026-12-01 15:18:41 UTC  CROP  P10 P10_c01.jpg scan_box=676,1144,892,1217 size=700x237
2026-12-01 15:18:41 UTC  CROP  P10 P10_c02.jpg scan_box=971,1137,1515,1228 size=700x117
2026-12-01 15:18:42 UTC  CROP  P11 P11_c01.jpg scan_box=661,1210,993,1295 size=700x179
2026-12-01 15:18:42 UTC  CROP  P11 P11_c02.jpg scan_box=996,1217,1337,1325 size=700x222
2026-12-01 15:18:43 UTC  CROP  P11 P11_c03.jpg scan_box=1333,1241,1655,1316 size=700x163
2026-12-01 15:18:43 UTC  CROP  P12 P12_c01.jpg scan_box=622,1377,1040,1481 size=700x174
2026-12-01 15:18:44 UTC  CROP  P12 P12_c02.jpg scan_box=1252,1374,1568,1489 size=700x255
2026-12-01 15:18:44 UTC  CROP  P15 P15_c01.jpg scan_box=563,1968,769,2133 size=700x561
2026-12-01 15:18:45 UTC  CROP  P15 P15_c02.jpg scan_box=946,1951,1222,2141 size=700x482
2026-12-01 15:18:45 UTC  CROP  P15 P15_c03.jpg scan_box=665,1855,967,1953 size=700x227
2026-12-01 15:18:46 UTC  CROP  P16 P16_c01.jpg scan_box=895,2184,1120,2276 size=700x286
2026-12-01 15:19:04 UTC  CROP  P11 P11_c04.jpg scan_box=316,1200,420,1271 size=700x478
2026-12-01 15:19:06 UTC  CROP  P12 P12_c03.jpg scan_box=327,1391,421,1451 size=700x447
2026-12-01 15:19:07 UTC  CROP  P05 P05_c03.jpg scan_box=277,603,368,690 size=700x669
2026-12-01 15:19:08 UTC  CROP  P11 P11_c05.jpg scan_box=990,1209,1065,1316 size=491x700
2026-12-01 15:19:30 UTC  READINGS  places=13 letters=25 seen_sha256=408aca6091049a4c98cc96ff5bc73b5d0f895d7df5c991526973af1395b61c61
2026-12-01 15:19:53 UTC  CROP  P06 P06_c02.jpg scan_box=314,880,408,953 size=700x544
2026-12-01 15:19:55 UTC  CROP  P16 P16_c02.jpg scan_box=1143,2167,1321,2250 size=700x326
2026-12-01 15:19:58 UTC  CROP  P08 P08_c02.jpg scan_box=753,1085,851,1152 size=700x479
2026-12-01 15:21:04 UTC  APPLY  places=13 changed=7 page_sha256=6a8e954b4fde3618be17c003623004254e74e9d73e4158e8c79e6a535ec92f4a answers_sha256=069bc0da496657d305f6b09d9ec96a3142e4ba4c8f622ab2f3b7ed7a43a801e3 unknown_commands=0
2026-12-01 15:21:05 UTC  DONE  all conditions hold
2026-12-01 15:43:49 UTC  DONE  all conditions hold
```
