# How the run worked: Q149s_01_149_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_01_149_027

Page: cote 149, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 16:35:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:03:05 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=20
2026-12-02 16:04:45 UTC  CROP  P01 P01_c01.jpg scan_box=782,61,892,152 size=700x579
2026-12-02 16:04:46 UTC  CROP  P02 P02_c01.jpg scan_box=899,72,984,130 size=700x478
2026-12-02 16:04:46 UTC  CROP  P03 P03_c01.jpg scan_box=997,70,1152,159 size=700x402
2026-12-02 16:04:46 UTC  CROP  P04 P04_c01.jpg scan_box=705,168,967,236 size=700x182
2026-12-02 16:04:47 UTC  CROP  P05 P05_c01.jpg scan_box=490,269,727,350 size=700x239
2026-12-02 16:04:47 UTC  CROP  P05 P05_c02.jpg scan_box=726,247,1035,357 size=700x249
2026-12-02 16:04:48 UTC  CROP  P06 P06_c01.jpg scan_box=1020,333,1139,431 size=700x576
2026-12-02 16:04:48 UTC  CROP  P13 P13_c01.jpg scan_box=320,1090,609,1192 size=700x247 on=G03
2026-12-02 16:04:49 UTC  CROP  P14 P14_c01.jpg scan_box=1124,1033,1281,1141 size=700x482 on=G03
2026-12-02 16:04:49 UTC  CROP  P15 P15_c01.jpg scan_box=1343,1024,1532,1140 size=700x430 on=G03
2026-12-02 16:04:50 UTC  CROP  P18 P18_c01.jpg scan_box=323,1430,410,1508 size=700x628 on=M01
2026-12-02 16:04:50 UTC  CROP  P20 P20_c01.jpg scan_box=459,2070,1212,2309 size=700x222 on=M01
2026-12-02 16:04:51 UTC  CROP  P22 P22_c01.jpg scan_box=23,1179,453,1798 size=486x700 on=M01
2026-12-02 16:04:51 UTC  CROP  X01 X01_c01.jpg scan_box=1367,950,1525,1039 size=700x394 on=G03
2026-12-02 16:23:38 UTC  CROP  P20 P20_c02.jpg scan_box=826,2152,1249,2360 size=700x344 on=page.jpg
2026-12-02 16:24:19 UTC  READINGS  places=13 letters=18 seen_sha256=33f052fb89be16a7e8e85d70481f1e98fe6f3d5824a924be13ee5593d5b5414d
2026-12-02 16:25:00 UTC  CROP  P15 P15_c02.jpg scan_box=1396,1048,1475,1129 size=683x700 on=G03
2026-12-02 16:26:12 UTC  APPLY  places=13 changed=7 page_sha256=b06ad46f265dedaa452b314117c8cf0c8c4b47dfef0a6772f8ca9ceb8bbe07d6 answers_sha256=53548764aae498138a6930eb61a6f32cdc3a71d44596c0e1c258d540c495949c unknown_commands=0
2026-12-02 16:26:13 UTC  DONE  all conditions hold
2026-12-02 16:35:03 UTC  DONE  all conditions hold
```
