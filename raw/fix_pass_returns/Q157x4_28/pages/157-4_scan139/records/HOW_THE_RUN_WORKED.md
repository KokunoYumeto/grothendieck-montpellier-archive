# How the run worked: Q157x4_28_157-4_139

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_28_157-4_139

Page: cote 157-4, scan 139. Written by tools/done.py from out/progress.log, 2026-12-03 16:25:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: P12 (none (G04 x0.91)), P16 (none (G05 x0.87)).

## The log

```
2026-12-03 15:40:47 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=16
2026-12-03 15:42:12 UTC  CROP  P01 P01_c01.jpg scan_box=550,173,896,299 size=700x255
2026-12-03 15:42:12 UTC  CROP  P01 P01_c02.jpg scan_box=882,159,1087,268 size=700x372
2026-12-03 15:42:13 UTC  CROP  P04 P04_c01.jpg scan_box=203,562,433,699 size=700x417
2026-12-03 15:42:13 UTC  CROP  P05 P05_c01.jpg scan_box=863,537,1259,634 size=700x171
2026-12-03 15:42:13 UTC  CROP  P06 P06_c01.jpg scan_box=564,677,1336,847 size=700x154
2026-12-03 15:42:14 UTC  CROP  P07 P07_c01.jpg scan_box=1303,675,1444,793 size=700x586
2026-12-03 15:42:14 UTC  CROP  P09 P09_c01.jpg scan_box=853,1013,1154,1104 size=700x212
2026-12-03 15:42:14 UTC  CROP  P10 P10_c01.jpg scan_box=406,1158,563,1270 size=700x499
2026-12-03 15:42:14 UTC  CROP  P11 P11_c01.jpg scan_box=566,1607,970,1734 size=700x220
2026-12-03 15:42:15 UTC  CROP  P11 P11_c02.jpg scan_box=990,1363,1244,1720 size=498x700
2026-12-03 15:42:15 UTC  CROP  P13 P13_c01.jpg scan_box=793,1847,961,1937 size=700x375
2026-12-03 15:42:16 UTC  CROP  P14 P14_c01.jpg scan_box=905,1844,1129,1913 size=700x216
2026-12-03 15:43:13 UTC  CROP  P06 P06_c02.jpg scan_box=564,709,882,843 size=700x295
2026-12-03 15:43:14 UTC  CROP  P13 P13_c02.jpg scan_box=777,1840,889,1941 size=700x631
2026-12-03 15:43:14 UTC  CROP  X01 X01_c01.jpg scan_box=1068,2043,1202,2141 size=700x512 on=G05
2026-12-03 15:44:09 UTC  READINGS  places=12 letters=12 seen_sha256=6bb680a981e4b12485815f5144d28085aeeeafad5377ca0ec66b45f73e33b6cc
2026-12-03 15:45:42 UTC  CROP  P09 P09_c02.jpg scan_box=404,985,795,1085 size=700x179
2026-12-03 15:45:43 UTC  CROP  P10 P10_c02.jpg scan_box=733,1186,911,1233 size=700x185
2026-12-03 15:46:46 UTC  APPLY  places=12 changed=12 page_sha256=85ccb0519f9382dcb37ba591967448be0a55b88ec1db7169bec93ad614db02d5 answers_sha256=2e4e3844bdd4e3d8aa73a832465ea671ec286878495f1391ead8d1cd340028e3 unknown_commands=0
2026-12-03 15:46:46 UTC  DONE  all conditions hold
2026-12-03 15:57:38 UTC  APPLY  places=12 changed=12 page_sha256=ffb96a29cdab1a624bf016a33bdbc840d85d996c583c26b9495d81539aac8381 answers_sha256=2e4e3844bdd4e3d8aa73a832465ea671ec286878495f1391ead8d1cd340028e3 unknown_commands=0
2026-12-03 15:57:38 UTC  DONE  all conditions hold
2026-12-03 16:08:36 UTC  APPLY  places=12 changed=12 page_sha256=68bd417b95c8040a77f8ae404cf54b7052eeee5fd2e8fd5bb3b383b38218c618 answers_sha256=f99533754e4ad9d3362a7ada00d9769443574441feb4bab36aaa15a77e917c73 unknown_commands=0
2026-12-03 16:08:36 UTC  DONE  all conditions hold
2026-12-03 16:16:19 UTC  APPLY  places=12 changed=12 page_sha256=2e25fb8c1702b76bd889021954f1a99cc2c65c6fc792cebfdb6ee9d1cbbf4936 answers_sha256=902104fdbb470b64727cb9cbac78dd376f41e911e73bbe98939689b4ffc67e0f unknown_commands=0
2026-12-03 16:16:19 UTC  DONE  all conditions hold
2026-12-03 16:25:20 UTC  DONE  all conditions hold
```
