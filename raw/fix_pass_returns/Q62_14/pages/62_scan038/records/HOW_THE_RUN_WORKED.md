# How the run worked: Q62_14_62_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_14_62_038

Page: cote 62, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 13:22:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:55:49 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=13
2026-12-02 12:57:14 UTC  CROP  P01 P01_c01.jpg scan_box=1264,30,1646,172 size=700x260 on=page.jpg
2026-12-02 12:57:14 UTC  CROP  P02 P02_c01.jpg scan_box=1249,151,1546,246 size=700x224
2026-12-02 12:57:14 UTC  CROP  P03 P03_c01.jpg scan_box=1198,452,1624,525 size=700x120
2026-12-02 12:57:14 UTC  CROP  P04 P04_c01.jpg scan_box=271,645,691,731 size=700x143
2026-12-02 12:57:15 UTC  CROP  P05 P05_c01.jpg scan_box=728,740,964,838 size=700x291
2026-12-02 12:57:15 UTC  CROP  P06 P06_c01.jpg scan_box=782,900,1000,1106 size=700x661
2026-12-02 12:57:15 UTC  CROP  P06 P06_c02.jpg scan_box=1129,1082,1407,1167 size=700x214
2026-12-02 12:57:16 UTC  CROP  P07 P07_c01.jpg scan_box=261,1065,566,1176 size=700x255
2026-12-02 12:57:16 UTC  CROP  P11 P11_c01.jpg scan_box=976,1524,1195,1645 size=700x387
2026-12-02 12:57:16 UTC  CROP  P12 P12_c01.jpg scan_box=1026,1801,1644,1896 size=700x108
2026-12-02 12:57:16 UTC  CROP  P13 P13_c01.jpg scan_box=1173,1864,1558,1948 size=700x153
2026-12-02 12:58:16 UTC  CROP  P07 P07_c02.jpg scan_box=293,1838,930,1930 size=700x101 on=G06
2026-12-02 12:58:16 UTC  CROP  P13 P13_c02.jpg scan_box=1261,1993,1575,2059 size=700x147
2026-12-02 12:58:17 UTC  CROP  P14 P14_c01.jpg scan_box=106,1837,838,2123 size=700x273 on=page.jpg
2026-12-02 12:59:16 UTC  READINGS  places=11 letters=21 seen_sha256=63e7a8f1bb8d6635b0067b97ce6f0973608aae0b8b35eff8a948283ab0870448
2026-12-02 13:02:25 UTC  CROP  X01 X01_c01.jpg scan_box=667,76,737,134 size=700x580 on=G01
2026-12-02 13:02:25 UTC  CROP  X02 X02_c01.jpg scan_box=1456,1342,1570,1404 size=700x381 on=G05
2026-12-02 13:03:51 UTC  APPLY  places=11 changed=8 page_sha256=32b9d23e76acff87a2819be42114b33f5384a122aa681e9c057168200f443e60 answers_sha256=2a2ccefe321b894c272bb8df779b632638890a7016e29711cddb595d42a1324c unknown_commands=0
2026-12-02 13:03:51 UTC  DONE  all conditions hold
2026-12-02 13:22:08 UTC  DONE  all conditions hold
```
