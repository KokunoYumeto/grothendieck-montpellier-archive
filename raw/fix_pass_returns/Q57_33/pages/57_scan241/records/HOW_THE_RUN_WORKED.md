# How the run worked: Q57_33_57_241

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_33_57_241

Page: cote 57, scan 241. Written by tools/done.py from out/progress.log, 2026-12-03 12:31:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:20:08 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=17
2026-12-03 12:22:16 UTC  CROP  P01 P01_c01.jpg scan_box=478,178,770,276 size=700x235
2026-12-03 12:22:16 UTC  CROP  P02 P02_c01.jpg scan_box=291,477,503,575 size=700x324
2026-12-03 12:22:16 UTC  CROP  P04 P04_c01.jpg scan_box=859,929,950,1008 size=700x608
2026-12-03 12:22:17 UTC  CROP  P05 P05_c01.jpg scan_box=1414,971,1581,1021 size=700x210 on=G03
2026-12-03 12:22:17 UTC  CROP  P06 P06_c01.jpg scan_box=898,1199,988,1249 size=700x389
2026-12-03 12:22:17 UTC  CROP  P07 P07_c01.jpg scan_box=1090,1179,1298,1257 size=700x262
2026-12-03 12:22:17 UTC  CROP  P08 P08_c01.jpg scan_box=1531,1170,1645,1275 size=700x645
2026-12-03 12:22:17 UTC  CROP  P09 P09_c01.jpg scan_box=1077,1276,1227,1342 size=700x308
2026-12-03 12:22:17 UTC  CROP  P11 P11_c01.jpg scan_box=429,1443,710,1533 size=700x224 on=G04
2026-12-03 12:22:18 UTC  CROP  P12 P12_c01.jpg scan_box=809,1472,992,1541 size=700x264
2026-12-03 12:22:18 UTC  CROP  P15 P15_c01.jpg scan_box=606,1537,1229,1620 size=700x93
2026-12-03 12:22:18 UTC  CROP  P15 P15_c02.jpg scan_box=1175,1559,1655,1675 size=700x169
2026-12-03 12:22:18 UTC  CROP  P15 P15_c03.jpg scan_box=604,1607,1249,1682 size=700x81
2026-12-03 12:22:18 UTC  CROP  P16 P16_c01.jpg scan_box=1285,1632,1632,1765 size=700x268
2026-12-03 12:22:18 UTC  CROP  P17 P17_c01.jpg scan_box=136,1860,507,2101 size=700x455
2026-12-03 12:22:18 UTC  CROP  P17 P17_c02.jpg scan_box=495,1853,1045,2125 size=700x346
2026-12-03 12:22:19 UTC  CROP  P17 P17_c03.jpg scan_box=1028,1837,1665,2108 size=700x298 on=page.jpg
2026-12-03 12:22:19 UTC  CROP  P18 P18_c01.jpg scan_box=63,290,412,589 size=700x600 on=G02
2026-12-03 12:22:19 UTC  CROP  P19 P19_c01.jpg scan_box=788,1015,1230,1080 size=700x103 on=G03
2026-12-03 12:22:19 UTC  CROP  P20 P20_c01.jpg scan_box=1213,1018,1648,1081 size=700x101 on=G03
2026-12-03 12:22:19 UTC  CROP  P21 P21_c01.jpg scan_box=488,1134,997,1207 size=700x100 on=G03
2026-12-03 12:24:06 UTC  READINGS  places=19 letters=34 seen_sha256=5a92ce310f7adecc14a253d415fdb3f34bf66b8f6ef95184f4740e963ad209ad
2026-12-03 12:27:26 UTC  CROP  X01 X01_c01.jpg scan_box=779,1019,1098,1134 size=700x252 on=G03
2026-12-03 12:27:27 UTC  CROP  X02 X02_c01.jpg scan_box=458,1129,1002,1243 size=700x147 on=G03
2026-12-03 12:27:27 UTC  CROP  X03 X03_c01.jpg scan_box=1258,1279,1444,1342 size=700x237 on=G03
2026-12-03 12:27:27 UTC  CROP  X04 X04_c01.jpg scan_box=1240,819,1424,937 size=700x449 on=G02
2026-12-03 12:30:43 UTC  APPLY  places=19 changed=14 page_sha256=5b8841fa4efadd2e823b0beaca6a0cc507477846f43474dcd2f21fc1bfee73ce answers_sha256=68d1d8668fce92b5171447e52c3e2cbceadb534b41df191b81e5f58f15940342 unknown_commands=1
2026-12-03 12:30:43 UTC  DONE  all conditions hold
2026-12-03 12:31:05 UTC  APPLY  places=19 changed=14 page_sha256=b9035d2740db3139e039b22bf409cdfe26a8de42bdb40cf4dcfb8e89140aae86 answers_sha256=3cb638719ab0cfafbe5af081f3cf2d758a2b2632122d23470324502ff93b29e7 unknown_commands=0
2026-12-03 12:31:05 UTC  DONE  all conditions hold
```
