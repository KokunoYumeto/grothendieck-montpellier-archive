# How the run worked: Q19_02_19_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_02_19_010

Page: cote 19, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 10:21:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 11 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:51:33 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=31
2026-12-02 09:53:46 UTC  CROP  P01 P01_c01.jpg scan_box=922,57,1483,140 size=700x104
2026-12-02 09:53:47 UTC  CROP  P02 P02_c01.jpg scan_box=625,120,873,214 size=700x265
2026-12-02 09:53:47 UTC  CROP  P03 P03_c01.jpg scan_box=917,120,1133,211 size=700x295
2026-12-02 09:53:47 UTC  CROP  P04 P04_c01.jpg scan_box=1170,130,1642,223 size=700x138
2026-12-02 09:53:47 UTC  CROP  P05 P05_c01.jpg scan_box=760,214,1375,292 size=700x89
2026-12-02 09:53:47 UTC  CROP  P06 P06_c01.jpg scan_box=521,273,672,358 size=700x394
2026-12-02 09:53:47 UTC  CROP  P07 P07_c01.jpg scan_box=686,266,878,348 size=700x299
2026-12-02 09:53:47 UTC  CROP  P08 P08_c01.jpg scan_box=864,262,975,351 size=700x561
2026-12-02 09:53:48 UTC  CROP  P11 P11_c01.jpg scan_box=526,325,677,425 size=700x464
2026-12-02 09:53:48 UTC  CROP  P12 P12_c01.jpg scan_box=549,451,792,539 size=700x253
2026-12-02 09:53:48 UTC  CROP  P12 P12_c02.jpg scan_box=916,439,1198,527 size=700x218
2026-12-02 09:53:48 UTC  CROP  P13 P13_c01.jpg scan_box=707,535,1199,621 size=700x122
2026-12-02 09:53:48 UTC  CROP  P14 P14_c01.jpg scan_box=540,630,1017,730 size=700x147
2026-12-02 09:53:48 UTC  CROP  P15 P15_c01.jpg scan_box=536,723,1016,827 size=700x152
2026-12-02 09:53:48 UTC  CROP  P16 P16_c01.jpg scan_box=508,805,823,903 size=700x218
2026-12-02 09:53:49 UTC  CROP  P16 P16_c02.jpg scan_box=929,790,1271,875 size=700x174
2026-12-02 09:53:49 UTC  CROP  P17 P17_c01.jpg scan_box=864,874,1447,993 size=700x143
2026-12-02 09:53:49 UTC  CROP  P18 P18_c01.jpg scan_box=1305,1071,1424,1141 size=700x412
2026-12-02 09:53:49 UTC  CROP  P19 P19_c01.jpg scan_box=589,1174,917,1278 size=700x222
2026-12-02 09:53:49 UTC  CROP  P19 P19_c02.jpg scan_box=598,1264,926,1368 size=700x222
2026-12-02 09:53:49 UTC  CROP  P20 P20_c01.jpg scan_box=662,1355,1020,1442 size=700x170
2026-12-02 09:53:49 UTC  CROP  P21 P21_c01.jpg scan_box=693,1515,1022,1635 size=700x255
2026-12-02 09:53:50 UTC  CROP  P21 P21_c02.jpg scan_box=817,1604,1180,1710 size=700x204 on=G05
2026-12-02 09:53:50 UTC  CROP  P21 P21_c03.jpg scan_box=1120,1581,1543,1684 size=700x170 on=G05
2026-12-02 09:53:50 UTC  CROP  P21 P21_c04.jpg scan_box=1295,1389,1670,1703 size=700x586
2026-12-02 09:53:50 UTC  CROP  P22 P22_c01.jpg scan_box=1285,1675,1649,1786 size=700x213 on=G05
2026-12-02 09:53:50 UTC  CROP  P23 P23_c01.jpg scan_box=476,1808,644,1875 size=700x279 on=G05
2026-12-02 09:53:50 UTC  CROP  P24 P24_c01.jpg scan_box=781,1784,886,1854 size=700x467 on=G05
2026-12-02 09:53:50 UTC  CROP  P25 P25_c01.jpg scan_box=1136,1767,1248,1841 size=700x462 on=G05
2026-12-02 09:53:51 UTC  CROP  P26 P26_c01.jpg scan_box=643,1820,1164,1923 size=700x138 on=G05
2026-12-02 09:53:51 UTC  CROP  P26 P26_c02.jpg scan_box=1175,1766,1650,1874 size=700x159 on=G05
2026-12-02 09:53:51 UTC  CROP  P27 P27_c01.jpg scan_box=693,1872,974,1954 size=700x204 on=G05
2026-12-02 09:53:51 UTC  CROP  P29 P29_c01.jpg scan_box=1069,1943,1338,2021 size=700x203 on=G05
2026-12-02 09:53:51 UTC  CROP  P30 P30_c01.jpg scan_box=720,2069,884,2129 size=700x256
2026-12-02 09:53:51 UTC  CROP  P31 P31_c01.jpg scan_box=719,2011,1221,2096 size=700x119
2026-12-02 09:53:51 UTC  CROP  X01 X01_c01.jpg scan_box=1356,1839,1623,1933 size=700x246 on=G05
2026-12-02 09:56:12 UTC  READINGS  places=28 letters=56 seen_sha256=abc65e230020f03b3ee1b1d2b0c58aa14cca3c6afae8a65f878dd5d5fc439003
2026-12-02 09:58:53 UTC  CROP  P07 P07_c02.jpg scan_box=792,276,873,348 size=700x622
2026-12-02 09:58:53 UTC  CROP  P12 P12_c03.jpg scan_box=985,443,1058,501 size=700x556
2026-12-02 10:01:26 UTC  APPLY  places=28 changed=9 page_sha256=e8659cba01ae0417db5d7970158bce0f623d0a03b1524fd06d34ce3c655702dc answers_sha256=36fe489fef5bfa6bfca07eb230f2dab3d2e643c64fab19574f4d092a71fc32e5 unknown_commands=0
2026-12-02 10:01:26 UTC  DONE  all conditions hold
2026-12-02 10:20:27 UTC  DONE  all conditions hold
2026-12-02 10:21:05 UTC  DONE  all conditions hold
```
