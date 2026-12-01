# How the run worked: FIXA34_79_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA34_79_049

Page: cote 79, scan 49. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:17:59 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=14
2026-12-01 15:18:15 UTC  CROP  P02 P02_c01.jpg scan_box=931,142,1097,227 size=700x358
2026-12-01 15:18:15 UTC  CROP  P03 P03_c01.jpg scan_box=596,309,728,510 size=460x700
2026-12-01 15:18:15 UTC  CROP  P03 P03_c02.jpg scan_box=806,330,1135,425 size=700x202
2026-12-01 15:18:15 UTC  CROP  P03 P03_c03.jpg scan_box=1202,330,1499,440 size=700x259
2026-12-01 15:18:16 UTC  CROP  P04 P04_c01.jpg scan_box=674,567,1056,657 size=700x165
2026-12-01 15:18:16 UTC  CROP  P04 P04_c02.jpg scan_box=1189,550,1360,628 size=700x319
2026-12-01 15:18:16 UTC  CROP  P05 P05_c01.jpg scan_box=670,659,760,763 size=606x700
2026-12-01 15:18:16 UTC  CROP  P06 P06_c01.jpg scan_box=1264,631,1562,759 size=700x301
2026-12-01 15:18:16 UTC  CROP  P06 P06_c02.jpg scan_box=297,828,541,907 size=700x227
2026-12-01 15:18:16 UTC  CROP  P09 P09_c01.jpg scan_box=807,1067,1063,1163 size=700x262
2026-12-01 15:18:16 UTC  CROP  P11 P11_c01.jpg scan_box=666,1260,1056,1381 size=700x217
2026-12-01 15:18:16 UTC  CROP  P11 P11_c02.jpg scan_box=1268,1242,1511,1330 size=700x253
2026-12-01 15:18:16 UTC  CROP  P12 P12_c01.jpg scan_box=1026,1394,1200,1449 size=700x221
2026-12-01 15:18:16 UTC  CROP  P13 P13_c01.jpg scan_box=1409,1353,1617,1457 size=700x350
2026-12-01 15:18:16 UTC  CROP  P14 P14_c01.jpg scan_box=283,1493,594,1537 size=700x99
2026-12-01 15:18:16 UTC  CROP  P15 P15_c01.jpg scan_box=674,1451,902,1544 size=700x286
2026-12-01 15:18:16 UTC  CROP  P15 P15_c02.jpg scan_box=899,1431,1319,1530 size=700x165
2026-12-01 15:18:16 UTC  CROP  P16 P16_c01.jpg scan_box=266,2041,507,2160 size=700x346
2026-12-01 15:18:16 UTC  CROP  P18 P18_c01.jpg scan_box=1084,1988,1190,2079 size=700x601
2026-12-01 15:18:16 UTC  CROP  P18 P18_c02.jpg scan_box=1298,1997,1424,2069 size=700x400
2026-12-01 15:18:16 UTC  CROP  P19 P19_c01.jpg scan_box=1319,2239,1621,2331 size=700x213
2026-12-01 15:18:27 UTC  CROP  P14 P14_c02.jpg scan_box=423,1470,615,1530 size=700x219
2026-12-01 15:18:27 UTC  CROP  P11 P11_c03.jpg scan_box=827,1264,907,1337 size=700x639
2026-12-01 15:18:27 UTC  CROP  P09 P09_c02.jpg scan_box=972,1068,1050,1146 size=700x700
2026-12-01 15:18:27 UTC  CROP  P16 P16_c02.jpg scan_box=409,2063,474,2132 size=659x700
2026-12-01 15:18:27 UTC  CROP  P03 P03_c04.jpg scan_box=628,421,698,457 size=700x360
2026-12-01 15:18:27 UTC  CROP  P04 P04_c03.jpg scan_box=1200,556,1357,631 size=700x334
2026-12-01 15:18:27 UTC  CROP  P02 P02_c02.jpg scan_box=1021,151,1072,211 size=595x700
2026-12-01 15:19:06 UTC  READINGS  places=14 letters=23 seen_sha256=afe0f03832a844db21a7985ab00c0b12b5005e82cce2f81985058d7fe98a84ea
2026-12-01 15:19:27 UTC  CROP  P06 P06_c03.jpg scan_box=1342,643,1495,715 size=700x329
2026-12-01 15:19:27 UTC  CROP  P06 P06_c04.jpg scan_box=627,800,934,857 size=700x130
2026-12-01 15:19:27 UTC  CROP  P03 P03_c05.jpg scan_box=1006,330,1083,411 size=665x700
2026-12-01 15:19:27 UTC  CROP  P15 P15_c03.jpg scan_box=1099,1422,1208,1501 size=700x507
2026-12-01 15:19:28 UTC  CROP  P14 P14_c03.jpg scan_box=251,1475,687,1540 size=700x104
2026-12-01 15:19:28 UTC  CROP  P09 P09_c03.jpg scan_box=796,1071,974,1155 size=700x330
2026-12-01 15:19:28 UTC  CROP  P16 P16_c03.jpg scan_box=267,2060,380,2143 size=700x514
2026-12-01 15:20:16 UTC  APPLY  places=14 changed=9 page_sha256=4d48ffa94a537a1dd14da056a1b3991198282834dffb774c79de3298ab493638 answers_sha256=51c34a875936caf124cf15a41d2d659145f10fec2436a7bd5a1d1c40a2525b78 unknown_commands=0
2026-12-01 15:20:17 UTC  DONE  all conditions hold
2026-12-01 15:44:15 UTC  DONE  all conditions hold
```
