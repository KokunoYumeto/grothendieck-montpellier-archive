# How the run worked: Q137_10_137_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_10_137_045

Page: cote 137, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 12:39:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 23 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:32:11 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=23
2026-12-03 12:33:17 UTC  CROP  P01 P01_c01.jpg scan_box=572,56,827,131 size=700x206
2026-12-03 12:33:17 UTC  CROP  P02 P02_c01.jpg scan_box=290,130,578,178 size=700x117
2026-12-03 12:33:18 UTC  CROP  P03 P03_c01.jpg scan_box=717,117,1182,170 size=700x80
2026-12-03 12:33:18 UTC  CROP  P04 P04_c01.jpg scan_box=1198,118,1407,185 size=700x224
2026-12-03 12:33:18 UTC  CROP  P05 P05_c01.jpg scan_box=436,182,681,269 size=700x249
2026-12-03 12:33:18 UTC  CROP  P06 P06_c01.jpg scan_box=724,606,1210,700 size=700x135
2026-12-03 12:33:18 UTC  CROP  P07 P07_c01.jpg scan_box=381,506,683,574 size=700x158
2026-12-03 12:33:18 UTC  CROP  P08 P08_c01.jpg scan_box=1140,483,1258,557 size=700x439
2026-12-03 12:33:18 UTC  CROP  P09 P09_c01.jpg scan_box=732,577,1166,666 size=700x144
2026-12-03 12:33:19 UTC  CROP  P09 P09_c02.jpg scan_box=1172,575,1514,658 size=700x170
2026-12-03 12:33:19 UTC  CROP  P10 P10_c01.jpg scan_box=936,650,1028,714 size=700x487
2026-12-03 12:33:19 UTC  CROP  P11 P11_c01.jpg scan_box=491,700,899,837 size=700x235
2026-12-03 12:33:19 UTC  CROP  P11 P11_c02.jpg scan_box=859,698,1139,765 size=700x168
2026-12-03 12:33:19 UTC  CROP  P12 P12_c01.jpg scan_box=506,853,924,1004 size=700x253
2026-12-03 12:33:19 UTC  CROP  P12 P12_c02.jpg scan_box=936,857,1185,959 size=700x287
2026-12-03 12:33:19 UTC  CROP  P13 P13_c01.jpg scan_box=329,1080,621,1162 size=700x197 on=page.jpg
2026-12-03 12:33:19 UTC  CROP  P14 P14_c01.jpg scan_box=1189,1249,1359,1315 size=700x272 on=G04
2026-12-03 12:33:20 UTC  CROP  P15 P15_c01.jpg scan_box=631,1371,761,1443 size=700x388
2026-12-03 12:33:20 UTC  CROP  P16 P16_c01.jpg scan_box=1262,1381,1472,1443 size=700x207
2026-12-03 12:33:20 UTC  CROP  P17 P17_c01.jpg scan_box=487,1517,635,1579 size=700x293
2026-12-03 12:33:20 UTC  CROP  P18 P18_c01.jpg scan_box=939,1513,1160,1580 size=700x212
2026-12-03 12:33:20 UTC  CROP  P19 P19_c01.jpg scan_box=1171,1514,1406,1580 size=700x197
2026-12-03 12:33:20 UTC  CROP  P20 P20_c01.jpg scan_box=744,1638,1058,1715 size=700x172
2026-12-03 12:33:20 UTC  CROP  P20 P20_c02.jpg scan_box=1056,1643,1318,1705 size=700x166 on=G04
2026-12-03 12:33:20 UTC  CROP  P21 P21_c01.jpg scan_box=346,1718,512,1773 size=700x232 on=G05
2026-12-03 12:33:21 UTC  CROP  P22 P22_c01.jpg scan_box=535,1716,830,1781 size=700x154
2026-12-03 12:33:21 UTC  CROP  P23 P23_c01.jpg scan_box=501,1780,889,1842 size=700x112
2026-12-03 12:33:21 UTC  CROP  P23 P23_c02.jpg scan_box=828,1765,1217,1913 size=700x266 on=page.jpg
2026-12-03 12:33:21 UTC  CROP  P24 P24_c01.jpg scan_box=144,791,407,941 size=700x399 on=G02
2026-12-03 12:34:35 UTC  CROP  P06 P06_c02.jpg scan_box=862,268,1325,356 size=700x133 on=G01
2026-12-03 12:35:08 UTC  READINGS  places=24 letters=45 seen_sha256=861f68e84edd8a393e726d3c8f09cd1b37d0b89cb3f5874153ed49c36b06d05d
2026-12-03 12:37:40 UTC  CROP  X01 X01_c01.jpg scan_box=576,58,650,128 size=700x662 on=G01
2026-12-03 12:39:02 UTC  APPLY  places=24 changed=23 page_sha256=4ace7284be732ccc36a06770c4508ba1ae5249fda51902f5751d51010dc8b806 answers_sha256=66345218e64a12201649e4ba792e170bda767ddcd931e4d491965d0c92b1e00d unknown_commands=0
2026-12-03 12:39:03 UTC  DONE  all conditions hold
```
