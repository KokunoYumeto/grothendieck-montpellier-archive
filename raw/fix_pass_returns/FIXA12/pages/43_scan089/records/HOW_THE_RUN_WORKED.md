# How the run worked: FIXA12_43_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA12_43_089

Page: cote 43, scan 89. Written by tools/done.py from out/progress.log, 2026-12-01 11:08:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:19:29 UTC  PLACES  places=4 pictures=1 his=0 placed_by_map=0
2026-12-01 10:20:09 UTC  CROP  P01 P01_c01.jpg scan_box=1072,99,1145,175 size=672x700 on=page.jpg
2026-12-01 10:20:10 UTC  CROP  P02 P02_c01.jpg scan_box=274,232,329,288 size=688x700
2026-12-01 10:20:10 UTC  CROP  P02 P02_c02.jpg scan_box=418,228,574,295 size=700x301
2026-12-01 10:20:11 UTC  CROP  P02 P02_c03.jpg scan_box=244,331,943,435 size=700x104 on=page.jpg
2026-12-01 10:20:11 UTC  CROP  P02 P02_c04.jpg scan_box=259,552,706,660 size=700x169 on=page.jpg
2026-12-01 10:20:11 UTC  CROP  P02 P02_c05.jpg scan_box=698,548,1183,656 size=700x156 on=page.jpg
2026-12-01 10:20:12 UTC  CROP  P02 P02_c06.jpg scan_box=267,731,798,854 size=700x162 on=page.jpg
2026-12-01 10:20:12 UTC  CROP  P02 P02_c07.jpg scan_box=805,724,1324,843 size=700x161 on=page.jpg
2026-12-01 10:20:13 UTC  CROP  P03 P03_c01.jpg scan_box=1297,331,1675,652 size=700x594
2026-12-01 10:20:13 UTC  CROP  P04 P04_c01.jpg scan_box=1392,651,1675,904 size=700x626
2026-12-01 10:20:29 UTC  CROP  P02 P02_c08.jpg scan_box=259,415,866,557 size=700x164 on=page.jpg
2026-12-01 10:20:29 UTC  CROP  P02 P02_c09.jpg scan_box=866,407,1301,572 size=700x266 on=page.jpg
2026-12-01 10:20:59 UTC  READINGS  places=4 letters=5 seen_sha256=5cd6379a8775ecd02a29b509d6824833ea0eba88e0475018a90dbe1cbe52165d
2026-12-01 10:22:06 UTC  APPLY  places=4 changed=2 page_sha256=bf3353d9a5a908442bab4f4182992967d57268313249d02e76953d36716b2345 answers_sha256=1a59a2aeb20eaa062f081181054f57206405d76d1d03981a9338bf1293dd52fa unknown_commands=0
2026-12-01 10:22:19 UTC  APPLY  places=4 changed=2 page_sha256=73c0a4e3fd6c50ea3a1a27299ffc0e57f7c7bfedc475150c19d6a279551d59d3 answers_sha256=bc8a205f5d1cea53cc5a2fa9d3ff4f1efc242222c866afc6300216c9f7d71706 unknown_commands=0
2026-12-01 10:22:20 UTC  DONE  all conditions hold
2026-12-01 11:08:06 UTC  DONE  all conditions hold
```
