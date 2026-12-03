# How the run worked: Q57_32_57_230

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_32_57_230

Page: cote 57, scan 230. Written by tools/done.py from out/progress.log, 2026-12-03 18:20:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:17:40 UTC  PLACES  places=5 pictures=9 his=0 placed_by_map=17
2026-12-03 18:18:24 UTC  CROP  P02 P02_c01.jpg scan_box=529,170,939,232 size=700x106
2026-12-03 18:18:24 UTC  CROP  P05 P05_c01.jpg scan_box=437,685,597,742 size=700x249
2026-12-03 18:18:24 UTC  CROP  P07 P07_c01.jpg scan_box=802,975,1092,1043 size=700x164
2026-12-03 18:18:24 UTC  CROP  P10 P10_c01.jpg scan_box=1019,1184,1237,1241 size=700x183
2026-12-03 18:18:24 UTC  CROP  P12 P12_c01.jpg scan_box=254,1384,350,1454 size=700x510
2026-12-03 18:18:24 UTC  CROP  P16 P16_c01.jpg scan_box=653,1912,835,1978 size=700x254
2026-12-03 18:18:24 UTC  CROP  X01 X01_c01.jpg scan_box=95,904,290,1072 size=700x603 on=page.jpg
2026-12-03 18:19:02 UTC  READINGS  places=5 letters=10 seen_sha256=c95aa9fff3afac92619e761cd06cfa413c91c03e3067badde31dcb48493501e0
2026-12-03 18:20:40 UTC  APPLY  places=5 changed=3 page_sha256=6a6d0ca1ccdc8a4943b99a848bd38f9c7d9c677b3e1c5f32809435934889ec94 answers_sha256=f2f0355f3212be188946b769b3e8c2a7a69680b0a0ac67f3798d4a54efe06fe2 unknown_commands=0
2026-12-03 18:20:40 UTC  DONE  all conditions hold
```
