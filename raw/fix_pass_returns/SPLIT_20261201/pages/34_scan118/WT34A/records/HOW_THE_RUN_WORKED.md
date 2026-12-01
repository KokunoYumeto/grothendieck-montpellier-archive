# How the run worked: WT34A_34_118

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run WT34A_34_118

Page: cote 34, scan 118. Written by tools/done.py from out/progress.log, 2026-12-01 14:38:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 14:25:44 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=9
2026-12-01 14:26:21 UTC  CROP  P02 P02_c01.jpg scan_box=1254,155,1532,235 size=700x201
2026-12-01 14:26:21 UTC  CROP  P05 P05_c01.jpg scan_box=1293,238,1548,339 size=700x277
2026-12-01 14:26:21 UTC  CROP  P05 P05_c02.jpg scan_box=1398,246,1543,333 size=700x420
2026-12-01 14:26:21 UTC  CROP  P06 P06_c01.jpg scan_box=252,355,521,421 size=700x172
2026-12-01 14:26:22 UTC  CROP  P06 P06_c02.jpg scan_box=239,309,682,368 size=700x93
2026-12-01 14:26:22 UTC  CROP  P06 P06_c03.jpg scan_box=671,310,1097,359 size=700x81
2026-12-01 14:26:22 UTC  CROP  P07 P07_c01.jpg scan_box=1457,354,1554,414 size=700x433
2026-12-01 14:26:22 UTC  CROP  P08 P08_c01.jpg scan_box=264,660,496,738 size=700x235
2026-12-01 14:26:23 UTC  CROP  P09 P09_c01.jpg scan_box=655,644,763,709 size=700x421
2026-12-01 14:26:23 UTC  CROP  P10 P10_c01.jpg scan_box=257,751,494,818 size=700x198
2026-12-01 14:26:23 UTC  CROP  P15 P15_c01.jpg scan_box=658,1757,1091,1826 size=700x112
2026-12-01 14:26:23 UTC  CROP  P15 P15_c02.jpg scan_box=1084,1746,1508,1829 size=700x137
2026-12-01 14:26:23 UTC  CROP  P16 P16_c01.jpg scan_box=652,1805,977,1872 size=700x144
2026-12-01 14:26:24 UTC  CROP  P16 P16_c02.jpg scan_box=962,1795,1192,1855 size=700x183
2026-12-01 14:27:02 UTC  READINGS  places=9 letters=14 seen_sha256=2295f409d6cdfd433760aee32f67f5978b163667451d13d2f89afa1ea0ff2e76
2026-12-01 14:27:32 UTC  CROP  P02 P02_c02.jpg scan_box=1228,159,1538,243 size=700x190 on=G01
2026-12-01 14:27:33 UTC  CROP  P05 P05_c03.jpg scan_box=1298,254,1411,320 size=700x409 on=G01
2026-12-01 14:27:33 UTC  CROP  P05 P05_c04.jpg scan_box=1497,116,1647,162 size=700x215 on=G01
2026-12-01 14:27:33 UTC  CROP  P06 P06_c04.jpg scan_box=270,317,1097,367 size=700x42 on=G01
2026-12-01 14:27:34 UTC  CROP  P06 P06_c05.jpg scan_box=730,830,841,904 size=700x467 on=G02
2026-12-01 14:27:34 UTC  CROP  P06 P06_c06.jpg scan_box=1031,304,1108,362 size=700x527 on=G01
2026-12-01 14:27:34 UTC  CROP  P10 P10_c02.jpg scan_box=375,754,489,812 size=700x356 on=G02
2026-12-01 14:27:34 UTC  CROP  P15 P15_c03.jpg scan_box=303,1865,560,1940 size=700x204 on=G03
2026-12-01 14:28:09 UTC  CROP  P06 P06_c07.jpg scan_box=1055,310,1169,363 size=700x325 on=G01
2026-12-01 14:28:09 UTC  CROP  P06 P06_c08.jpg scan_box=260,314,683,368 size=700x89 on=G01
2026-12-01 14:28:09 UTC  CROP  P10 P10_c03.jpg scan_box=1389,743,1476,807 size=700x515 on=G02
2026-12-01 14:28:38 UTC  APPLY  places=9 changed=4 page_sha256=27f04dfa375814275ac38df9797340de45f5cdcbdd9d54572b511e77631def0d answers_sha256=25f45ca0c64c93afd6503b280ad3cded7440bf5390410e5a75d09aae11d6970f unknown_commands=0
2026-12-01 14:28:38 UTC  DONE  all conditions hold
2026-12-01 14:36:28 UTC  DONE  all conditions hold
2026-12-01 14:38:40 UTC  READINGS  places=9 letters=14 seen_sha256=d18bc84b273a59fce40c2a74d2b1ff1b0e7c95c14aae161c4b28dbf2f2b4b123
2026-12-01 14:38:41 UTC  APPLY  places=9 changed=4 page_sha256=27f04dfa375814275ac38df9797340de45f5cdcbdd9d54572b511e77631def0d answers_sha256=25f45ca0c64c93afd6503b280ad3cded7440bf5390410e5a75d09aae11d6970f unknown_commands=0
2026-12-01 14:38:41 UTC  DONE  all conditions hold
2026-12-01 14:38:43 UTC  DONE  all conditions hold
```
