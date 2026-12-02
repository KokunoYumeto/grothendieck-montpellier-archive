# How the run worked: Q161x6_03_161-6_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_03_161-6_018

Page: cote 161-6, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:31:14 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=9
2026-12-02 09:32:28 UTC  CROP  P01 P01_c01.jpg scan_box=81,777,170,1074 size=210x700 on=page.jpg
2026-12-02 09:32:28 UTC  CROP  P01 P01_c02.jpg scan_box=81,486,184,789 size=238x700 on=page.jpg
2026-12-02 09:32:28 UTC  CROP  P02 P02_c01.jpg scan_box=156,727,341,1088 size=359x700 on=page.jpg
2026-12-02 09:32:28 UTC  CROP  P03 P03_c01.jpg scan_box=181,517,469,722 size=700x498 on=page.jpg
2026-12-02 09:32:28 UTC  CROP  P04 P04_c01.jpg scan_box=178,139,272,281 size=463x700 on=G01
2026-12-02 09:32:28 UTC  CROP  P05 P05_c01.jpg scan_box=274,284,346,355 size=700x690 on=G01
2026-12-02 09:32:29 UTC  CROP  P07 P07_c01.jpg scan_box=707,355,833,752 size=222x700 on=page.jpg
2026-12-02 09:32:29 UTC  CROP  P10 P10_c01.jpg scan_box=1101,458,1213,945 size=161x700 on=page.jpg
2026-12-02 09:32:29 UTC  CROP  P10 P10_c02.jpg scan_box=1101,36,1238,517 size=199x700 on=page.jpg
2026-12-02 09:32:29 UTC  CROP  P10 P10_c03.jpg scan_box=1249,545,1327,1035 size=111x700 on=page.jpg
2026-12-02 09:32:30 UTC  CROP  P11 P11_c01.jpg scan_box=1394,486,1520,1060 size=154x700 on=page.jpg
2026-12-02 09:32:30 UTC  CROP  P11 P11_c02.jpg scan_box=1383,30,1517,512 size=195x700 on=page.jpg
2026-12-02 09:32:30 UTC  CROP  P12 P12_c01.jpg scan_box=1523,587,1621,993 size=169x700 on=page.jpg
2026-12-02 09:32:30 UTC  CROP  P14 P14_c01.jpg scan_box=901,46,1109,244 size=700x666 on=G01
2026-12-02 09:33:05 UTC  CROP  P12 P12_c02.jpg scan_box=1396,200,1524,345 size=618x700 on=G01
2026-12-02 09:33:05 UTC  CROP  P13 P13_c01.jpg scan_box=273,116,379,272 size=476x700 on=G01
2026-12-02 09:33:29 UTC  READINGS  places=10 letters=19 seen_sha256=8b31ba84ed3b77284852e20f198d2a8adce58369113df96f851cfc01056f1b05
2026-12-02 09:34:52 UTC  APPLY  places=10 changed=7 page_sha256=c2ad0bfdefc089359a0b3f4a2793b166f3d06c69d8080a59af899f5235892f68 answers_sha256=3ca3861ea7f199ab2fdd592dcce0fa8caa8633f2aa6ada636b19b29700663b3b unknown_commands=0
2026-12-02 09:34:52 UTC  DONE  all conditions hold
2026-12-02 09:47:27 UTC  APPLY  places=10 changed=7 page_sha256=c2ad0bfdefc089359a0b3f4a2793b166f3d06c69d8080a59af899f5235892f68 answers_sha256=b578217935be53b9e57a6a4705e5eef8c3e28a6ed2bacf68d619983aeb1972a2 unknown_commands=0
2026-12-02 09:47:27 UTC  DONE  all conditions hold
2026-12-02 09:48:37 UTC  DONE  all conditions hold
```
