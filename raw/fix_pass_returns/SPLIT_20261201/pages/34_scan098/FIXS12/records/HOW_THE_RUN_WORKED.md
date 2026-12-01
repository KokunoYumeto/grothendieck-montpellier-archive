# How the run worked: FIXS12_34_098

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS12_34_098

Page: cote 34, scan 98. Written by tools/done.py from out/progress.log, 2026-12-01 15:22:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 11 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:53:08 UTC  PLACES  places=30 pictures=4 his=0 placed_by_map=29
2026-12-01 10:54:15 UTC  CROP  P01 P01_c01.jpg scan_box=250,145,494,211 size=700x189
2026-12-01 10:54:15 UTC  CROP  P02 P02_c01.jpg scan_box=573,146,902,204 size=700x123
2026-12-01 10:54:15 UTC  CROP  P03 P03_c01.jpg scan_box=916,121,1380,179 size=700x88
2026-12-01 10:54:16 UTC  CROP  P04 P04_c01.jpg scan_box=548,211,943,313 size=700x181
2026-12-01 10:54:16 UTC  CROP  P04 P04_c02.jpg scan_box=708,223,836,304 size=700x443
2026-12-01 10:54:16 UTC  CROP  P05 P05_c01.jpg scan_box=453,427,643,505 size=700x287
2026-12-01 10:54:17 UTC  CROP  P05 P05_c02.jpg scan_box=494,465,679,537 size=700x272
2026-12-01 10:54:17 UTC  CROP  P06 P06_c01.jpg scan_box=1035,462,1540,513 size=700x71
2026-12-01 10:54:18 UTC  CROP  P07 P07_c01.jpg scan_box=267,654,401,724 size=700x366
2026-12-01 10:54:18 UTC  CROP  P08 P08_c01.jpg scan_box=483,655,744,741 size=700x231
2026-12-01 10:54:19 UTC  CROP  P09 P09_c01.jpg scan_box=543,692,1519,770 size=700x56
2026-12-01 10:54:19 UTC  CROP  P09 P09_c02.jpg scan_box=1337,688,1518,750 size=700x240
2026-12-01 10:54:20 UTC  CROP  P10 P10_c01.jpg scan_box=1155,869,1519,974 size=700x202
2026-12-01 10:54:20 UTC  CROP  P11 P11_c01.jpg scan_box=1427,994,1638,1066 size=700x239
2026-12-01 10:54:20 UTC  CROP  P12 P12_c01.jpg scan_box=1284,1071,1359,1146 size=700x700
2026-12-01 10:54:21 UTC  CROP  P13 P13_c01.jpg scan_box=731,1255,847,1315 size=700x362
2026-12-01 10:54:21 UTC  CROP  P14 P14_c01.jpg scan_box=650,1512,1005,1597 size=700x168
2026-12-01 10:54:21 UTC  CROP  P15 P15_c01.jpg scan_box=1160,1461,1653,1574 size=700x160
2026-12-01 10:54:22 UTC  CROP  P15 P15_c02.jpg scan_box=261,1588,826,1683 size=700x118
2026-12-01 10:54:22 UTC  CROP  P16 P16_c01.jpg scan_box=819,1554,1176,1655 size=700x198
2026-12-01 10:54:24 UTC  CROP  P17 P17_c01.jpg scan_box=1122,1644,1195,1704 size=700x575
2026-12-01 10:54:24 UTC  CROP  P18 P18_c01.jpg scan_box=1444,1619,1538,1682 size=700x469
2026-12-01 10:54:25 UTC  CROP  P19 P19_c01.jpg scan_box=797,1736,885,1804 size=700x541
2026-12-01 10:54:25 UTC  CROP  P21 P21_c01.jpg scan_box=906,2126,1228,2149 size=700x50
2026-12-01 10:54:26 UTC  CROP  P22 P22_c01.jpg scan_box=1559,1795,1653,1869 size=700x551 on=G04
2026-12-01 10:54:26 UTC  CROP  P23 P23_c01.jpg scan_box=425,1901,525,1969 size=700x476
2026-12-01 10:54:27 UTC  CROP  P24 P24_c01.jpg scan_box=767,1939,831,2029 size=498x700
2026-12-01 10:54:28 UTC  CROP  P25 P25_c01.jpg scan_box=827,1932,923,2011 size=700x576
2026-12-01 10:54:28 UTC  CROP  P26 P26_c01.jpg scan_box=1521,1912,1604,1977 size=700x548
2026-12-01 10:54:28 UTC  CROP  P28 P28_c01.jpg scan_box=1247,2005,1320,2073 size=700x652
2026-12-01 10:54:29 UTC  CROP  P29 P29_c01.jpg scan_box=1402,1975,1497,2054 size=700x582
2026-12-01 10:54:29 UTC  CROP  P30 P30_c01.jpg scan_box=72,646,247,771 size=700x500 on=G02
2026-12-01 10:55:27 UTC  CROP  P03 P03_c02.jpg scan_box=1277,116,1341,163 size=700x514
2026-12-01 10:55:27 UTC  CROP  P05 P05_c03.jpg scan_box=489,457,678,530 size=700x270
2026-12-01 10:55:27 UTC  CROP  P13 P13_c02.jpg scan_box=734,1270,847,1330 size=700x372
2026-12-01 10:55:27 UTC  CROP  P21 P21_c02.jpg scan_box=875,1803,1280,1883 size=700x138
2026-12-01 10:55:28 UTC  CROP  P23 P23_c02.jpg scan_box=605,1889,737,1946 size=700x302
2026-12-01 10:55:28 UTC  CROP  P23 P23_c03.jpg scan_box=337,728,602,806 size=700x206 on=G02
2026-12-01 10:55:28 UTC  CROP  P29 P29_c02.jpg scan_box=1410,2002,1640,2093 size=700x277
2026-12-01 10:56:08 UTC  READINGS  places=30 letters=50 seen_sha256=6a74d6014dd79896b754bd66f87398b88458105f455c78bef801031e6aeb64c2
2026-12-01 10:58:04 UTC  APPLY-STOPPED  row P14: the braces of the reading 'Corollaire 3.5} \deleted{Nous supposons que}' do not balance; mend the reading.
2026-12-01 10:58:28 UTC  APPLY  places=30 changed=14 page_sha256=67ad3132fd4090f787a998f94427b3ee1fc6e19250a0344a8822903d7bf064eb answers_sha256=b41e2f1b887e6140fcde484f3988e9cdbe98cdd8f1292cc148c58fde587f0857 unknown_commands=0
2026-12-01 10:58:29 UTC  DONE  all conditions hold
2026-12-01 15:22:03 UTC  DONE  all conditions hold
```
