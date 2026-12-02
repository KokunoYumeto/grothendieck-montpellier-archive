# How the run worked: Q98_01_98_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_01_98_007

Page: cote 98, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 10:11:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:38:05 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=9
2026-12-02 09:39:34 UTC  CROP  P01 P01_c01.jpg scan_box=198,100,307,200 size=700x642
2026-12-02 09:39:34 UTC  CROP  P02 P02_c01.jpg scan_box=886,78,1103,171 size=700x300
2026-12-02 09:39:34 UTC  CROP  P02 P02_c02.jpg scan_box=950,261,1298,426 size=700x332
2026-12-02 09:39:34 UTC  CROP  P03 P03_c01.jpg scan_box=1327,107,1641,206 size=700x221
2026-12-02 09:39:34 UTC  CROP  P03 P03_c02.jpg scan_box=1329,198,1644,335 size=700x304
2026-12-02 09:39:35 UTC  CROP  P04 P04_c01.jpg scan_box=1315,379,1610,538 size=700x377
2026-12-02 09:39:35 UTC  CROP  P05 P05_c01.jpg scan_box=962,583,1188,690 size=700x331 on=G03
2026-12-02 09:39:35 UTC  CROP  P05 P05_c02.jpg scan_box=474,698,933,938 size=700x366 on=G03
2026-12-02 09:39:35 UTC  CROP  P05 P05_c03.jpg scan_box=996,782,1224,916 size=700x411 on=G03
2026-12-02 09:39:35 UTC  CROP  P06 P06_c01.jpg scan_box=128,1106,427,1464 size=585x700 on=G04
2026-12-02 09:39:35 UTC  CROP  P07 P07_c01.jpg scan_box=774,1109,1031,1299 size=700x518 on=G04
2026-12-02 09:39:36 UTC  CROP  P07 P07_c02.jpg scan_box=757,1302,1047,1538 size=700x570 on=G04
2026-12-02 09:39:36 UTC  CROP  P08 P08_c01.jpg scan_box=380,1520,580,1612 size=700x322 on=G04
2026-12-02 09:39:36 UTC  CROP  P09 P09_c01.jpg scan_box=637,1523,961,1793 size=700x583
2026-12-02 09:40:38 UTC  CROP  P07 P07_c03.jpg scan_box=1044,1127,1458,1289 size=700x274 on=G04
2026-12-02 09:40:39 UTC  CROP  P10 P10_c01.jpg scan_box=1138,1548,1493,1619 size=700x140 on=G04
2026-12-02 09:40:39 UTC  CROP  P11 P11_c01.jpg scan_box=293,1765,576,1855 size=700x223 on=G04
2026-12-02 09:40:39 UTC  CROP  P12 P12_c01.jpg scan_box=397,1097,631,1216 size=700x356 on=G04
2026-12-02 09:40:39 UTC  CROP  P09 P09_c02.jpg scan_box=658,1534,779,1618 size=700x486
2026-12-02 09:41:35 UTC  READINGS  places=12 letters=21 seen_sha256=06bffc5a8b87046dc2d60150fd1901ed826384040bd83e74ad9e19d9d9786875
2026-12-02 09:47:29 UTC  APPLY  places=12 changed=12 page_sha256=271764c12e055c18684208f7d403e753873d8219f5fe67bfca1bf18c121435c4 answers_sha256=eaf5d0f99487ffedc7256fbbba54a5796e49b52bd913d82b86967d5361f41f5a unknown_commands=0
2026-12-02 09:47:29 UTC  DONE  all conditions hold
2026-12-02 10:09:31 UTC  APPLY  places=12 changed=12 page_sha256=eab6fd79e4a5427efb99c318434d401bc7eb63be9f48196e0aac40d4d64745d7 answers_sha256=5b6e6d21f15f69832664da0515921fa8afd2b308565da654b0abbd3f8d7333d2 unknown_commands=0
2026-12-02 10:09:31 UTC  DONE  all conditions hold
2026-12-02 10:11:20 UTC  DONE  all conditions hold
```
