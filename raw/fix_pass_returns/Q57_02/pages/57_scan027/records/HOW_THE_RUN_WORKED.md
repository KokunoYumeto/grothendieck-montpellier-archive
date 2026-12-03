# How the run worked: Q57_02_57_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_02_57_027

Page: cote 57, scan 27. Written by tools/done.py from out/progress.log, 2026-12-03 14:44:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:22:54 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=25
2026-12-03 14:23:42 UTC  CROP  P01 P01_c01.jpg scan_box=270,239,395,293 size=700x302
2026-12-03 14:23:42 UTC  CROP  P02 P02_c01.jpg scan_box=597,214,727,291 size=700x415
2026-12-03 14:23:42 UTC  CROP  P03 P03_c01.jpg scan_box=1206,221,1386,292 size=700x276
2026-12-03 14:23:43 UTC  CROP  P05 P05_c01.jpg scan_box=278,306,513,398 size=700x274
2026-12-03 14:23:43 UTC  CROP  P06 P06_c01.jpg scan_box=752,270,1578,383 size=700x96
2026-12-03 14:23:43 UTC  CROP  P07 P07_c01.jpg scan_box=286,407,537,486 size=700x220
2026-12-03 14:23:43 UTC  CROP  P08 P08_c01.jpg scan_box=1221,401,1624,475 size=700x129
2026-12-03 14:23:43 UTC  CROP  P11 P11_c01.jpg scan_box=884,568,1207,660 size=700x199
2026-12-03 14:23:43 UTC  CROP  P20 P20_c01.jpg scan_box=436,1584,882,1711 size=700x199
2026-12-03 14:23:44 UTC  CROP  P20 P20_c02.jpg scan_box=727,1624,1168,1710 size=700x137
2026-12-03 14:23:44 UTC  CROP  P24 P24_c01.jpg scan_box=363,1903,551,1971 size=700x253
2026-12-03 14:23:44 UTC  CROP  P26 P26_c01.jpg scan_box=11,606,338,980 size=612x700 on=page.jpg
2026-12-03 14:25:04 UTC  CROP  P20 P20_c03.jpg scan_box=495,1592,886,1687 size=700x170
2026-12-03 14:25:05 UTC  CROP  X01 X01_c01.jpg scan_box=745,1714,900,1772 size=700x262 on=G04
2026-12-03 14:25:35 UTC  READINGS  places=11 letters=21 seen_sha256=9df214ec74e99b85d9593d42b40badc4b14a608192a5a08a8a4f8c9a6752406f
2026-12-03 14:26:52 UTC  CROP  P20 P20_c04.jpg scan_box=980,1622,1118,1700 size=700x396
2026-12-03 14:28:07 UTC  APPLY  places=11 changed=5 page_sha256=46f0ba40de77d272cd6c04644b25bc6dde9e16e9eda9475466dfea5b42d68e03 answers_sha256=d0de2c7887cf6c6817ca0acae4fa1d8c97629a945f35da36a293e39b6f78d11e unknown_commands=0
2026-12-03 14:28:07 UTC  DONE  all conditions hold
2026-12-03 14:44:27 UTC  DONE  all conditions hold
```
