# How the run worked: Q93_30_93_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_30_93_111

Page: cote 93, scan 111. Written by tools/done.py from out/progress.log, 2026-12-02 09:02:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 10 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 20 |
| low | 6 |
| medium | 6 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:33 UTC  PLACES  places=32 pictures=6 his=0 placed_by_map=45
2026-12-02 08:11:52 UTC  CROP  P01 P01_c01.jpg scan_box=231,54,419,133 size=700x294
2026-12-02 08:11:52 UTC  CROP  P02 P02_c01.jpg scan_box=678,27,885,122 size=700x321
2026-12-02 08:11:52 UTC  CROP  P03 P03_c01.jpg scan_box=1043,40,1124,116 size=700x657
2026-12-02 08:11:52 UTC  CROP  P04 P04_c01.jpg scan_box=783,105,1051,196 size=700x238
2026-12-02 08:11:52 UTC  CROP  P05 P05_c01.jpg scan_box=218,194,446,267 size=700x224
2026-12-02 08:11:52 UTC  CROP  P06 P06_c01.jpg scan_box=893,191,1289,273 size=700x145
2026-12-02 08:11:53 UTC  CROP  P07 P07_c01.jpg scan_box=1126,247,1378,337 size=700x250
2026-12-02 08:11:53 UTC  CROP  P09 P09_c01.jpg scan_box=915,455,1014,531 size=700x537
2026-12-02 08:11:53 UTC  CROP  P10 P10_c01.jpg scan_box=740,532,1321,611 size=700x95
2026-12-02 08:11:53 UTC  CROP  P11 P11_c01.jpg scan_box=1211,606,1367,713 size=700x480
2026-12-02 08:11:53 UTC  CROP  P12 P12_c01.jpg scan_box=494,697,619,760 size=700x353
2026-12-02 08:11:53 UTC  CROP  P13 P13_c01.jpg scan_box=712,766,1341,855 size=700x99
2026-12-02 08:11:53 UTC  CROP  P15 P15_c01.jpg scan_box=871,1028,1172,1123 size=700x221
2026-12-02 08:11:54 UTC  CROP  P16 P16_c01.jpg scan_box=702,1129,823,1181 size=700x301
2026-12-02 08:11:54 UTC  CROP  P18 P18_c01.jpg scan_box=846,1108,1276,1195 size=700x142
2026-12-02 08:11:54 UTC  CROP  P19 P19_c01.jpg scan_box=491,1198,641,1283 size=700x397
2026-12-02 08:11:54 UTC  CROP  P22 P22_c01.jpg scan_box=1116,1189,1337,1278 size=700x282
2026-12-02 08:11:54 UTC  CROP  P24 P24_c01.jpg scan_box=709,1290,1219,1385 size=700x130
2026-12-02 08:11:54 UTC  CROP  P25 P25_c01.jpg scan_box=488,1380,773,1470 size=700x221
2026-12-02 08:11:54 UTC  CROP  P26 P26_c01.jpg scan_box=920,1369,1040,1474 size=700x612
2026-12-02 08:11:55 UTC  CROP  P27 P27_c01.jpg scan_box=524,1461,657,1539 size=700x411
2026-12-02 08:11:55 UTC  CROP  P28 P28_c01.jpg scan_box=698,1486,813,1555 size=700x420
2026-12-02 08:11:55 UTC  CROP  P31 P31_c01.jpg scan_box=566,1649,646,1705 size=700x490
2026-12-02 08:11:55 UTC  CROP  P34 P34_c01.jpg scan_box=858,1691,964,1773 size=700x542
2026-12-02 08:11:55 UTC  CROP  P35 P35_c01.jpg scan_box=271,1757,690,1854 size=700x162
2026-12-02 08:11:55 UTC  CROP  P36 P36_c01.jpg scan_box=1008,1775,1116,1839 size=700x415
2026-12-02 08:11:55 UTC  CROP  P38 P38_c01.jpg scan_box=340,1919,538,1968 size=700x173
2026-12-02 08:11:56 UTC  CROP  P39 P39_c01.jpg scan_box=878,1915,1074,1970 size=700x196
2026-12-02 08:11:56 UTC  CROP  P42 P42_c01.jpg scan_box=341,1949,574,1994 size=700x135
2026-12-02 08:11:56 UTC  CROP  P44 P44_c01.jpg scan_box=718,2082,1038,2161 size=700x173
2026-12-02 08:11:56 UTC  CROP  P45 P45_c01.jpg scan_box=945,2104,1109,2167 size=700x269
2026-12-02 08:13:27 UTC  READINGS  places=32 letters=63 seen_sha256=c2e0adbdcfdc38a3e5b55f650d7b41f57213c45f40ff22c80fd1c3ae05879221
2026-12-02 08:14:59 UTC  CROP  P04 P04_c02.jpg scan_box=1035,111,1231,185 size=700x264
2026-12-02 08:15:00 UTC  CROP  P13 P13_c02.jpg scan_box=697,770,986,844 size=700x179
2026-12-02 08:15:00 UTC  CROP  P10 P10_c02.jpg scan_box=875,547,1311,604 size=700x92
2026-12-02 08:15:00 UTC  CROP  X01 X01_c01.jpg scan_box=768,467,997,547 size=700x245 on=G02
2026-12-02 08:15:00 UTC  CROP  X02 X02_c01.jpg scan_box=1136,247,1381,337 size=700x257 on=G01
2026-12-02 08:20:32 UTC  CROP  X03 X03_c01.jpg scan_box=1015,1777,1120,1839 size=700x413 on=G05
2026-12-02 08:22:10 UTC  APPLY  places=32 changed=17 page_sha256=55a0360803f4eefd293e231bbf64ac2587449db1b4ff43371ab07394dc4b2577 answers_sha256=5d27422333e3038abc4e95d3c1e49b720f42d365e9e792d8bc3574c5e587c454 unknown_commands=0
2026-12-02 08:22:11 UTC  DONE  all conditions hold
2026-12-02 08:58:11 UTC  DONE  all conditions hold
2026-12-02 09:02:30 UTC  APPLY  places=32 changed=17 page_sha256=55a0360803f4eefd293e231bbf64ac2587449db1b4ff43371ab07394dc4b2577 answers_sha256=41c8383ccfbf1587171c07fdf6d9c5ec0856c587c1a36a37322281a86394ff90 unknown_commands=0
2026-12-02 09:02:30 UTC  DONE  all conditions hold
2026-12-02 09:02:32 UTC  DONE  all conditions hold
```
