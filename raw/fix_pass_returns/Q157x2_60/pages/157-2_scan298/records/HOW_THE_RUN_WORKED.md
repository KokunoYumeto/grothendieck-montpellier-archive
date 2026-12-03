# How the run worked: Q157x2_60_157-2_298

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_60_157-2_298

Page: cote 157-2, scan 298. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:07 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=20
2026-12-03 15:41:07 UTC  CROP  P01 P01_c01.jpg scan_box=1167,83,1475,166 size=700x189
2026-12-03 15:41:08 UTC  CROP  P03 P03_c01.jpg scan_box=571,338,707,443 size=700x540
2026-12-03 15:41:08 UTC  CROP  P04 P04_c01.jpg scan_box=1118,324,1325,388 size=700x216
2026-12-03 15:41:08 UTC  CROP  P05 P05_c01.jpg scan_box=269,470,564,532 size=700x147
2026-12-03 15:41:09 UTC  CROP  P09 P09_c01.jpg scan_box=744,809,1055,888 size=700x178
2026-12-03 15:41:09 UTC  CROP  P13 P13_c01.jpg scan_box=810,1226,1423,1348 size=700x139
2026-12-03 15:41:09 UTC  CROP  P18 P18_c01.jpg scan_box=292,2009,970,2212 size=700x210
2026-12-03 15:42:16 UTC  READINGS  places=7 letters=7 seen_sha256=338b7a693818cc62f3ec10c54283d02fb664e7e89fcef2baccd5bee0860f505b
2026-12-03 15:43:01 UTC  CROP  X01 X01_c01.jpg scan_box=575,264,680,333 size=700x460 on=G01
2026-12-03 15:43:01 UTC  CROP  X02 X02_c01.jpg scan_box=305,1726,645,1825 size=700x204 on=G03
2026-12-03 15:44:24 UTC  APPLY  places=7 changed=9 page_sha256=547800fc30ffaefbabea4b660686e6455ae903a2de94c60a47b40669bcf73b74 answers_sha256=0de09f5be6f3506f7a3a25573aa843fb3111cfab0f0065aa2033f3fc44b5472b unknown_commands=0
2026-12-03 15:44:24 UTC  DONE  all conditions hold
```
