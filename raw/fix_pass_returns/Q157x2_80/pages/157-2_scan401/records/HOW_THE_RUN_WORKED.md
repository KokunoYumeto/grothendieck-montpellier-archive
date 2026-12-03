# How the run worked: Q157x2_80_157-2_401

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_80_157-2_401

Page: cote 157-2, scan 401. Written by tools/done.py from out/progress.log, 2026-12-03 17:40:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:15:35 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=16
2026-12-03 17:17:12 UTC  CROP  P01 P01_c01.jpg scan_box=498,227,1193,387 size=700x161 on=page
2026-12-03 17:17:12 UTC  CROP  P02 P02_c01.jpg scan_box=964,452,1053,544 size=677x700
2026-12-03 17:17:13 UTC  CROP  P04 P04_c01.jpg scan_box=267,703,415,795 size=700x435
2026-12-03 17:17:13 UTC  CROP  P06 P06_c01.jpg scan_box=756,717,1075,845 size=700x281
2026-12-03 17:17:14 UTC  CROP  P09 P09_c01.jpg scan_box=1407,1102,1659,1238 size=700x378
2026-12-03 17:17:14 UTC  CROP  P11 P11_c01.jpg scan_box=581,1302,707,1421 size=700x661
2026-12-03 17:17:15 UTC  CROP  P12 P12_c01.jpg scan_box=1306,1223,1438,1316 size=700x493
2026-12-03 17:17:15 UTC  CROP  P15 P15_c01.jpg scan_box=669,1843,814,1919 size=700x367
2026-12-03 17:17:16 UTC  CROP  P16 P16_c01.jpg scan_box=1166,1960,1298,2048 size=700x467
2026-12-03 17:17:16 UTC  CROP  P19 P19_c01.jpg scan_box=15,1924,499,2287 size=700x525 on=page
2026-12-03 17:18:28 UTC  CROP  P01 P01_c02.jpg scan_box=549,256,683,358 size=700x533
2026-12-03 17:19:35 UTC  READINGS  places=10 letters=10 seen_sha256=f720cd4f2de32a1d742132e9279b790a49f0f146de381997a14a3a84c618d242
2026-12-03 17:20:43 UTC  CROP  P12 P12_c02.jpg scan_box=1306,1230,1429,1419 size=456x700
2026-12-03 17:20:43 UTC  CROP  P18 P18_c01.jpg scan_box=11,255,299,630 size=538x700 on=page
2026-12-03 17:20:44 UTC  CROP  X01 X01_c01.jpg scan_box=914,822,1085,885 size=700x258 on=G01
2026-12-03 17:20:44 UTC  CROP  X02 X02_c01.jpg scan_box=798,1186,927,1270 size=700x456 on=G02
2026-12-03 17:23:00 UTC  APPLY  places=10 changed=12 page_sha256=3bd1db91bc227fd5cba0b0cba797258ba6fea9ff5c9bd28225ae234dc28c917f answers_sha256=70b0442fecb8e49df6b3881ee58afac5109fc84557914a5a6aa1017dc2363aee unknown_commands=1
2026-12-03 17:23:00 UTC  DONE  all conditions hold
2026-12-03 17:24:20 UTC  APPLY  places=10 changed=12 page_sha256=b23d703fcd3bf69611c13740da056471f74ab687db0d953161475607d5282888 answers_sha256=c15572bacbc67390db7a481d3cb87e1f448ae3b9f9dbf04bb317da917e878b89 unknown_commands=0
2026-12-03 17:24:20 UTC  DONE  all conditions hold
2026-12-03 17:40:50 UTC  DONE  all conditions hold
```
