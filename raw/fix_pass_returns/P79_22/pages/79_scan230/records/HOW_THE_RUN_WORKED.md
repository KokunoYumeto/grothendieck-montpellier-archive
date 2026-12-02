# How the run worked: P79_22_79_230

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_22_79_230

Page: cote 79, scan 230. Written by tools/done.py from out/progress.log, 2026-12-02 08:19:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: P07 (none (G03 x0.94)).

## The log

```
2026-12-02 08:12:19 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=23
2026-12-02 08:14:01 UTC  CROP  P01 P01_c01.jpg scan_box=290,146,628,226 size=700x166
2026-12-02 08:14:02 UTC  CROP  P02 P02_c01.jpg scan_box=501,203,847,272 size=700x140
2026-12-02 08:14:02 UTC  CROP  P02 P02_c02.jpg scan_box=357,433,616,541 size=700x292
2026-12-02 08:14:02 UTC  CROP  P02 P02_c03.jpg scan_box=922,434,1381,611 size=700x270
2026-12-02 08:14:02 UTC  CROP  P03 P03_c01.jpg scan_box=729,780,1045,857 size=700x171
2026-12-02 08:14:02 UTC  CROP  P03 P03_c02.jpg scan_box=1171,692,1633,959 size=700x405
2026-12-02 08:14:02 UTC  CROP  P05 P05_c01.jpg scan_box=846,876,1207,973 size=700x188
2026-12-02 08:14:03 UTC  CROP  P06 P06_c01.jpg scan_box=293,1079,528,1139 size=700x179
2026-12-02 08:14:03 UTC  CROP  P08 P08_c01.jpg scan_box=313,1120,520,1176 size=700x189
2026-12-02 08:14:03 UTC  CROP  P10 P10_c01.jpg scan_box=302,1254,590,1316 size=700x151
2026-12-02 08:14:03 UTC  CROP  P11 P11_c01.jpg scan_box=1294,1196,1460,1254 size=700x245
2026-12-02 08:14:03 UTC  CROP  P12 P12_c01.jpg scan_box=690,1357,1126,1453 size=700x154
2026-12-02 08:14:03 UTC  CROP  P13 P13_c01.jpg scan_box=417,1464,1082,1594 size=700x137
2026-12-02 08:14:04 UTC  CROP  P13 P13_c02.jpg scan_box=1245,1454,1669,1639 size=700x305
2026-12-02 08:14:04 UTC  CROP  P13 P13_c03.jpg scan_box=1131,1634,1672,1755 size=700x157
2026-12-02 08:14:04 UTC  CROP  P13 P13_c04.jpg scan_box=8,1729,516,1938 size=700x288
2026-12-02 08:14:04 UTC  CROP  P13 P13_c05.jpg scan_box=501,1633,1134,1819 size=700x206
2026-12-02 08:14:04 UTC  CROP  P18 P18_c01.jpg scan_box=1424,1940,1637,2027 size=700x286
2026-12-02 08:14:04 UTC  CROP  P19 P19_c01.jpg scan_box=297,2005,464,2088 size=700x348
2026-12-02 08:14:05 UTC  CROP  P22 P22_c01.jpg scan_box=543,2040,1055,2118 size=700x107
2026-12-02 08:14:05 UTC  CROP  P23 P23_c01.jpg scan_box=1024,2028,1426,2112 size=700x146
2026-12-02 08:15:45 UTC  READINGS  places=16 letters=31 seen_sha256=eeda91d64b8bcfc0ed5d258efa583431f7481fa1eb0c53e52cca46629caa948f
2026-12-02 08:19:05 UTC  APPLY  places=16 changed=6 page_sha256=dee1dd6bc6b9acd9670f25b74fb816c9f3e2b34d0ab2882222ecb7c17f5965be answers_sha256=ff440113a3c227c9f8fc2f6a254a5102807cc62d618b75435162cee9b9060b83 unknown_commands=0
2026-12-02 08:19:05 UTC  DONE  all conditions hold
```
