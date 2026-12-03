# How the run worked: Q157x1_40_157-1_204

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_40_157-1_204

Page: cote 157-1, scan 204. Written by tools/done.py from out/progress.log, 2026-12-03 16:47:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:31:00 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=25
2026-12-03 16:32:08 UTC  CROP  P01 P01_c01.jpg scan_box=905,76,1042,160 size=700x429
2026-12-03 16:32:08 UTC  CROP  P03 P03_c01.jpg scan_box=615,235,752,322 size=700x445
2026-12-03 16:32:08 UTC  CROP  P05 P05_c01.jpg scan_box=219,474,526,558 size=700x192
2026-12-03 16:32:08 UTC  CROP  P06 P06_c01.jpg scan_box=558,451,732,533 size=700x330
2026-12-03 16:32:09 UTC  CROP  P13 P13_c01.jpg scan_box=566,1032,916,1126 size=700x188
2026-12-03 16:32:09 UTC  CROP  P15 P15_c01.jpg scan_box=451,1237,688,1331 size=700x278
2026-12-03 16:32:09 UTC  CROP  P16 P16_c01.jpg scan_box=1095,1168,1423,1291 size=700x262
2026-12-03 16:32:09 UTC  CROP  P18 P18_c01.jpg scan_box=441,1422,687,1510 size=700x250
2026-12-03 16:32:09 UTC  CROP  P21 P21_c01.jpg scan_box=396,1574,780,1701 size=700x232
2026-12-03 16:32:10 UTC  CROP  P25 P25_c01.jpg scan_box=631,2184,860,2286 size=700x312
2026-12-03 16:32:10 UTC  CROP  X01 X01_c01.jpg scan_box=1153,527,1476,597 size=700x152 on=G01
2026-12-03 16:32:10 UTC  CROP  X01 X01_c02.jpg scan_box=1169,636,1502,727 size=700x191 on=G01
2026-12-03 16:32:10 UTC  CROP  X02 X02_c01.jpg scan_box=342,598,833,704 size=700x151 on=G01
2026-12-03 16:32:10 UTC  CROP  X03 X03_c01.jpg scan_box=1090,1329,1390,1439 size=700x257 on=G02
2026-12-03 16:34:13 UTC  READINGS  places=10 letters=10 seen_sha256=e57a3cc2e58fbe995b7c838342d17b1a80e339551b4f26750b1a51d6339ef41a
2026-12-03 16:37:19 UTC  APPLY  places=10 changed=9 page_sha256=420618c870d05eebc6ef0912e1253d963c4caa8c3cfc13b3f150e419bd21a777 answers_sha256=d45774c097732d0ef2c2aa365a3cda51eca3c9c784990700f1d6c0b6d0f89143 unknown_commands=1
2026-12-03 16:37:19 UTC  DONE  all conditions hold
2026-12-03 16:38:16 UTC  APPLY  places=10 changed=9 page_sha256=719e36a5e2cd37bcaf09b08196b38dda24e999c69ce2949e405dcd46abb099d6 answers_sha256=d45774c097732d0ef2c2aa365a3cda51eca3c9c784990700f1d6c0b6d0f89143 unknown_commands=0
2026-12-03 16:38:16 UTC  DONE  all conditions hold
2026-12-03 16:47:50 UTC  DONE  all conditions hold
```
