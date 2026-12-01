# How the run worked: FIXA118_69_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA118_69_039

Page: cote 69, scan 39. Written by tools/done.py from out/progress.log, 2026-12-01 11:50:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 18 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 11:20:59 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=0
2026-12-01 11:23:01 UTC  CROP  P01 P01_c01.jpg scan_box=822,59,1038,137 size=700x253 on=G01
2026-12-01 11:23:01 UTC  CROP  P02 P02_c01.jpg scan_box=1128,175,1410,270 size=700x236 on=G02
2026-12-01 11:23:02 UTC  CROP  P03 P03_c01.jpg scan_box=1273,255,1371,318 size=700x450 on=G02
2026-12-01 11:23:02 UTC  CROP  P05 P05_c01.jpg scan_box=672,375,858,445 size=700x263 on=G03
2026-12-01 11:23:15 UTC  CROP  P05 P05_c02.jpg scan_box=803,372,1053,451 size=700x221 on=G03
2026-12-01 11:23:15 UTC  CROP  P06 P06_c01.jpg scan_box=778,538,1077,623 size=700x199 on=G03
2026-12-01 11:23:15 UTC  CROP  P06 P06_c02.jpg scan_box=1061,537,1400,633 size=700x198 on=G03
2026-12-01 11:23:16 UTC  CROP  P07 P07_c01.jpg scan_box=858,780,1111,909 size=700x357 on=G03
2026-12-01 11:23:23 UTC  CROP  P04 P04_c01.jpg scan_box=417,310,731,379 size=700x154 on=G02
2026-12-01 11:23:23 UTC  CROP  P08 P08_c01.jpg scan_box=314,904,458,1013 size=700x530 on=G04
2026-12-01 11:23:24 UTC  CROP  P09 P09_c01.jpg scan_box=832,975,1245,1109 size=700x227 on=G04
2026-12-01 11:23:24 UTC  CROP  P10 P10_c01.jpg scan_box=250,1072,381,1145 size=700x390 on=G05
2026-12-01 11:23:34 UTC  CROP  P11 P11_c01.jpg scan_box=429,1096,513,1169 size=700x608 on=G05
2026-12-01 11:23:34 UTC  CROP  P12 P12_c01.jpg scan_box=408,1304,572,1396 size=700x393 on=G06
2026-12-01 11:23:34 UTC  CROP  P13 P13_c01.jpg scan_box=615,1342,904,1451 size=700x264 on=G07
2026-12-01 11:23:34 UTC  CROP  P14 P14_c01.jpg scan_box=283,1430,626,1518 size=700x180 on=G07
2026-12-01 11:23:46 UTC  CROP  P15 P15_c01.jpg scan_box=928,1425,1285,1530 size=700x206 on=G07
2026-12-01 11:23:46 UTC  CROP  P16 P16_c01.jpg scan_box=292,1548,794,1643 size=700x132 on=G07
2026-12-01 11:23:46 UTC  CROP  P17 P17_c01.jpg scan_box=910,1551,1131,1631 size=700x253 on=G07
2026-12-01 11:23:46 UTC  CROP  P18 P18_c01.jpg scan_box=288,1659,491,1713 size=700x186 on=G07
2026-12-01 11:24:00 UTC  CROP  P15 P15_c02.jpg scan_box=948,1428,1074,1501 size=700x406 on=G07
2026-12-01 11:24:01 UTC  CROP  P06 P06_c03.jpg scan_box=1157,554,1500,643 size=700x182 on=page.jpg
2026-12-01 11:24:42 UTC  READINGS  places=18 letters=33 seen_sha256=38e373bd2339780e0c37964fec73585e04f1aac8801a3159d910bcc341a37ff0
2026-12-01 11:25:09 UTC  CROP  P02 P02_c02.jpg scan_box=1197,185,1392,247 size=700x223 on=G02
2026-12-01 11:25:09 UTC  CROP  P06 P06_c04.jpg scan_box=1054,530,1293,617 size=700x255 on=G03
2026-12-01 11:25:09 UTC  CROP  P16 P16_c02.jpg scan_box=318,1572,574,1637 size=700x178 on=G07
2026-12-01 11:25:49 UTC  APPLY  places=18 changed=5 page_sha256=a64619c44e60ec30f2d0b77f9a15d1ae7e3f6442ab7a318c607c364f765ece51 answers_sha256=ebc0f62166f67abdaa5ad9913e9f8fc0a733c66714bbec75c2f6f00315c2284b unknown_commands=0
2026-12-01 11:25:57 UTC  CROP  P05 P05_c03.jpg scan_box=980,373,1213,457 size=700x252 on=G03
2026-12-01 11:26:16 UTC  APPLY  places=18 changed=5 page_sha256=934d7804fd9f94de4e6b8b62e0cc209afba5728bab0de126abdc2af3e6d92abe answers_sha256=4866992630af808ece287981b56b4ea228d196d137d39e9843ea4b8a1f79ffcc unknown_commands=0
2026-12-01 11:26:17 UTC  DONE  all conditions hold
2026-12-01 11:50:21 UTC  APPLY  places=18 changed=5 page_sha256=934d7804fd9f94de4e6b8b62e0cc209afba5728bab0de126abdc2af3e6d92abe answers_sha256=9b39407c422ebd61a3c53263032efadc4793a1cf220ebd4b7960aa4efe1c466d unknown_commands=0
2026-12-01 11:50:22 UTC  DONE  all conditions hold
2026-12-01 11:50:23 UTC  DONE  all conditions hold
```
