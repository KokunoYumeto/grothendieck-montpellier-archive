# How the run worked: Q82_14_82_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_14_82_075

Page: cote 82, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:58:15 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=15
2026-12-02 12:59:30 UTC  CROP  P01 P01_c01.jpg scan_box=491,94,710,197 size=700x329
2026-12-02 12:59:30 UTC  CROP  P02 P02_c01.jpg scan_box=1369,139,1581,304 size=700x545
2026-12-02 12:59:30 UTC  CROP  P04 P04_c01.jpg scan_box=805,403,1095,513 size=700x266
2026-12-02 12:59:31 UTC  CROP  P05 P05_c01.jpg scan_box=647,490,971,620 size=700x281
2026-12-02 12:59:31 UTC  CROP  P06 P06_c01.jpg scan_box=1488,542,1684,691 size=700x532
2026-12-02 12:59:31 UTC  CROP  P07 P07_c01.jpg scan_box=1231,807,1344,946 size=569x700
2026-12-02 12:59:31 UTC  CROP  P08 P08_c01.jpg scan_box=511,1055,643,1168 size=700x599
2026-12-02 12:59:32 UTC  CROP  P08 P08_c02.jpg scan_box=1502,1022,1669,1143 size=700x507
2026-12-02 12:59:32 UTC  CROP  P10 P10_c01.jpg scan_box=1258,1382,1552,1491 size=700x260
2026-12-02 12:59:33 UTC  CROP  P11 P11_c01.jpg scan_box=377,1765,521,1875 size=700x535
2026-12-02 12:59:33 UTC  CROP  P14 P14_c01.jpg scan_box=394,2109,870,2250 size=700x207
2026-12-02 12:59:34 UTC  CROP  P14 P14_c02.jpg scan_box=875,2105,1378,2322 size=700x302
2026-12-02 12:59:34 UTC  CROP  P15 P15_c01.jpg scan_box=1402,2130,1571,2221 size=700x377
2026-12-02 12:59:35 UTC  CROP  P16 P16_c01.jpg scan_box=40,2143,439,2357 size=700x375 on=page.jpg
2026-12-02 13:01:25 UTC  READINGS  places=12 letters=24 seen_sha256=18ef30721de5e1361e8ccb1372b33855f4d738ccfa9635102186c01575e32113
2026-12-02 13:02:57 UTC  CROP  P02 P02_c02.jpg scan_box=1226,174,1355,264 size=700x488
2026-12-02 13:02:57 UTC  CROP  P10 P10_c02.jpg scan_box=1088,1376,1259,1485 size=700x446
2026-12-02 13:05:16 UTC  APPLY  places=12 changed=6 page_sha256=99dd955c3038f4d053aa8ac417817f182d8083554033b77dd4cd1aacaf279f02 answers_sha256=7edbfe18e3a61ff7b96da6a418bb2f76a604290cbf13ebe33637b47c3d27c338 unknown_commands=0
2026-12-02 13:05:16 UTC  DONE  all conditions hold
2026-12-02 13:18:54 UTC  DONE  all conditions hold
```
