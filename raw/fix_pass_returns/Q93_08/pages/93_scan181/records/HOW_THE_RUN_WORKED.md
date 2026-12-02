# How the run worked: Q93_08_93_181

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_08_93_181

Page: cote 93, scan 181. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:46 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=18
2026-12-02 11:43:34 UTC  CROP  P01 P01_c01.jpg scan_box=457,106,706,313 size=700x582
2026-12-02 11:43:34 UTC  CROP  P01 P01_c02.jpg scan_box=766,96,1158,211 size=700x205
2026-12-02 11:43:34 UTC  CROP  P01 P01_c03.jpg scan_box=814,208,1152,343 size=700x280
2026-12-02 11:43:34 UTC  CROP  P01 P01_c04.jpg scan_box=1299,170,1575,273 size=700x261
2026-12-02 11:43:34 UTC  CROP  P03 P03_c01.jpg scan_box=520,630,857,721 size=700x189
2026-12-02 11:43:35 UTC  CROP  P05 P05_c01.jpg scan_box=532,782,948,876 size=700x158
2026-12-02 11:43:35 UTC  CROP  P05 P05_c02.jpg scan_box=969,782,1361,894 size=700x200
2026-12-02 11:43:35 UTC  CROP  P05 P05_c03.jpg scan_box=1390,741,1638,860 size=700x336 on=page.jpg
2026-12-02 11:43:35 UTC  CROP  P07 P07_c01.jpg scan_box=744,913,982,990 size=700x226
2026-12-02 11:43:35 UTC  CROP  P08 P08_c01.jpg scan_box=668,976,1111,1027 size=700x81
2026-12-02 11:43:36 UTC  CROP  P09 P09_c01.jpg scan_box=1119,997,1385,1082 size=700x224
2026-12-02 11:43:36 UTC  CROP  P09 P09_c02.jpg scan_box=1447,973,1676,1084 size=700x339 on=page.jpg
2026-12-02 11:43:36 UTC  CROP  P10 P10_c01.jpg scan_box=1414,1061,1640,1148 size=700x269
2026-12-02 11:43:36 UTC  CROP  P13 P13_c01.jpg scan_box=558,1345,803,1443 size=700x280
2026-12-02 11:43:36 UTC  CROP  P14 P14_c01.jpg scan_box=933,1424,1192,1499 size=700x203
2026-12-02 11:43:37 UTC  CROP  P15 P15_c01.jpg scan_box=556,1577,845,1677 size=700x242
2026-12-02 11:43:37 UTC  CROP  P15 P15_c02.jpg scan_box=527,1689,948,1834 size=700x241
2026-12-02 11:43:37 UTC  CROP  P16 P16_c01.jpg scan_box=988,1802,1122,1882 size=700x418
2026-12-02 11:43:37 UTC  CROP  P17 P17_c01.jpg scan_box=1236,1788,1427,1866 size=700x286
2026-12-02 11:43:37 UTC  CROP  P18 P18_c01.jpg scan_box=602,1902,1053,2106 size=700x317
2026-12-02 11:43:37 UTC  CROP  P19 P19_c01.jpg scan_box=30,1909,389,2134 size=700x439 on=page.jpg
2026-12-02 11:43:38 UTC  CROP  P20 P20_c01.jpg scan_box=1255,1862,1665,2037 size=700x299 on=G04
2026-12-02 11:45:13 UTC  CROP  P04 P04_c01.jpg scan_box=373,724,604,796 size=700x218
2026-12-02 11:45:13 UTC  CROP  P08 P08_c02.jpg scan_box=958,975,1109,1025 size=700x232
2026-12-02 11:45:13 UTC  CROP  P15 P15_c03.jpg scan_box=850,1701,958,1771 size=700x454
2026-12-02 11:45:13 UTC  CROP  P19 P19_c02.jpg scan_box=92,1973,373,2124 size=700x376
2026-12-02 11:46:05 UTC  READINGS  places=16 letters=32 seen_sha256=dc3c55740c65f3ae0b9137acc465f641a827a5141f4f473cf189a3a48ec4230a
2026-12-02 11:49:37 UTC  APPLY  places=16 changed=9 page_sha256=e7d3a35cf5d6ce7b901552dfdadaca652a2b8280b301dfaf79ccddeaead2934e answers_sha256=a85582a245fc724e3df1cc789cb407d250cedcbdbe9828e4efd26dccb4519c48 unknown_commands=0
2026-12-02 11:49:38 UTC  DONE  all conditions hold
2026-12-02 12:09:30 UTC  APPLY  places=16 changed=9 page_sha256=e7d3a35cf5d6ce7b901552dfdadaca652a2b8280b301dfaf79ccddeaead2934e answers_sha256=1809bc145e19d261c0ecabd5ba9c3067165d410a448e2bb571d1811835737cd8 unknown_commands=0
2026-12-02 12:09:31 UTC  DONE  all conditions hold
2026-12-02 12:11:02 UTC  DONE  all conditions hold
```
