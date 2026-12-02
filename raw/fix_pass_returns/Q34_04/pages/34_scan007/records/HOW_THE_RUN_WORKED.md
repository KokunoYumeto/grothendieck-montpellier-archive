# How the run worked: Q34_04_34_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_04_34_007

Page: cote 34, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:47:24 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=26
2026-12-02 11:48:29 UTC  CROP  P01 P01_c01.jpg scan_box=361,116,596,203 size=700x259
2026-12-02 11:48:29 UTC  CROP  P01 P01_c02.jpg scan_box=723,108,991,193 size=700x222
2026-12-02 11:48:29 UTC  CROP  P01 P01_c03.jpg scan_box=1110,114,1525,213 size=700x167 on=page.jpg
2026-12-02 11:48:30 UTC  CROP  P04 P04_c01.jpg scan_box=694,380,1226,506 size=700x166
2026-12-02 11:48:30 UTC  CROP  P05 P05_c01.jpg scan_box=1488,486,1647,572 size=700x379
2026-12-02 11:48:30 UTC  CROP  P06 P06_c01.jpg scan_box=474,590,527,657 size=554x700
2026-12-02 11:48:30 UTC  CROP  P07 P07_c01.jpg scan_box=600,588,653,654 size=562x700
2026-12-02 11:48:30 UTC  CROP  P10 P10_c01.jpg scan_box=647,735,913,854 size=700x313
2026-12-02 11:48:30 UTC  CROP  P10 P10_c02.jpg scan_box=1017,730,1325,839 size=700x248
2026-12-02 11:48:31 UTC  CROP  P13 P13_c01.jpg scan_box=1051,1103,1252,1166 size=700x219
2026-12-02 11:48:31 UTC  CROP  P15 P15_c01.jpg scan_box=1191,1108,1613,1220 size=700x186
2026-12-02 11:48:31 UTC  CROP  P17 P17_c01.jpg scan_box=1273,1217,1651,1305 size=700x163
2026-12-02 11:48:31 UTC  CROP  P21 P21_c01.jpg scan_box=763,1578,1250,1646 size=700x98
2026-12-02 11:48:31 UTC  CROP  P22 P22_c01.jpg scan_box=475,1656,690,1770 size=700x371
2026-12-02 11:48:31 UTC  CROP  P23 P23_c01.jpg scan_box=684,1638,800,1732 size=700x567
2026-12-02 11:48:32 UTC  CROP  P26 P26_c01.jpg scan_box=1449,1729,1619,1790 size=700x251
2026-12-02 11:48:32 UTC  CROP  P27 P27_c01.jpg scan_box=243,1294,1009,1372 size=700x71 on=G04
2026-12-02 11:49:30 UTC  CROP  P17 P17_c02.jpg scan_box=80,1349,518,1467 size=700x189
2026-12-02 11:49:51 UTC  READINGS  places=15 letters=28 seen_sha256=bac0a180d8bf2e4d55557fa32dcd42ceacb8bed0911496641a596624f3544952
2026-12-02 11:52:47 UTC  APPLY  places=15 changed=9 page_sha256=acc00e05ae17b2ee555f1d227e32ac1a8a432a4e36f9850974f5c59b4999b8ff answers_sha256=7cbf5b6695565fdb57e71c0c2439001c2e56c38d24d0c9c300a37c3cf41ba4cb unknown_commands=0
2026-12-02 11:52:47 UTC  DONE  all conditions hold
2026-12-02 12:06:54 UTC  DONE  all conditions hold
```
