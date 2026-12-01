# How the run worked: MT34A_34_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run MT34A_34_112

Page: cote 34, scan 112. Written by tools/done.py from out/progress.log, 2026-12-01 14:48:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 14:09:42 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=12
2026-12-01 14:10:46 UTC  CROP  P02 P02_c01.jpg scan_box=294,174,757,267 size=700x141
2026-12-01 14:10:47 UTC  CROP  P02 P02_c02.jpg scan_box=786,182,1040,250 size=700x187
2026-12-01 14:10:47 UTC  CROP  P03 P03_c01.jpg scan_box=411,93,526,199 size=700x645
2026-12-01 14:10:48 UTC  CROP  P03 P03_c02.jpg scan_box=419,257,548,394 size=659x700
2026-12-01 14:10:48 UTC  CROP  P05 P05_c01.jpg scan_box=555,546,787,613 size=700x202
2026-12-01 14:10:49 UTC  CROP  P05 P05_c02.jpg scan_box=800,547,1144,612 size=700x132
2026-12-01 14:10:49 UTC  CROP  P06 P06_c01.jpg scan_box=366,623,582,684 size=700x198
2026-12-01 14:10:50 UTC  CROP  P08 P08_c01.jpg scan_box=488,868,841,975 size=700x212
2026-12-01 14:10:50 UTC  CROP  P08 P08_c02.jpg scan_box=907,866,1272,971 size=700x201
2026-12-01 14:10:51 UTC  CROP  P08 P08_c03.jpg scan_box=1273,868,1625,955 size=700x173
2026-12-01 14:11:02 UTC  CROP  P11 P11_c01.jpg scan_box=282,1185,480,1258 size=700x258
2026-12-01 14:11:02 UTC  CROP  P11 P11_c02.jpg scan_box=457,1116,789,1207 size=700x192
2026-12-01 14:11:02 UTC  CROP  P12 P12_c01.jpg scan_box=490,1164,1261,1243 size=700x72
2026-12-01 14:11:03 UTC  CROP  P13 P13_c01.jpg scan_box=941,1230,1207,1295 size=700x171
2026-12-01 14:11:03 UTC  CROP  P15 P15_c01.jpg scan_box=1323,1309,1656,1377 size=700x143
2026-12-01 14:11:04 UTC  CROP  P17 P17_c01.jpg scan_box=573,1655,771,1747 size=700x325
2026-12-01 14:11:05 UTC  CROP  P17 P17_c02.jpg scan_box=1144,1644,1547,1748 size=700x181
2026-12-01 14:11:05 UTC  CROP  P18 P18_c01.jpg scan_box=607,1745,989,1865 size=700x220
2026-12-01 14:11:06 UTC  CROP  P18 P18_c02.jpg scan_box=1185,1729,1386,1866 size=700x477
2026-12-01 14:11:06 UTC  CROP  P19 P19_c01.jpg scan_box=318,1911,791,2003 size=700x136
2026-12-01 14:11:07 UTC  CROP  P19 P19_c02.jpg scan_box=985,1886,1466,1979 size=700x135
2026-12-01 14:11:36 UTC  READINGS  places=12 letters=23 seen_sha256=8caaeb520adbedec19954d285c9d526a2551edbb2ac82bb0b61f84120365381c
2026-12-01 14:11:59 UTC  CROP  P02 P02_c03.jpg scan_box=604,182,759,253 size=700x321
2026-12-01 14:12:00 UTC  CROP  P05 P05_c03.jpg scan_box=678,539,763,641 size=583x700
2026-12-01 14:12:01 UTC  CROP  P08 P08_c04.jpg scan_box=691,871,802,971 size=700x631
2026-12-01 14:12:01 UTC  CROP  P17 P17_c03.jpg scan_box=1362,1639,1552,1743 size=700x383
2026-12-01 14:12:02 UTC  CROP  P19 P19_c03.jpg scan_box=1128,1812,1584,1900 size=700x135
2026-12-01 14:12:02 UTC  CROP  P19 P19_c04.jpg scan_box=638,1938,764,2008 size=700x389
2026-12-01 14:12:03 UTC  CROP  P19 P19_c05.jpg scan_box=310,1987,1612,2085 size=700x53
2026-12-01 14:13:11 UTC  APPLY  places=12 changed=8 page_sha256=61ac9581112273d3abe821337f03dda8307e0d41e5a6debfe3fa3b821cec5932 answers_sha256=9b5b26e1d337723fb2965c58bb9edabba159dc23d9e5a65448504a84e61f0e4b unknown_commands=0
2026-12-01 14:13:12 UTC  DONE  all conditions hold
2026-12-01 14:47:50 UTC  APPLY  places=12 changed=8 page_sha256=61ac9581112273d3abe821337f03dda8307e0d41e5a6debfe3fa3b821cec5932 answers_sha256=32e1c44197dd3c97d66065b2fc4f3d835be1400977ed2b1a909ceef1f382c422 unknown_commands=0
2026-12-01 14:47:50 UTC  DONE  all conditions hold
2026-12-01 14:48:06 UTC  DONE  all conditions hold
```
