# How the run worked: Q58_03_58_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_03_58_043

Page: cote 58, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:46:43 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=28
2026-12-02 11:47:29 UTC  CROP  P01 P01_c01.jpg scan_box=1443,111,1623,202 size=700x354
2026-12-02 11:47:29 UTC  CROP  P04 P04_c01.jpg scan_box=596,283,926,384 size=700x214
2026-12-02 11:47:30 UTC  CROP  P05 P05_c01.jpg scan_box=539,542,1199,627 size=700x90
2026-12-02 11:47:30 UTC  CROP  P08 P08_c01.jpg scan_box=1268,684,1481,760 size=700x250
2026-12-02 11:47:30 UTC  CROP  P11 P11_c01.jpg scan_box=567,1272,668,1358 size=700x596
2026-12-02 11:47:30 UTC  CROP  P12 P12_c01.jpg scan_box=661,1269,976,1358 size=700x198
2026-12-02 11:47:30 UTC  CROP  P14 P14_c01.jpg scan_box=1300,1361,1364,1424 size=700x689
2026-12-02 11:47:31 UTC  CROP  P15 P15_c01.jpg scan_box=424,1465,508,1548 size=700x692
2026-12-02 11:47:31 UTC  CROP  P16 P16_c01.jpg scan_box=747,1460,1117,1555 size=700x180
2026-12-02 11:47:31 UTC  CROP  P17 P17_c01.jpg scan_box=791,1542,1119,1643 size=700x216
2026-12-02 11:47:31 UTC  CROP  P17 P17_c02.jpg scan_box=1199,1524,1632,1625 size=700x163
2026-12-02 11:47:31 UTC  CROP  P18 P18_c01.jpg scan_box=674,1624,1146,1728 size=700x154
2026-12-02 11:47:32 UTC  CROP  P20 P20_c01.jpg scan_box=1423,1643,1671,1778 size=700x381
2026-12-02 11:47:32 UTC  CROP  P21 P21_c01.jpg scan_box=704,1830,782,1906 size=700x682
2026-12-02 11:47:32 UTC  CROP  P23 P23_c01.jpg scan_box=620,1919,705,1998 size=700x651
2026-12-02 11:47:32 UTC  CROP  P27 P27_c01.jpg scan_box=450,1998,826,2073 size=700x140
2026-12-02 11:47:32 UTC  CROP  P28 P28_c01.jpg scan_box=1531,1982,1638,2039 size=700x373
2026-12-02 11:47:33 UTC  CROP  P29 P29_c01.jpg scan_box=15,725,367,1329 size=408x700 on=page.jpg
2026-12-02 11:47:33 UTC  CROP  X01 X01_c01.jpg scan_box=1060,604,1316,667 size=700x172 on=G02
2026-12-02 11:49:22 UTC  READINGS  places=17 letters=30 seen_sha256=ab06fb16f7f8b8945a459b031193ecddbc6a0d19adf6371e64582983d2961aba
2026-12-02 11:51:10 UTC  CROP  P12 P12_c02.jpg scan_box=661,1212,1021,1304 size=700x179
2026-12-02 11:53:03 UTC  APPLY  places=17 changed=11 page_sha256=56366f3ca3a9dc11cf90ceb7d55c2d21dea0eec3fabed5fe971778390b7ba898 answers_sha256=b47b9a90821a21a197867cd9610fe783e4a6dfe871eeddc7ac1028ceccce1ff0 unknown_commands=0
2026-12-02 11:53:03 UTC  DONE  all conditions hold
2026-12-02 12:14:44 UTC  DONE  all conditions hold
```
