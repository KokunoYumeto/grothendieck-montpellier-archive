# How the run worked: Q156x9_27_156-9_139

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_27_156-9_139

Page: cote 156-9, scan 139. Written by tools/done.py from out/progress.log, 2026-12-03 15:37:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 6 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:11:11 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=21
2026-12-03 15:12:55 UTC  CROP  P01 P01_c01.jpg scan_box=968,80,1314,161 size=700x164
2026-12-03 15:12:55 UTC  CROP  P02 P02_c01.jpg scan_box=230,248,376,381 size=700x638
2026-12-03 15:12:56 UTC  CROP  P03 P03_c01.jpg scan_box=985,283,1180,369 size=700x309
2026-12-03 15:12:56 UTC  CROP  P04 P04_c01.jpg scan_box=483,635,781,697 size=700x146 on=G02
2026-12-03 15:12:56 UTC  CROP  P04 P04_c02.jpg scan_box=785,612,1098,700 size=700x197 on=G02
2026-12-03 15:12:57 UTC  CROP  P05 P05_c01.jpg scan_box=382,700,494,778 size=700x488
2026-12-03 15:12:57 UTC  CROP  P06 P06_c01.jpg scan_box=906,674,1048,756 size=700x404
2026-12-03 15:12:57 UTC  CROP  P07 P07_c01.jpg scan_box=641,778,778,855 size=700x393
2026-12-03 15:12:58 UTC  CROP  P08 P08_c01.jpg scan_box=939,766,1034,817 size=700x376
2026-12-03 15:12:58 UTC  CROP  P09 P09_c01.jpg scan_box=226,880,450,990 size=700x344
2026-12-03 15:12:58 UTC  CROP  P10 P10_c01.jpg scan_box=519,881,639,990 size=700x636
2026-12-03 15:12:58 UTC  CROP  P12 P12_c01.jpg scan_box=243,1206,482,1298 size=700x269
2026-12-03 15:12:59 UTC  CROP  P14 P14_c01.jpg scan_box=1382,1228,1592,1320 size=700x307
2026-12-03 15:12:59 UTC  CROP  P16 P16_c01.jpg scan_box=1040,1316,1639,1470 size=700x180
2026-12-03 15:12:59 UTC  CROP  P17 P17_c01.jpg scan_box=742,1482,1119,1605 size=700x228
2026-12-03 15:12:59 UTC  CROP  P18 P18_c01.jpg scan_box=872,1574,1661,1684 size=700x98
2026-12-03 15:13:00 UTC  CROP  P19 P19_c01.jpg scan_box=261,1738,454,1840 size=700x370
2026-12-03 15:13:00 UTC  CROP  P20 P20_c01.jpg scan_box=1170,2005,1662,2152 size=700x209
2026-12-03 15:13:00 UTC  CROP  P21 P21_c01.jpg scan_box=1280,2185,1662,2319 size=700x246
2026-12-03 15:13:01 UTC  CROP  P22 P22_c01.jpg scan_box=7,1348,459,1919 size=554x700 on=page.jpg
2026-12-03 15:13:01 UTC  CROP  P23 P23_c01.jpg scan_box=7,1787,443,2294 size=602x700 on=page.jpg
2026-12-03 15:15:10 UTC  READINGS  places=23 letters=43 seen_sha256=6f5a7f6278d16f14b4ff2a6e4e84d1fc903bfb60f86af3963e370db45bb76c2a
2026-12-03 15:17:27 UTC  CROP  X01 X01_c01.jpg scan_box=1219,75,1332,164 size=700x551 on=G01
2026-12-03 15:17:27 UTC  CROP  P23 P23_c02.jpg scan_box=175,1803,451,2107 size=636x700 on=page.jpg
2026-12-03 15:19:44 UTC  APPLY  places=23 changed=15 page_sha256=b43aa2860630566d8b6c4fbe6d7be855b19282f04283e0ce33a4f4217869c24a answers_sha256=73245ff1336853eb55bc5f18e5f91dbb4c6366c6e6216d98591085c98940201c unknown_commands=0
2026-12-03 15:19:45 UTC  DONE  all conditions hold
2026-12-03 15:25:58 UTC  DONE  all conditions hold
2026-12-03 15:37:55 UTC  DONE  all conditions hold
```
