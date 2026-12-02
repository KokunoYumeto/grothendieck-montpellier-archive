# How the run worked: Q116_01_116_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q116_01_116_007

Page: cote 116, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:44 UTC.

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
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:42:25 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=18
2026-12-02 12:43:58 UTC  CROP  P02 P02_c01.jpg scan_box=585,303,902,433 size=700x287
2026-12-02 12:43:58 UTC  CROP  P02 P02_c02.jpg scan_box=1002,310,1551,444 size=700x171
2026-12-02 12:43:59 UTC  CROP  P03 P03_c01.jpg scan_box=985,247,1110,442 size=449x700
2026-12-02 12:43:59 UTC  CROP  P05 P05_c01.jpg scan_box=1144,527,1441,599 size=700x170
2026-12-02 12:43:59 UTC  CROP  P06 P06_c01.jpg scan_box=402,629,696,702 size=700x174
2026-12-02 12:43:59 UTC  CROP  P07 P07_c01.jpg scan_box=1152,574,1546,706 size=700x235
2026-12-02 12:43:59 UTC  CROP  P09 P09_c01.jpg scan_box=533,872,1123,987 size=700x136
2026-12-02 12:44:00 UTC  CROP  P10 P10_c01.jpg scan_box=648,1253,818,1447 size=613x700
2026-12-02 12:44:00 UTC  CROP  P11 P11_c01.jpg scan_box=658,1264,1030,1406 size=700x267
2026-12-02 12:44:00 UTC  CROP  P12 P12_c01.jpg scan_box=265,1443,436,1570 size=700x520
2026-12-02 12:44:00 UTC  CROP  P13 P13_c01.jpg scan_box=702,1331,1420,1421 size=700x88
2026-12-02 12:44:00 UTC  CROP  P14 P14_c01.jpg scan_box=1366,1520,1618,1617 size=700x269
2026-12-02 12:44:01 UTC  CROP  P17 P17_c01.jpg scan_box=1189,2037,1399,2158 size=700x403
2026-12-02 12:44:01 UTC  CROP  P18 P18_c01.jpg scan_box=1316,2102,1465,2173 size=700x334
2026-12-02 12:44:01 UTC  CROP  X01 X01_c01.jpg scan_box=1059,2215,1246,2271 size=700x210 on=G06
2026-12-02 12:44:01 UTC  CROP  P08 P08_c01.jpg scan_box=537,692,701,799 size=700x457 on=G03
2026-12-02 12:44:55 UTC  CROP  P13 P13_c02.jpg scan_box=1139,1317,1385,1422 size=700x299
2026-12-02 12:44:55 UTC  CROP  P04 P04_c01.jpg scan_box=1427,455,1573,543 size=700x422
2026-12-02 12:45:38 UTC  READINGS  places=14 letters=27 seen_sha256=62f7b5c2d80811ea98108cdff5b95954d5776bc5bd4bdf27649a1e6aac862fd5
2026-12-02 12:49:56 UTC  APPLY  places=14 changed=5 page_sha256=567f6ce8d7d3e6549278ce6fdcaa089cfe214f82dc6352c729ff56385ee27569 answers_sha256=a2deb72035b369ff03c4258774f6b999adb2ea356878da4c3df549e89cc95a86 unknown_commands=0
2026-12-02 12:49:56 UTC  DONE  all conditions hold
2026-12-02 13:01:44 UTC  DONE  all conditions hold
```
