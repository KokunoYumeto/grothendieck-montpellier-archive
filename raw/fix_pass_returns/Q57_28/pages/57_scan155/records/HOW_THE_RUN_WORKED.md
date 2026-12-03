# How the run worked: Q57_28_57_155

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_28_57_155

Page: cote 57, scan 155. Written by tools/done.py from out/progress.log, 2026-12-03 14:58:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:53:02 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=3
2026-12-03 14:54:31 UTC  CROP  P01 P01_c01.jpg scan_box=622,96,894,175 size=700x203
2026-12-03 14:54:31 UTC  CROP  P02 P02_c01.jpg scan_box=979,71,1180,157 size=700x300
2026-12-03 14:54:31 UTC  CROP  P02 P02_c02.jpg scan_box=1319,199,1713,360 size=700x286
2026-12-03 14:54:32 UTC  CROP  P03 P03_c01.jpg scan_box=992,337,1178,424 size=700x327 on=G02
2026-12-03 14:54:32 UTC  CROP  P03 P03_c02.jpg scan_box=1477,422,1667,505 size=700x306 on=G02
2026-12-03 14:54:32 UTC  CROP  P04 P04_c01.jpg scan_box=453,693,960,828 size=700x186 on=G03
2026-12-03 14:54:32 UTC  CROP  P04 P04_c02.jpg scan_box=981,678,1368,892 size=700x387 on=G03
2026-12-03 14:54:32 UTC  CROP  P05 P05_c01.jpg scan_box=830,827,902,916 size=566x700 on=G03
2026-12-03 14:54:33 UTC  CROP  P06 P06_c01.jpg scan_box=629,967,746,1108 size=581x700 on=G03
2026-12-03 14:54:33 UTC  CROP  P07 P07_c01.jpg scan_box=846,958,1348,1072 size=700x159 on=G03
2026-12-03 14:54:33 UTC  CROP  P08 P08_c01.jpg scan_box=1363,915,1463,1079 size=427x700 on=G03
2026-12-03 14:54:33 UTC  CROP  P09 P09_c01.jpg scan_box=1460,929,1706,1048 size=700x339 on=page.jpg
2026-12-03 14:54:33 UTC  CROP  P10 P10_c01.jpg scan_box=1468,1047,1717,1158 size=700x312 on=page.jpg
2026-12-03 14:54:33 UTC  CROP  P11 P11_c01.jpg scan_box=729,1127,1141,1210 size=700x141 on=G03
2026-12-03 14:54:34 UTC  CROP  P11 P11_c02.jpg scan_box=1058,1127,1436,1243 size=700x215 on=G03
2026-12-03 14:54:34 UTC  CROP  P13 P13_c01.jpg scan_box=878,1325,1459,1437 size=700x135 on=G03
2026-12-03 14:54:34 UTC  CROP  P14 P14_c01.jpg scan_box=343,1961,495,2055 size=700x433 on=G03
2026-12-03 14:54:34 UTC  CROP  P15 P15_c01.jpg scan_box=1103,1900,1197,2006 size=621x700 on=G03
2026-12-03 14:55:41 UTC  READINGS  places=14 letters=28 seen_sha256=8a13e0c1b0f0d873f475037b5918a1c338249169c7d913943cce2aa7b19a6694
2026-12-03 14:58:21 UTC  APPLY  places=14 changed=3 page_sha256=0628b147c97f2b5a0478849152badaca2b6c74674ce0ef2defa2b2d011694b20 answers_sha256=e45c9c8a54995b7763e61ecce864bdf478cdeb83d2bbe2c29f58c4ac9fc990d6 unknown_commands=0
2026-12-03 14:58:21 UTC  DONE  all conditions hold
```
