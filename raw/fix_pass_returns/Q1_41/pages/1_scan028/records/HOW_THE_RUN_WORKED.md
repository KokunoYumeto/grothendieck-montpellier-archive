# How the run worked: Q1_41_1_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_41_1_028

Page: cote 1, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 12 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| PLAIN | 4 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 20 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 11 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:48:29 UTC  PLACES  places=29 pictures=5 his=12 placed_by_map=38
2026-12-02 08:50:28 UTC  CROP  P02 P02_c01.jpg scan_box=1273,182,1392,258 size=700x447
2026-12-02 08:50:28 UTC  CROP  P04 P04_c01.jpg scan_box=1127,342,1302,416 size=700x296
2026-12-02 08:50:28 UTC  CROP  P06 P06_c01.jpg scan_box=977,407,1427,495 size=700x137
2026-12-02 08:50:28 UTC  CROP  P07 P07_c01.jpg scan_box=249,500,436,562 size=700x232
2026-12-02 08:50:28 UTC  CROP  P09 P09_c01.jpg scan_box=596,570,1110,651 size=700x110
2026-12-02 08:50:29 UTC  CROP  P11 P11_c01.jpg scan_box=1422,571,1555,647 size=700x400
2026-12-02 08:50:29 UTC  CROP  P12 P12_c01.jpg scan_box=657,636,1045,721 size=700x153
2026-12-02 08:50:29 UTC  CROP  P13 P13_c01.jpg scan_box=1141,640,1692,745 size=700x133
2026-12-02 08:50:29 UTC  CROP  P17 P17_c01.jpg scan_box=547,835,926,906 size=700x131
2026-12-02 08:50:29 UTC  CROP  P19 P19_c01.jpg scan_box=312,911,583,1021 size=700x284
2026-12-02 08:50:29 UTC  CROP  P19 P19_c02.jpg scan_box=635,910,963,1006 size=700x205
2026-12-02 08:50:29 UTC  CROP  P20 P20_c01.jpg scan_box=1517,915,1766,997 size=700x231
2026-12-02 08:50:30 UTC  CROP  P21 P21_c01.jpg scan_box=469,1128,744,1224 size=700x244
2026-12-02 08:50:30 UTC  CROP  P22 P22_c01.jpg scan_box=1078,1131,1659,1198 size=700x81
2026-12-02 08:50:30 UTC  CROP  P25 P25_c01.jpg scan_box=1076,1180,1677,1286 size=700x123
2026-12-02 08:50:30 UTC  CROP  P26 P26_c01.jpg scan_box=293,1581,486,1698 size=700x424
2026-12-02 08:50:30 UTC  CROP  P29 P29_c01.jpg scan_box=826,1673,1309,1771 size=700x142
2026-12-02 08:50:31 UTC  CROP  P30 P30_c01.jpg scan_box=1566,1668,1739,1746 size=700x316
2026-12-02 08:50:31 UTC  CROP  P31 P31_c01.jpg scan_box=826,1724,1124,1899 size=700x411
2026-12-02 08:50:31 UTC  CROP  P32 P32_c01.jpg scan_box=353,1886,855,2000 size=700x159
2026-12-02 08:50:31 UTC  CROP  P33 P33_c01.jpg scan_box=1163,2145,1471,2218 size=700x166
2026-12-02 08:50:31 UTC  CROP  P34 P34_c01.jpg scan_box=1160,2238,1615,2321 size=700x128
2026-12-02 08:50:32 UTC  CROP  P35 P35_c01.jpg scan_box=1038,2345,1273,2413 size=700x203
2026-12-02 08:50:32 UTC  CROP  P36 P36_c01.jpg scan_box=414,2433,596,2533 size=700x385
2026-12-02 08:50:32 UTC  CROP  P37 P37_c01.jpg scan_box=819,2436,1034,2510 size=700x241
2026-12-02 08:50:32 UTC  CROP  P38 P38_c01.jpg scan_box=1026,2411,1117,2482 size=700x546
2026-12-02 08:50:32 UTC  CROP  X01 X01_c01.jpg scan_box=551,69,685,146 size=700x402 on=G01
2026-12-02 08:51:58 UTC  READINGS  places=29 letters=58 seen_sha256=ffd6ab4b6562690b9a7249192bc49d19c7b161d518fe58df08b5abba41be40d6
2026-12-02 08:54:01 UTC  CROP  P11 P11_c02.jpg scan_box=1289,583,1451,660 size=700x333
2026-12-02 08:54:02 UTC  CROP  X02 X02_c01.jpg scan_box=1322,2339,1453,2414 size=700x401 on=G05
2026-12-02 08:56:46 UTC  APPLY  places=29 changed=15 page_sha256=63fd2b437b8943d28d3e77f899be08709c66faf61c21dc65b709c173ada7d388 answers_sha256=5a7d9b7511009ce57d01902577dc020284912edb2b341648816a4c9a652096fb unknown_commands=0
2026-12-02 08:56:46 UTC  DONE  all conditions hold
2026-12-02 09:32:08 UTC  DONE  all conditions hold
```
