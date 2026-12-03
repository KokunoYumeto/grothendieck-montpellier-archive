# How the run worked: Q157x1_46_157-1_232

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_46_157-1_232

Page: cote 157-1, scan 232. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:56:38 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=22
2026-12-03 15:57:23 UTC  CROP  P02 P02_c01.jpg scan_box=1091,65,1223,143 size=700x414
2026-12-03 15:57:23 UTC  CROP  P03 P03_c01.jpg scan_box=1229,64,1647,162 size=700x164
2026-12-03 15:57:23 UTC  CROP  P08 P08_c01.jpg scan_box=429,760,727,864 size=700x244
2026-12-03 15:57:24 UTC  CROP  P08 P08_c02.jpg scan_box=788,707,1166,844 size=700x254
2026-12-03 15:57:24 UTC  CROP  P11 P11_c01.jpg scan_box=1121,977,1353,1068 size=700x275
2026-12-03 15:57:24 UTC  CROP  P17 P17_c01.jpg scan_box=481,1802,849,1953 size=700x287
2026-12-03 15:57:24 UTC  CROP  P21 P21_c01.jpg scan_box=1168,2008,1496,2152 size=700x307
2026-12-03 15:58:13 UTC  READINGS  places=6 letters=6 seen_sha256=133595fc952e7474e47d45e54ca513909ed351844f3ecaebeec9998c4269b2b9
2026-12-03 15:59:32 UTC  CROP  P08 P08_c03.jpg scan_box=223,778,367,876 size=700x476
2026-12-03 15:59:32 UTC  CROP  X01 X01_c01.jpg scan_box=915,390,1025,473 size=700x528 on=G01
2026-12-03 15:59:32 UTC  CROP  X02 X02_c01.jpg scan_box=563,680,754,762 size=700x301 on=G02
2026-12-03 15:59:32 UTC  CROP  X03 X03_c01.jpg scan_box=673,228,746,316 size=581x700 on=G01
2026-12-03 16:00:57 UTC  APPLY  places=6 changed=9 page_sha256=64646259866146b35a24d0ae22d3230b77dd4331dca35714a80763a7913546ff answers_sha256=36e87d02e4f63efc007a8e47f5cec3793e86cd4740c38142e86056766e09a43e unknown_commands=0
2026-12-03 16:00:57 UTC  DONE  all conditions hold
```
