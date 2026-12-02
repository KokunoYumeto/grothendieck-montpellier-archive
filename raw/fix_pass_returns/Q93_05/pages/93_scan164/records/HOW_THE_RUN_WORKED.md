# How the run worked: Q93_05_93_164

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_05_93_164

Page: cote 93, scan 164. Written by tools/done.py from out/progress.log, 2026-12-02 12:20:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:00:46 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=20
2026-12-02 12:01:53 UTC  CROP  P02 P02_c01.jpg scan_box=413,119,511,180 size=700x436
2026-12-02 12:01:53 UTC  CROP  P03 P03_c01.jpg scan_box=967,86,1092,187 size=700x566
2026-12-02 12:01:53 UTC  CROP  P04 P04_c01.jpg scan_box=255,203,583,299 size=700x205
2026-12-02 12:01:53 UTC  CROP  P04 P04_c02.jpg scan_box=1129,199,1379,310 size=700x311
2026-12-02 12:01:53 UTC  CROP  P05 P05_c01.jpg scan_box=585,330,732,411 size=700x386
2026-12-02 12:01:54 UTC  CROP  P06 P06_c01.jpg scan_box=539,415,773,489 size=700x221
2026-12-02 12:01:54 UTC  CROP  P07 P07_c01.jpg scan_box=264,530,650,620 size=700x163
2026-12-02 12:01:54 UTC  CROP  P07 P07_c02.jpg scan_box=1147,506,1650,624 size=700x164
2026-12-02 12:01:54 UTC  CROP  P09 P09_c01.jpg scan_box=614,1005,1102,1121 size=700x166
2026-12-02 12:01:55 UTC  CROP  P10 P10_c01.jpg scan_box=684,1119,905,1190 size=700x225
2026-12-02 12:01:55 UTC  CROP  P11 P11_c01.jpg scan_box=1456,1069,1634,1148 size=700x311
2026-12-02 12:01:55 UTC  CROP  P12 P12_c01.jpg scan_box=408,1247,506,1313 size=700x471
2026-12-02 12:01:55 UTC  CROP  P13 P13_c01.jpg scan_box=532,1305,777,1395 size=700x257
2026-12-02 12:01:55 UTC  CROP  P13 P13_c02.jpg scan_box=1211,1261,1565,1368 size=700x212
2026-12-02 12:01:56 UTC  CROP  P15 P15_c01.jpg scan_box=1476,1366,1645,1443 size=700x319
2026-12-02 12:01:56 UTC  CROP  P16 P16_c01.jpg scan_box=512,1614,1018,1723 size=700x151
2026-12-02 12:01:56 UTC  CROP  P16 P16_c02.jpg scan_box=1004,1569,1632,1701 size=700x147
2026-12-02 12:01:56 UTC  CROP  P17 P17_c01.jpg scan_box=1112,1697,1344,1767 size=700x211
2026-12-02 12:01:57 UTC  CROP  P18 P18_c01.jpg scan_box=1350,1681,1556,1758 size=700x262
2026-12-02 12:03:59 UTC  READINGS  places=15 letters=29 seen_sha256=6f4c8a9f80938d046728b42382e3995b1cc91f65254cd6f4e1126ffc4bf2b0fa
2026-12-02 12:04:40 UTC  CROP  X01 X01_c01.jpg scan_box=694,754,1000,821 size=700x153 on=G02
2026-12-02 12:04:40 UTC  CROP  X01 X01_c02.jpg scan_box=1045,643,1301,699 size=700x153 on=G02
2026-12-02 12:07:29 UTC  APPLY  places=15 changed=4 page_sha256=26f61ede56168f72a55f6ccc7b8fd5d5a7c21399e8bbd2604fa74fe6d9e5d70a answers_sha256=c917613f407dded97d0623f59c5fdba996de4fd2ee924501ce2ba03f52ddbddb unknown_commands=0
2026-12-02 12:07:29 UTC  DONE  all conditions hold
2026-12-02 12:10:20 UTC  READINGS  places=15 letters=29 seen_sha256=318ad782db99a808306b7c0dc61bd62c1c400f8907463236e252d790c38802be
2026-12-02 12:10:20 UTC  APPLY  places=15 changed=4 page_sha256=26f61ede56168f72a55f6ccc7b8fd5d5a7c21399e8bbd2604fa74fe6d9e5d70a answers_sha256=c917613f407dded97d0623f59c5fdba996de4fd2ee924501ce2ba03f52ddbddb unknown_commands=0
2026-12-02 12:10:20 UTC  DONE  all conditions hold
2026-12-02 12:15:44 UTC  DONE  all conditions hold
2026-12-02 12:20:56 UTC  DONE  all conditions hold
```
