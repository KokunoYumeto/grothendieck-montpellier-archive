# How the run worked: Q76_10_76_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_10_76_057

Page: cote 76, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:18:40 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=23
2026-12-02 09:19:41 UTC  CROP  P02 P02_c01.jpg scan_box=988,61,1222,149 size=700x263
2026-12-02 09:19:41 UTC  CROP  P04 P04_c01.jpg scan_box=902,229,1252,304 size=700x150
2026-12-02 09:19:41 UTC  CROP  P04 P04_c02.jpg scan_box=1262,215,1556,302 size=700x207
2026-12-02 09:19:42 UTC  CROP  P06 P06_c01.jpg scan_box=1197,309,1660,444 size=700x204
2026-12-02 09:19:42 UTC  CROP  P07 P07_c01.jpg scan_box=465,378,688,458 size=700x251
2026-12-02 09:19:42 UTC  CROP  P08 P08_c01.jpg scan_box=371,458,831,553 size=700x145
2026-12-02 09:19:42 UTC  CROP  P09 P09_c01.jpg scan_box=465,570,608,714 size=695x700
2026-12-02 09:19:42 UTC  CROP  P09 P09_c02.jpg scan_box=714,633,1041,704 size=700x152
2026-12-02 09:19:42 UTC  CROP  P11 P11_c01.jpg scan_box=1401,974,1632,1073 size=700x300
2026-12-02 09:19:42 UTC  CROP  P13 P13_c01.jpg scan_box=703,1087,934,1162 size=700x227
2026-12-02 09:19:43 UTC  CROP  P14 P14_c01.jpg scan_box=803,1178,1125,1270 size=700x200
2026-12-02 09:19:43 UTC  CROP  P15 P15_c01.jpg scan_box=540,1379,961,1477 size=700x163
2026-12-02 09:19:43 UTC  CROP  P16 P16_c01.jpg scan_box=969,1496,1101,1589 size=700x493
2026-12-02 09:19:43 UTC  CROP  P17 P17_c01.jpg scan_box=1424,1557,1629,1632 size=700x256 on=G04
2026-12-02 09:19:43 UTC  CROP  P19 P19_c01.jpg scan_box=578,1681,960,1755 size=700x136
2026-12-02 09:19:43 UTC  CROP  P19 P19_c02.jpg scan_box=941,1687,1368,1749 size=700x102
2026-12-02 09:19:44 UTC  CROP  P20 P20_c01.jpg scan_box=484,1806,580,1868 size=700x452
2026-12-02 09:19:44 UTC  CROP  P21 P21_c01.jpg scan_box=1167,1963,1305,2029 size=700x335
2026-12-02 09:19:44 UTC  CROP  P22 P22_c01.jpg scan_box=663,2042,1117,2145 size=700x159
2026-12-02 09:19:44 UTC  CROP  P22 P22_c02.jpg scan_box=1209,2033,1654,2127 size=700x148
2026-12-02 09:19:44 UTC  CROP  P22 P22_c03.jpg scan_box=1078,2135,1447,2305 size=700x322
2026-12-02 09:19:44 UTC  CROP  P01 P01_c01.jpg scan_box=635,54,872,173 size=700x351
2026-12-02 09:21:12 UTC  READINGS  places=17 letters=34 seen_sha256=48cf3f3c306c7ba815b481f24a6637dba165dc22dc3170539ee80f2aa65586a0
2026-12-02 09:23:37 UTC  APPLY  places=17 changed=6 page_sha256=b5bc486f268ef916cc9988fc74ec4c993b53fe601b55b37fba72fc884fb52006 answers_sha256=520debbd993fc2b53853af91aeaec4886f6fdead9ee21326e200ecd2cf885be2 unknown_commands=0
2026-12-02 09:23:38 UTC  DONE  all conditions hold
2026-12-02 09:53:43 UTC  DONE  all conditions hold
```
