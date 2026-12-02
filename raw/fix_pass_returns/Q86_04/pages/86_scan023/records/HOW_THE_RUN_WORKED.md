# How the run worked: Q86_04_86_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_04_86_023

Page: cote 86, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 13:57:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:34:26 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=12
2026-12-02 13:36:03 UTC  CROP  P01 P01_c01.jpg scan_box=168,132,765,408 size=700x324 on=page.jpg
2026-12-02 13:36:03 UTC  CROP  P01 P01_c02.jpg scan_box=168,392,765,740 size=700x408 on=page.jpg
2026-12-02 13:36:04 UTC  CROP  P01 P01_c03.jpg scan_box=396,396,577,648 size=503x700 on=page.jpg
2026-12-02 13:36:04 UTC  CROP  P06 P06_c01.jpg scan_box=1141,714,1653,806 size=700x126
2026-12-02 13:36:04 UTC  CROP  P08 P08_c01.jpg scan_box=919,1191,1181,1313 size=700x326
2026-12-02 13:36:04 UTC  CROP  P12 P12_c01.jpg scan_box=1373,1880,1678,2060 size=700x413 on=page.jpg
2026-12-02 13:38:44 UTC  READINGS  places=4 letters=8 seen_sha256=082ecc3dc4d1b783bfedbdf7ef4001b1a57e4c9efcf0c88ff270ead255ffaee1
2026-12-02 13:40:09 UTC  CROP  P01 P01_c04.jpg scan_box=536,476,625,552 size=700x598 on=page.jpg
2026-12-02 13:41:52 UTC  APPLY  places=4 changed=2 page_sha256=8eb674e811b37381bee8740157a005ad1661075320fe0255100ad1fc5773d90f answers_sha256=5ae86d47bffb0656c674a2648db249242466838a1c51fa3a7f0318b744247b63 unknown_commands=0
2026-12-02 13:41:52 UTC  DONE  all conditions hold
2026-12-02 13:57:13 UTC  DONE  all conditions hold
```
