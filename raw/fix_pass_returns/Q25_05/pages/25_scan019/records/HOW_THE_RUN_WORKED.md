# How the run worked: Q25_05_25_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_05_25_019

Page: cote 25, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 18:38:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 4 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:25:04 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=18
2026-12-03 18:25:45 UTC  CROP  P02 P02_c01.jpg scan_box=1125,133,1228,186 size=700x360
2026-12-03 18:25:46 UTC  CROP  P03 P03_c01.jpg scan_box=751,194,866,266 size=700x438
2026-12-03 18:25:46 UTC  CROP  P07 P07_c01.jpg scan_box=530,345,660,404 size=700x318
2026-12-03 18:25:46 UTC  CROP  P09 P09_c01.jpg scan_box=339,718,700,782 size=700x124
2026-12-03 18:25:46 UTC  CROP  P14 P14_c01.jpg scan_box=1290,1221,1433,1283 size=700x303
2026-12-03 18:26:11 UTC  READINGS  places=5 letters=5 seen_sha256=1ee811f48bd868ba2dee5ef35beaa7413ae45a30bc5d01030b1798932f30a86c
2026-12-03 18:27:07 UTC  CROP  X04 X04_c01.jpg scan_box=1143,415,1647,503 size=700x122 on=page.jpg
2026-12-03 18:27:07 UTC  CROP  X05 X05_c01.jpg scan_box=476,1849,903,1972 size=700x202 on=page.jpg
2026-12-03 18:27:07 UTC  CROP  X01 X01_c01.jpg scan_box=634,92,870,150 size=700x172 on=G01
2026-12-03 18:27:08 UTC  CROP  X02 X02_c01.jpg scan_box=656,130,874,186 size=700x180 on=G01
2026-12-03 18:27:08 UTC  CROP  X03 X03_c01.jpg scan_box=228,431,377,511 size=700x376 on=page.jpg
2026-12-03 18:31:01 UTC  APPLY  places=5 changed=10 page_sha256=86bfd388840a2485a5be3322f05be76b6caf9546ff4bec0073830359ec98ac2e answers_sha256=f11ffaad7ffa47fc2c7af24e04e829ad627b07a3bd1a5783993c63b354d662fd unknown_commands=0
2026-12-03 18:31:01 UTC  DONE  all conditions hold
2026-12-03 18:38:13 UTC  DONE  all conditions hold
```
