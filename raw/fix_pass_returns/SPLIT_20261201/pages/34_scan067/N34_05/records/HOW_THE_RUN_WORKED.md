# How the run worked: N34_05_34_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_05_34_067

Page: cote 34, scan 67. Written by tools/done.py from out/progress.log, 2026-12-01 18:11:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:56:03 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=12
2026-12-01 17:57:13 UTC  CROP  P04 P04_c01.jpg scan_box=398,558,977,622 size=700x77
2026-12-01 17:57:13 UTC  CROP  P04 P04_c02.jpg scan_box=957,559,1347,667 size=700x194
2026-12-01 17:57:13 UTC  CROP  P04 P04_c03.jpg scan_box=1333,550,1666,668 size=700x248
2026-12-01 17:57:14 UTC  CROP  P07 P07_c01.jpg scan_box=455,769,743,868 size=700x241
2026-12-01 17:57:14 UTC  CROP  P07 P07_c02.jpg scan_box=735,774,891,871 size=700x435
2026-12-01 17:57:14 UTC  CROP  P14 P14_c01.jpg scan_box=1455,1159,1661,1254 size=700x323
2026-12-01 17:57:14 UTC  CROP  P14 P14_c02.jpg scan_box=231,1248,789,1373 size=700x157
2026-12-01 17:57:15 UTC  CROP  P18 P18_c01.jpg scan_box=322,1375,661,1466 size=700x188
2026-12-01 17:57:15 UTC  CROP  P23 P23_c01.jpg scan_box=1096,1677,1284,1760 size=700x309
2026-12-01 17:57:15 UTC  CROP  P25 P25_c01.jpg scan_box=354,1935,482,2035 size=700x547
2026-12-01 17:57:15 UTC  CROP  P26 P26_c01.jpg scan_box=481,1947,593,2009 size=700x388
2026-12-01 17:57:16 UTC  CROP  P27 P27_c01.jpg scan_box=1316,1898,1596,1997 size=700x248
2026-12-01 17:57:16 UTC  CROP  P28 P28_c01.jpg scan_box=473,2007,606,2084 size=700x405
2026-12-01 17:58:47 UTC  READINGS  places=10 letters=19 seen_sha256=0ac6fae366358033aa43262de8e305b1ece78a3ad555cb3df98adb2471498744
2026-12-01 18:00:32 UTC  CROP  P04 P04_c04.jpg scan_box=1040,562,1210,672 size=700x453
2026-12-01 18:01:33 UTC  APPLY  places=10 changed=7 page_sha256=3bb16454890646faab76f9dd73ee03c5dfa537201b1bbad580df2ad3dcb55c6d answers_sha256=83ab1999aa30eafffe04d0904f10aaabc3991a30a00a117542a2b261726d9220 unknown_commands=0
2026-12-01 18:01:33 UTC  DONE  all conditions hold
2026-12-01 18:09:57 UTC  DONE  all conditions hold
2026-12-01 18:11:07 UTC  DONE  all conditions hold
```
