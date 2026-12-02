# How the run worked: Q126_05_126_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_05_126_029

Page: cote 126, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 6 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:55:12 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=21
2026-12-02 08:56:58 UTC  CROP  P01 P01_c01.jpg scan_box=621,39,1027,143 size=700x179
2026-12-02 08:56:58 UTC  CROP  P01 P01_c02.jpg scan_box=1434,45,1700,144 size=700x261
2026-12-02 08:56:58 UTC  CROP  P02 P02_c01.jpg scan_box=606,148,699,212 size=700x482
2026-12-02 08:56:58 UTC  CROP  P04 P04_c01.jpg scan_box=393,363,834,453 size=700x143
2026-12-02 08:56:58 UTC  CROP  P07 P07_c01.jpg scan_box=1282,586,1461,684 size=700x383
2026-12-02 08:56:58 UTC  CROP  P07 P07_c02.jpg scan_box=1453,570,1576,640 size=700x398
2026-12-02 08:56:59 UTC  CROP  P08 P08_c01.jpg scan_box=1550,954,1744,1049 size=700x343
2026-12-02 08:56:59 UTC  CROP  P09 P09_c01.jpg scan_box=731,1077,807,1133 size=700x516
2026-12-02 08:56:59 UTC  CROP  P12 P12_c01.jpg scan_box=1029,1560,1219,1645 size=700x313 on=G05
2026-12-02 08:56:59 UTC  CROP  P13 P13_c01.jpg scan_box=626,1662,872,1757 size=700x270
2026-12-02 08:56:59 UTC  CROP  P13 P13_c02.jpg scan_box=899,1655,1061,1756 size=700x436
2026-12-02 08:56:59 UTC  CROP  P14 P14_c01.jpg scan_box=627,1779,743,1839 size=700x362
2026-12-02 08:57:00 UTC  CROP  P15 P15_c01.jpg scan_box=1166,1775,1405,1842 size=700x196
2026-12-02 08:57:00 UTC  CROP  P16 P16_c01.jpg scan_box=1632,1723,1747,1843 size=671x700
2026-12-02 08:57:00 UTC  CROP  P19 P19_c01.jpg scan_box=629,1913,957,1996 size=700x177
2026-12-02 08:57:00 UTC  CROP  P19 P19_c02.jpg scan_box=1198,1914,1672,1998 size=700x124
2026-12-02 08:57:00 UTC  CROP  P20 P20_c01.jpg scan_box=558,2012,723,2082 size=700x297
2026-12-02 08:57:00 UTC  CROP  P21 P21_c01.jpg scan_box=370,2091,552,2166 size=700x288
2026-12-02 08:57:00 UTC  CROP  P22 P22_c01.jpg scan_box=270,1683,380,1774 size=700x579 on=G05
2026-12-02 08:58:36 UTC  READINGS  places=15 letters=30 seen_sha256=a5c7111f48b207ccf79cd19f08a53af850ae1a32e9ba796418a806c010116a91
2026-12-02 09:00:05 UTC  CROP  P01 P01_c03.jpg scan_box=1286,39,1419,135 size=700x505
2026-12-02 09:01:26 UTC  APPLY  places=15 changed=7 page_sha256=c0d613bec07185cd32c2187c9f2494c4a7f97b3a4774716826e9c5abda615936 answers_sha256=8469948ce9a3cfc5805554962f832046b077a5e1de32a3da6b248f820cc060ac unknown_commands=1
2026-12-02 09:01:26 UTC  DONE  all conditions hold
2026-12-02 09:03:19 UTC  APPLY  places=15 changed=8 page_sha256=ebbc6a9e1a73c6a756a54548ff95b3c493dcad58a5d6de03a0024e74966c34ef answers_sha256=1eba774403cde2a080c95a0f87b15eadb3a2ecbae4f4a20ae144751cf160750e unknown_commands=0
2026-12-02 09:03:19 UTC  DONE  all conditions hold
2026-12-02 09:12:25 UTC  APPLY  places=15 changed=8 page_sha256=ebbc6a9e1a73c6a756a54548ff95b3c493dcad58a5d6de03a0024e74966c34ef answers_sha256=1eba774403cde2a080c95a0f87b15eadb3a2ecbae4f4a20ae144751cf160750e unknown_commands=0
2026-12-02 09:12:25 UTC  DONE  all conditions hold
2026-12-02 09:16:49 UTC  DONE  all conditions hold
```
