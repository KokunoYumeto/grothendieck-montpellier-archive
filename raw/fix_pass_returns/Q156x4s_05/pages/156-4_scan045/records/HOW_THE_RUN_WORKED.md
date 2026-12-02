# How the run worked: Q156x4s_05_156-4_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_05_156-4_045

Page: cote 156-4, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 15:51:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:46:16 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=18
2026-12-02 15:47:36 UTC  CROP  P01 P01_c01.jpg scan_box=690,112,787,193 size=700x585
2026-12-02 15:47:36 UTC  CROP  P02 P02_c01.jpg scan_box=1357,116,1657,207 size=700x212
2026-12-02 15:47:36 UTC  CROP  P03 P03_c01.jpg scan_box=1265,198,1572,287 size=700x203
2026-12-02 15:47:36 UTC  CROP  P04 P04_c01.jpg scan_box=236,533,732,677 size=700x203
2026-12-02 15:47:36 UTC  CROP  P06 P06_c01.jpg scan_box=1190,530,1618,639 size=700x178
2026-12-02 15:47:37 UTC  CROP  P08 P08_c01.jpg scan_box=248,963,784,1084 size=700x158
2026-12-02 15:47:37 UTC  CROP  P09 P09_c01.jpg scan_box=385,1286,509,1334 size=700x271
2026-12-02 15:47:37 UTC  CROP  P10 P10_c01.jpg scan_box=864,1246,1071,1336 size=700x304
2026-12-02 15:47:37 UTC  CROP  P11 P11_c01.jpg scan_box=1118,1243,1241,1295 size=700x296
2026-12-02 15:47:37 UTC  CROP  P12 P12_c01.jpg scan_box=831,1305,961,1438 size=684x700
2026-12-02 15:47:37 UTC  CROP  P13 P13_c01.jpg scan_box=1060,1656,1322,1744 size=700x235
2026-12-02 15:47:38 UTC  CROP  P14 P14_c01.jpg scan_box=962,1722,1099,1837 size=700x588
2026-12-02 15:47:38 UTC  CROP  P15 P15_c01.jpg scan_box=151,1891,331,2010 size=700x463
2026-12-02 15:47:38 UTC  CROP  P16 P16_c01.jpg scan_box=1192,1850,1382,1936 size=700x317
2026-12-02 15:47:38 UTC  CROP  P17 P17_c01.jpg scan_box=714,1993,937,2068 size=700x235
2026-12-02 15:47:38 UTC  CROP  P18 P18_c01.jpg scan_box=1375,2216,1662,2312 size=700x234
2026-12-02 15:47:38 UTC  CROP  X01 X01_c01.jpg scan_box=727,2155,1271,2269 size=700x147 on=G04
2026-12-02 15:48:31 UTC  CROP  X02 X02_c01.jpg scan_box=231,1642,717,1752 size=700x158 on=G04
2026-12-02 15:49:05 UTC  READINGS  places=16 letters=26 seen_sha256=efe4fbe7f0e66e3c1ee982ff7fcea781d2e9b01556a1e272ff5ff493f7e550e4
2026-12-02 15:51:28 UTC  APPLY  places=16 changed=9 page_sha256=8bbebe953b8112919a9c08b4ee4d6caca32fb07b7c1a6b472ec4551a3cfacef0 answers_sha256=68647610c9300d2a4e12116d9db1f8bf7f93e9aa7b2dbdde3c712bd9b4533b32 unknown_commands=0
2026-12-02 15:51:28 UTC  DONE  all conditions hold
```
