# How the run worked: Q157x3_16_157-3_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_16_157-3_080

Page: cote 157-3, scan 80. Written by tools/done.py from out/progress.log, 2026-12-03 18:46:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:30:34 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=19
2026-12-03 18:31:18 UTC  CROP  P01 P01_c01.jpg scan_box=692,165,828,256 size=700x468
2026-12-03 18:31:18 UTC  CROP  P02 P02_c01.jpg scan_box=473,262,871,629 size=700x645
2026-12-03 18:31:18 UTC  CROP  P02 P02_c02.jpg scan_box=740,242,1048,616 size=576x700
2026-12-03 18:31:18 UTC  CROP  P03 P03_c01.jpg scan_box=1216,660,1266,759 size=354x700
2026-12-03 18:31:18 UTC  CROP  P20 P20_c01.jpg scan_box=20,2070,415,2342 size=700x482 on=G02
2026-12-03 18:31:18 UTC  CROP  X01 X01_c01.jpg scan_box=1318,811,1527,918 size=700x358 on=G01
2026-12-03 18:32:26 UTC  CROP  X02 X02_c01.jpg scan_box=405,1622,567,1731 size=700x471 on=G02
2026-12-03 18:33:13 UTC  READINGS  places=4 letters=4 seen_sha256=80ab26f86690b5b5b5f9e2bb94405b1d9816255f4781ef121acdf41c397f66fd
2026-12-03 18:34:49 UTC  CROP  X03 X03_c01.jpg scan_box=1363,1085,1464,1182 size=700x672 on=G01
2026-12-03 18:34:49 UTC  CROP  X04 X04_c01.jpg scan_box=627,2139,710,2221 size=700x692 on=G02
2026-12-03 18:36:48 UTC  APPLY  places=4 changed=6 page_sha256=08c4365d6c2c0696e437a2a26ef43e65778a019034ca5d24d721b9a6c4bcaad9 answers_sha256=78ef40d94f82371a47dabfbeaad6047e835a01332745d548d344bf3d9607144b unknown_commands=0
2026-12-03 18:36:48 UTC  DONE  all conditions hold
2026-12-03 18:46:26 UTC  DONE  all conditions hold
```
