# How the run worked: Q156x4s_05_156-4_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_05_156-4_048

Page: cote 156-4, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 16:35:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:26:24 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=17
2026-12-02 16:27:43 UTC  CROP  P03 P03_c01.jpg scan_box=800,297,1071,410 size=700x292
2026-12-02 16:27:43 UTC  CROP  P07 P07_c01.jpg scan_box=619,833,1160,952 size=700x154
2026-12-02 16:27:43 UTC  CROP  P11 P11_c01.jpg scan_box=428,1216,679,1295 size=700x220
2026-12-02 16:27:43 UTC  CROP  P16 P16_c01.jpg scan_box=1271,1842,1676,1976 size=700x232
2026-12-02 16:27:43 UTC  CROP  P17 P17_c01.jpg scan_box=739,2252,1032,2332 size=700x191
2026-12-02 16:27:44 UTC  CROP  P18 P18_c01.jpg scan_box=199,948,248,1317 size=93x700 on=M01
2026-12-02 16:27:44 UTC  CROP  P21 P21_c01.jpg scan_box=20,1028,426,1350 size=700x555 on=M01
2026-12-02 16:27:44 UTC  CROP  P22 P22_c01.jpg scan_box=21,1290,457,1535 size=700x393 on=M01
2026-12-02 16:27:44 UTC  CROP  P24 P24_c01.jpg scan_box=1198,1214,1677,1359 size=700x212 on=G03
2026-12-02 16:27:44 UTC  CROP  P26 P26_c01.jpg scan_box=102,1628,240,1713 size=700x431 on=M01
2026-12-02 16:27:44 UTC  CROP  P27 P27_c01.jpg scan_box=28,2013,225,2287 size=503x700
2026-12-02 16:27:44 UTC  CROP  X01 X01_c01.jpg scan_box=32,359,233,592 size=604x700 on=G01
2026-12-02 16:28:58 UTC  READINGS  places=11 letters=13 seen_sha256=5eeac8b94e975aeedc26734e78eb5ac97aeb2d44fe8931a834e8973a625143d9
2026-12-02 16:30:32 UTC  CROP  P24 P24_c02.jpg scan_box=1441,1284,1582,1331 size=700x233 on=G03
2026-12-02 16:31:49 UTC  APPLY  places=11 changed=7 page_sha256=ffbfa48922b807a2b8cea9d0aae44461f4324a12b125fc87c43bd2c0cd9cf30d answers_sha256=aafc8f48a8a78c88fee28b27840244b91565d1f289d4a091a4b6d6c55388f06c unknown_commands=0
2026-12-02 16:31:49 UTC  DONE  all conditions hold
2026-12-02 16:34:47 UTC  APPLY  places=11 changed=7 page_sha256=ffbfa48922b807a2b8cea9d0aae44461f4324a12b125fc87c43bd2c0cd9cf30d answers_sha256=6a163b7837b1358f7bd2042683dc40bc955db8b2951ea5fa487b0c794bd074cb unknown_commands=0
2026-12-02 16:35:36 UTC  DONE  all conditions hold
```
