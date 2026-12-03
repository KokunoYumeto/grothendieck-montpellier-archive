# How the run worked: Q157x5_24_157-5_123

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_24_157-5_123

Page: cote 157-5, scan 123. Written by tools/done.py from out/progress.log, 2026-12-03 18:49:04 UTC.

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
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:39:04 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=32
2026-12-03 18:40:12 UTC  CROP  P01 P01_c01.jpg scan_box=138,20,453,166 size=700x324
2026-12-03 18:40:12 UTC  CROP  P02 P02_c01.jpg scan_box=500,83,594,180 size=678x700
2026-12-03 18:40:13 UTC  CROP  P04 P04_c01.jpg scan_box=1479,168,1663,245 size=700x293
2026-12-03 18:40:13 UTC  CROP  P05 P05_c01.jpg scan_box=1225,264,1343,328 size=700x380
2026-12-03 18:40:13 UTC  CROP  P07 P07_c01.jpg scan_box=232,593,693,654 size=700x93
2026-12-03 18:40:13 UTC  CROP  P07 P07_c02.jpg scan_box=685,579,1213,645 size=700x88
2026-12-03 18:40:13 UTC  CROP  P07 P07_c03.jpg scan_box=1230,558,1661,632 size=700x120
2026-12-03 18:40:13 UTC  CROP  P08 P08_c01.jpg scan_box=435,638,514,726 size=628x700
2026-12-03 18:40:14 UTC  CROP  P11 P11_c01.jpg scan_box=560,881,1067,1064 size=700x253
2026-12-03 18:40:14 UTC  CROP  P12 P12_c01.jpg scan_box=247,1074,518,1182 size=700x279
2026-12-03 18:40:14 UTC  CROP  P22 P22_c01.jpg scan_box=1241,1452,1373,1558 size=700x562
2026-12-03 18:40:14 UTC  CROP  P28 P28_c01.jpg scan_box=467,1981,571,2067 size=700x579
2026-12-03 18:40:14 UTC  CROP  P32 P32_c01.jpg scan_box=626,2258,971,2343 size=700x172
2026-12-03 18:40:15 UTC  CROP  P32 P32_c02.jpg scan_box=1121,2184,1561,2322 size=700x220
2026-12-03 18:42:26 UTC  READINGS  places=11 letters=11 seen_sha256=e800b454ccd322c63f9a2d578f8c7a0180e70d97a17fa95ea0409c3ce5d43675
2026-12-03 18:43:33 UTC  CROP  X01 X01_c01.jpg scan_box=808,1308,995,1415 size=700x401 on=G04
2026-12-03 18:44:27 UTC  APPLY  places=11 changed=8 page_sha256=51f10aae76ffef68e4972c074d8ef9fbf2dcc16d1cb8e6a81ec0386cd85273bb answers_sha256=59a9f120b73629d8dc2e47deac356de0c16cc08d9df73cb7c6fd8facf59cb53d unknown_commands=0
2026-12-03 18:44:27 UTC  DONE  all conditions hold
2026-12-03 18:49:04 UTC  DONE  all conditions hold
```
