# How the run worked: Q19_03_19_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_03_19_016

Page: cote 19, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 17 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:35:35 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=26
2026-12-02 08:36:55 UTC  CROP  P01 P01_c01.jpg scan_box=283,80,650,150 size=700x134
2026-12-02 08:36:55 UTC  CROP  P03 P03_c01.jpg scan_box=826,164,941,229 size=700x396
2026-12-02 08:36:55 UTC  CROP  P04 P04_c01.jpg scan_box=1156,245,1444,340 size=700x231
2026-12-02 08:36:56 UTC  CROP  P04 P04_c02.jpg scan_box=493,221,586,289 size=700x512
2026-12-02 08:36:56 UTC  CROP  P06 P06_c01.jpg scan_box=1075,347,1186,414 size=700x423
2026-12-02 08:36:56 UTC  CROP  P07 P07_c01.jpg scan_box=489,526,579,617 size=692x700
2026-12-02 08:36:56 UTC  CROP  P07 P07_c02.jpg scan_box=819,529,1146,614 size=700x182
2026-12-02 08:36:57 UTC  CROP  P08 P08_c01.jpg scan_box=285,727,479,788 size=700x220
2026-12-02 08:36:57 UTC  CROP  P09 P09_c01.jpg scan_box=434,771,1023,832 size=700x72
2026-12-02 08:36:57 UTC  CROP  P10 P10_c01.jpg scan_box=1456,838,1579,946 size=700x615
2026-12-02 08:36:57 UTC  CROP  P11 P11_c01.jpg scan_box=622,989,884,1086 size=700x259
2026-12-02 08:36:57 UTC  CROP  P12 P12_c01.jpg scan_box=1097,991,1222,1082 size=700x510
2026-12-02 08:36:58 UTC  CROP  P13 P13_c01.jpg scan_box=1267,1175,1578,1259 size=700x189
2026-12-02 08:36:58 UTC  CROP  P16 P16_c01.jpg scan_box=1376,1361,1687,1438 size=700x173
2026-12-02 08:36:58 UTC  CROP  P17 P17_c01.jpg scan_box=602,1534,742,1593 size=700x295
2026-12-02 08:36:58 UTC  CROP  P19 P19_c01.jpg scan_box=1049,1815,1489,1949 size=700x213
2026-12-02 08:36:59 UTC  CROP  P20 P20_c01.jpg scan_box=1135,1958,1270,2032 size=700x384
2026-12-02 08:36:59 UTC  CROP  P21 P21_c01.jpg scan_box=361,2022,437,2137 size=463x700
2026-12-02 08:36:59 UTC  CROP  P22 P22_c01.jpg scan_box=986,2050,1434,2126 size=700x119
2026-12-02 08:36:59 UTC  CROP  P24 P24_c01.jpg scan_box=651,2117,853,2184 size=700x232
2026-12-02 08:37:00 UTC  CROP  P25 P25_c01.jpg scan_box=900,2118,1395,2187 size=700x98
2026-12-02 08:37:00 UTC  CROP  P26 P26_c01.jpg scan_box=120,2122,290,2219 size=700x399
2026-12-02 08:37:00 UTC  CROP  P27 P27_c01.jpg scan_box=25,1038,354,1400 size=636x700 on=G03
2026-12-02 08:37:00 UTC  CROP  P28 P28_c01.jpg scan_box=92,2095,387,2224 size=700x306 on=G06
2026-12-02 08:38:07 UTC  READINGS  places=25 letters=49 seen_sha256=cd7ea701ff646897fc5ac79b34e070151a3477a817cee3fd50c99a993a20f3a9
2026-12-02 08:39:37 UTC  CROP  P19 P19_c02.jpg scan_box=909,1711,1527,1808 size=700x110
2026-12-02 08:39:37 UTC  CROP  P17 P17_c02.jpg scan_box=876,1532,1155,1595 size=700x158
2026-12-02 08:39:37 UTC  CROP  P27 P27_c02.jpg scan_box=184,1174,331,1231 size=700x271 on=G03
2026-12-02 08:42:43 UTC  APPLY  places=25 changed=5 page_sha256=8d4a53e8bfdb522eebf408e7bdbbfd6ecd8f33475e9ea4162b445f9f03a3f440 answers_sha256=f9823cb5234c749ad5479ac51d478be363e3f992e6c0ed51e42b613e3a2caa40 unknown_commands=0
2026-12-02 08:42:43 UTC  DONE  all conditions hold
2026-12-02 09:03:56 UTC  DONE  all conditions hold
```
