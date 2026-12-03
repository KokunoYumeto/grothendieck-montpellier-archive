# How the run worked: Q57_34_57_250

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_34_57_250

Page: cote 57, scan 250. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:11 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=14
2026-12-03 15:30:18 UTC  CROP  P01 P01_c01.jpg scan_box=819,120,951,201 size=700x430
2026-12-03 15:30:18 UTC  CROP  P02 P02_c01.jpg scan_box=239,184,561,247 size=700x137
2026-12-03 15:30:18 UTC  CROP  P03 P03_c01.jpg scan_box=272,428,546,516 size=700x225
2026-12-03 15:30:19 UTC  CROP  P04 P04_c01.jpg scan_box=594,590,801,701 size=700x375
2026-12-03 15:30:19 UTC  CROP  P05 P05_c01.jpg scan_box=874,675,1268,794 size=700x211
2026-12-03 15:30:19 UTC  CROP  P05 P05_c02.jpg scan_box=1260,674,1507,793 size=700x337
2026-12-03 15:30:20 UTC  CROP  P06 P06_c01.jpg scan_box=338,795,626,886 size=700x221
2026-12-03 15:30:20 UTC  CROP  P09 P09_c01.jpg scan_box=614,1101,894,1222 size=700x302
2026-12-03 15:30:20 UTC  CROP  P09 P09_c02.jpg scan_box=1209,1102,1527,1255 size=700x337 on=page.jpg
2026-12-03 15:30:21 UTC  CROP  P10 P10_c01.jpg scan_box=1231,1495,1371,1585 size=700x450
2026-12-03 15:30:21 UTC  CROP  P11 P11_c01.jpg scan_box=1375,1485,1566,1594 size=700x399
2026-12-03 15:30:21 UTC  CROP  P12 P12_c01.jpg scan_box=345,1599,490,1666 size=700x323
2026-12-03 15:30:21 UTC  CROP  P13 P13_c01.jpg scan_box=839,1572,1078,1677 size=700x308
2026-12-03 15:30:22 UTC  CROP  P14 P14_c01.jpg scan_box=595,1789,803,1892 size=700x347
2026-12-03 15:30:22 UTC  CROP  P14 P14_c02.jpg scan_box=1048,1795,1354,1890 size=700x217
2026-12-03 15:31:43 UTC  READINGS  places=12 letters=24 seen_sha256=c774110196b07ed9603f076e14d7c1b8fa328c7c92df836046f0b97573e27bc7
2026-12-03 15:32:03 UTC  CROP  P04 P04_c02.jpg scan_box=990,306,1121,440 size=684x700 on=page.jpg
2026-12-03 15:34:35 UTC  APPLY  places=12 changed=7 page_sha256=289e2d595bbcce5b18720b57fa6a117f7bdfe0a7cd8d888d324bf2debcb8d053 answers_sha256=04610cc8bdbd64f83eab28e49bec5ac39a7345e5caf8f9cb28e7130fa04aea57 unknown_commands=0
2026-12-03 15:34:35 UTC  DONE  all conditions hold
```
