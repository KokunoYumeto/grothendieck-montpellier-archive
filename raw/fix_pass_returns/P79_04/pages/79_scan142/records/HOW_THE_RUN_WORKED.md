# How the run worked: P79_04_79_142

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_04_79_142

Page: cote 79, scan 142. Written by tools/done.py from out/progress.log, 2026-12-02 08:35:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| changed, without a close-up | 1 |
| kept, on a close-up | 12 |

Changed without a close-up: X01 (none (G03 x0.95)).

## The log

```
2026-12-02 08:20:01 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=18
2026-12-02 08:21:15 UTC  CROP  P01 P01_c01.jpg scan_box=892,157,1121,239 size=700x251
2026-12-02 08:21:15 UTC  CROP  P02 P02_c01.jpg scan_box=867,350,973,433 size=700x548
2026-12-02 08:21:15 UTC  CROP  P02 P02_c02.jpg scan_box=1008,340,1117,426 size=700x552
2026-12-02 08:21:16 UTC  CROP  P03 P03_c01.jpg scan_box=283,611,537,698 size=700x240
2026-12-02 08:21:16 UTC  CROP  P04 P04_c01.jpg scan_box=722,631,852,739 size=700x582
2026-12-02 08:21:16 UTC  CROP  P05 P05_c01.jpg scan_box=1341,731,1434,816 size=700x640
2026-12-02 08:21:16 UTC  CROP  P06 P06_c01.jpg scan_box=1045,850,1237,962 size=700x408
2026-12-02 08:21:16 UTC  CROP  P07 P07_c01.jpg scan_box=282,1138,551,1237 size=700x258
2026-12-02 08:21:16 UTC  CROP  P09 P09_c01.jpg scan_box=281,1664,549,1756 size=700x240
2026-12-02 08:21:17 UTC  CROP  P12 P12_c01.jpg scan_box=951,1708,1091,1800 size=700x460
2026-12-02 08:21:17 UTC  CROP  P13 P13_c01.jpg scan_box=1113,1784,1355,1905 size=700x350
2026-12-02 08:21:17 UTC  CROP  P15 P15_c01.jpg scan_box=290,2106,394,2167 size=700x411
2026-12-02 08:21:17 UTC  CROP  P16 P16_c01.jpg scan_box=284,2164,509,2228 size=700x199
2026-12-02 08:21:17 UTC  CROP  P17 P17_c01.jpg scan_box=1437,2054,1576,2157 size=700x519
2026-12-02 08:21:18 UTC  CROP  P18 P18_c01.jpg scan_box=1470,2141,1646,2218 size=700x306
2026-12-02 08:22:45 UTC  READINGS  places=14 letters=28 seen_sha256=75f01dbfc067e68196d7542c9975d166bc11950df5b7142cd0b840c80c95ac25
2026-12-02 08:30:12 UTC  CROP  P01 P01_c02.jpg scan_box=685,151,947,249 size=700x262
2026-12-02 08:33:40 UTC  APPLY  places=14 changed=3 page_sha256=a48ab7766879ed3c46b7f828fc70c24e12c7641f6b6cbcb9cd70d4496e3d28f8 answers_sha256=8e7fc70b6a9638a559be6a3ae6e10f06596c7717713787f24b3a197a9abf7e28 unknown_commands=0
2026-12-02 08:33:41 UTC  DONE  all conditions hold
2026-12-02 08:35:15 UTC  DONE  all conditions hold
```
