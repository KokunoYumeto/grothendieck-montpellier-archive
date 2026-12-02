# How the run worked: Q85_06_85_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_06_85_035

Page: cote 85, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 09:26:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 5 |
| SKELETON | 5 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 24 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 23 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:07:17 UTC  PLACES  places=33 pictures=5 his=0 placed_by_map=33
2026-12-02 09:09:52 UTC  CROP  P01 P01_c01.jpg scan_box=1486,243,1565,318 size=700x665
2026-12-02 09:09:52 UTC  CROP  P03 P03_c01.jpg scan_box=282,296,495,360 size=700x210
2026-12-02 09:09:52 UTC  CROP  P04 P04_c01.jpg scan_box=586,342,829,403 size=700x176
2026-12-02 09:09:52 UTC  CROP  P06 P06_c01.jpg scan_box=1398,582,1613,663 size=700x264
2026-12-02 09:09:52 UTC  CROP  P07 P07_c01.jpg scan_box=1168,667,1358,752 size=700x313
2026-12-02 09:09:52 UTC  CROP  P08 P08_c01.jpg scan_box=194,730,455,810 size=700x215
2026-12-02 09:09:53 UTC  CROP  P09 P09_c01.jpg scan_box=516,723,754,801 size=700x229
2026-12-02 09:09:53 UTC  CROP  P10 P10_c01.jpg scan_box=678,805,723,846 size=700x638
2026-12-02 09:09:53 UTC  CROP  P11 P11_c01.jpg scan_box=854,782,965,844 size=700x391
2026-12-02 09:09:53 UTC  CROP  P12 P12_c01.jpg scan_box=1012,791,1110,866 size=700x536
2026-12-02 09:09:53 UTC  CROP  P13 P13_c01.jpg scan_box=1203,778,1654,866 size=700x137
2026-12-02 09:09:53 UTC  CROP  P14 P14_c01.jpg scan_box=1536,713,1626,796 size=700x646
2026-12-02 09:09:53 UTC  CROP  P15 P15_c01.jpg scan_box=1424,1072,1658,1153 size=700x242
2026-12-02 09:09:54 UTC  CROP  P16 P16_c01.jpg scan_box=621,845,873,988 size=700x397 on=G02
2026-12-02 09:09:54 UTC  CROP  P17 P17_c01.jpg scan_box=344,1084,687,1178 size=700x192
2026-12-02 09:09:54 UTC  CROP  P18 P18_c01.jpg scan_box=495,1204,632,1305 size=700x516
2026-12-02 09:09:54 UTC  CROP  P19 P19_c01.jpg scan_box=1295,1295,1658,1388 size=700x179
2026-12-02 09:09:54 UTC  CROP  P20 P20_c01.jpg scan_box=1312,1374,1530,1458 size=700x270
2026-12-02 09:09:54 UTC  CROP  P21 P21_c01.jpg scan_box=1491,1380,1644,1459 size=700x361
2026-12-02 09:09:55 UTC  CROP  P22 P22_c01.jpg scan_box=949,1725,1055,1802 size=700x508
2026-12-02 09:09:55 UTC  CROP  P23 P23_c01.jpg scan_box=1023,1792,1194,1881 size=700x364
2026-12-02 09:09:55 UTC  CROP  P24 P24_c01.jpg scan_box=387,1922,1197,2031 size=700x94
2026-12-02 09:09:55 UTC  CROP  P25 P25_c01.jpg scan_box=1225,1869,1640,2007 size=700x233
2026-12-02 09:09:55 UTC  CROP  P27 P27_c01.jpg scan_box=834,2006,1267,2091 size=700x137
2026-12-02 09:09:55 UTC  CROP  P28 P28_c01.jpg scan_box=857,2099,1072,2161 size=700x202
2026-12-02 09:09:55 UTC  CROP  P34 P34_c01.jpg scan_box=722,2267,937,2318 size=700x166 on=G05
2026-12-02 09:10:27 UTC  CROP  P35 P35_c01.jpg scan_box=28,405,219,601 size=682x700 on=G01
2026-12-02 09:10:28 UTC  CROP  P36 P36_c01.jpg scan_box=21,896,298,1174 size=697x700 on=G03
2026-12-02 09:10:28 UTC  CROP  P37 P37_c01.jpg scan_box=828,996,1034,1101 size=700x357 on=G03
2026-12-02 09:10:28 UTC  CROP  P38 P38_c01.jpg scan_box=1024,1042,1660,1181 size=700x153 on=G03
2026-12-02 09:10:28 UTC  CROP  P39 P39_c01.jpg scan_box=22,1806,501,2024 size=700x319 on=G04
2026-12-02 09:10:28 UTC  CROP  P40 P40_c01.jpg scan_box=126,2254,590,2345 size=700x137 on=G05
2026-12-02 09:11:24 UTC  READINGS  places=33 letters=64 seen_sha256=d135bc55eef23d3f8b9c08f6099db8bb7b0bc08a73f93291f957ac48edc8ae08
2026-12-02 09:13:24 UTC  CROP  P35 P35_c02.jpg scan_box=24,899,238,1086 size=700x612 on=G03
2026-12-02 09:13:24 UTC  CROP  P38 P38_c02.jpg scan_box=22,1806,504,2022 size=700x314 on=G04
2026-12-02 09:13:24 UTC  CROP  P39 P39_c02.jpg scan_box=130,2253,590,2345 size=700x140 on=G05
2026-12-02 09:13:25 UTC  CROP  P15 P15_c02.jpg scan_box=1046,1104,1473,1153 size=700x80
2026-12-02 09:13:25 UTC  CROP  X01 X01_c01.jpg scan_box=538,23,830,116 size=700x223 on=page.jpg
2026-12-02 09:13:25 UTC  CROP  X02 X02_c01.jpg scan_box=1235,1641,1599,1736 size=700x183 on=G04
2026-12-02 09:18:25 UTC  CROP  X03 X03_c01.jpg scan_box=1174,327,1310,411 size=700x432 on=G01
2026-12-02 09:23:27 UTC  APPLY  places=33 changed=10 page_sha256=db20c56e76319644106b80c3ebca5174cc25a4322622392bb39438fc98ac53e5 answers_sha256=a3615ef8edd3ee1d94e5452f07461a769544fad221445c13b48c096cc3eef5ea unknown_commands=0
2026-12-02 09:23:27 UTC  DONE  all conditions hold
2026-12-02 09:23:58 UTC  APPLY  places=33 changed=10 page_sha256=db20c56e76319644106b80c3ebca5174cc25a4322622392bb39438fc98ac53e5 answers_sha256=dda4aa843c6b4105c418f9884d604c4c2182f658ccb6dadccdc0e338105f32d8 unknown_commands=0
2026-12-02 09:23:58 UTC  DONE  all conditions hold
2026-12-02 09:25:55 UTC  APPLY  places=33 changed=10 page_sha256=c337b619927324c30acd17050ab234b5e5f42dbee39e59667c3f834955ecf455 answers_sha256=01b044b1671d78aa4de959bff64c70bc63e303fa81655f31ecef9fc19947f670 unknown_commands=0
2026-12-02 09:25:55 UTC  DONE  all conditions hold
2026-12-02 09:26:19 UTC  DONE  all conditions hold
```
