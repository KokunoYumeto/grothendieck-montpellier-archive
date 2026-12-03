# How the run worked: Q157x1_43_157-1_220

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_43_157-1_220

Page: cote 157-1, scan 220. Written by tools/done.py from out/progress.log, 2026-12-03 16:12:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:06:08 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=14
2026-12-03 16:07:27 UTC  CROP  P01 P01_c01.jpg scan_box=621,133,716,221 size=700x648
2026-12-03 16:07:27 UTC  CROP  P02 P02_c01.jpg scan_box=1096,228,1513,304 size=700x128
2026-12-03 16:07:27 UTC  CROP  P03 P03_c01.jpg scan_box=370,308,497,384 size=700x419
2026-12-03 16:07:28 UTC  CROP  P05 P05_c01.jpg scan_box=228,554,285,645 size=438x700
2026-12-03 16:07:28 UTC  CROP  P10 P10_c01.jpg scan_box=199,1370,351,1445 size=700x345
2026-12-03 16:07:28 UTC  CROP  P10 P10_c02.jpg scan_box=805,1327,1017,1403 size=700x251
2026-12-03 16:07:29 UTC  CROP  P12 P12_c01.jpg scan_box=703,1596,896,1701 size=700x381
2026-12-03 16:07:29 UTC  CROP  P12 P12_c02.jpg scan_box=889,1597,1310,1794 size=700x328
2026-12-03 16:07:29 UTC  CROP  P12 P12_c03.jpg scan_box=873,1796,1397,2022 size=700x302
2026-12-03 16:07:29 UTC  CROP  P13 P13_c01.jpg scan_box=603,2120,937,2220 size=700x210
2026-12-03 16:07:30 UTC  CROP  P14 P14_c01.jpg scan_box=1164,2106,1505,2210 size=700x213
2026-12-03 16:08:46 UTC  CROP  P07 P07_c01.jpg scan_box=988,877,1170,1060 size=696x700 on=G03
2026-12-03 16:08:47 UTC  READINGS  places=8 letters=8 seen_sha256=52029e80e25e17b34e317a6de781047ff57231645b6e33b141ad4409579ef57c
2026-12-03 16:10:29 UTC  CROP  X01 X01_c01.jpg scan_box=1014,2160,1641,2308 size=700x165 on=page.jpg
2026-12-03 16:11:47 UTC  APPLY  places=8 changed=7 page_sha256=407df9c7b2f3ea302f7e2f72def111934b50caa0e36603a676dce202c558bcca answers_sha256=273acd62e877b7f3eed58fa74dc6a5f42e44674cabc442906b07c0488672905a unknown_commands=0
2026-12-03 16:11:48 UTC  DONE  all conditions hold
2026-12-03 16:12:07 UTC  DONE  all conditions hold
```
