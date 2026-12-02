# How the run worked: Q149s_01_149_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_01_149_029

Page: cote 149, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 16:35:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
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
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:26:13 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=23
2026-12-02 16:27:09 UTC  CROP  P01 P01_c01.jpg scan_box=772,43,938,123 size=700x337
2026-12-02 16:27:10 UTC  CROP  P02 P02_c01.jpg scan_box=1214,703,1490,821 size=700x299
2026-12-02 16:27:10 UTC  CROP  P03 P03_c01.jpg scan_box=272,886,417,990 size=700x502
2026-12-02 16:27:11 UTC  CROP  P04 P04_c01.jpg scan_box=609,804,1100,949 size=700x207
2026-12-02 16:27:11 UTC  CROP  P05 P05_c01.jpg scan_box=273,982,384,1106 size=627x700
2026-12-02 16:27:11 UTC  CROP  P06 P06_c01.jpg scan_box=1027,918,1389,1068 size=700x290
2026-12-02 16:27:12 UTC  CROP  P06 P06_c02.jpg scan_box=1408,907,1632,1035 size=700x400
2026-12-02 16:27:12 UTC  CROP  P07 P07_c01.jpg scan_box=563,1044,816,1193 size=700x412
2026-12-02 16:27:12 UTC  CROP  P08 P08_c01.jpg scan_box=767,1174,1110,1291 size=700x239
2026-12-02 16:27:13 UTC  CROP  P09 P09_c01.jpg scan_box=290,1319,477,1463 size=700x539
2026-12-02 16:27:13 UTC  CROP  P09 P09_c02.jpg scan_box=472,1326,643,1450 size=700x508
2026-12-02 16:27:14 UTC  CROP  P10 P10_c01.jpg scan_box=750,1433,933,1528 size=700x363
2026-12-02 16:27:14 UTC  CROP  P11 P11_c01.jpg scan_box=557,1532,889,1673 size=700x297
2026-12-02 16:28:38 UTC  READINGS  places=12 letters=22 seen_sha256=80bb8e95dad38cdea6217d21d54609c058a657cd7551da9377a8509a4b1cb83c
2026-12-02 16:28:52 UTC  CROP  P09 P09_c03.jpg scan_box=385,1382,511,1444 size=700x344 on=G02
2026-12-02 16:30:40 UTC  CROP  X01 X01_c01.jpg scan_box=776,1181,882,1294 size=657x700 on=G02
2026-12-02 16:34:04 UTC  APPLY  places=12 changed=6 page_sha256=1bcdebc38cc396a6d939014d45bc6cb6451d65a38c03b7647aa2c0b874de9bda answers_sha256=eed61080d1e34f672e4210af37b1610237b36d86249f337866e42fdb347cd30a unknown_commands=0
2026-12-02 16:34:05 UTC  DONE  all conditions hold
2026-12-02 16:35:04 UTC  DONE  all conditions hold
```
