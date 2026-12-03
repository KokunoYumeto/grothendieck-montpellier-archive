# How the run worked: Q157x4_42_157-4_212

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_42_157-4_212

Page: cote 157-4, scan 212. Written by tools/done.py from out/progress.log, 2026-12-03 17:31:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:27:50 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=32
2026-12-03 17:28:43 UTC  CROP  P01 P01_c01.jpg scan_box=1176,170,1609,258 size=700x142
2026-12-03 17:28:43 UTC  CROP  P03 P03_c01.jpg scan_box=686,250,914,326 size=700x233
2026-12-03 17:28:44 UTC  CROP  P07 P07_c01.jpg scan_box=1285,665,1484,757 size=700x324
2026-12-03 17:28:44 UTC  CROP  P11 P11_c01.jpg scan_box=612,1036,689,1141 size=513x700
2026-12-03 17:28:45 UTC  CROP  P16 P16_c01.jpg scan_box=1405,1611,1589,1719 size=700x411
2026-12-03 17:28:45 UTC  CROP  P19 P19_c01.jpg scan_box=468,1767,938,1894 size=700x189
2026-12-03 17:28:46 UTC  CROP  P21 P21_c01.jpg scan_box=1439,1752,1619,1838 size=700x334
2026-12-03 17:28:46 UTC  CROP  P22 P22_c01.jpg scan_box=390,1888,486,1957 size=700x503
2026-12-03 17:28:47 UTC  CROP  P23 P23_c01.jpg scan_box=829,1861,964,1940 size=700x410
2026-12-03 17:28:47 UTC  CROP  P28 P28_c01.jpg scan_box=727,2059,875,2141 size=700x388
2026-12-03 17:28:47 UTC  CROP  P32 P32_c01.jpg scan_box=1446,2195,1534,2294 size=622x700
2026-12-03 17:28:48 UTC  CROP  P31 P31_c01.jpg scan_box=645,2235,949,2332 size=700x223 on=G04
2026-12-03 17:28:48 UTC  CROP  P30 P30_c01.jpg scan_box=1186,2178,1269,2249 size=700x599 on=G04
2026-12-03 17:29:59 UTC  READINGS  places=11 letters=11 seen_sha256=dcc6ee3b53ec42a26ee746b692fae7f21baa57946ab1ddf2399f7a973b91e744
2026-12-03 17:31:57 UTC  APPLY  places=11 changed=8 page_sha256=58184969936cd55446e4a324067f2b3546efd605dee56a7179d2ae3e58b9cda3 answers_sha256=77a136d7c533f6b99c3ce6aa52e7f3f4447c1f1c2aae897b118eae66c67a84ec unknown_commands=0
2026-12-03 17:31:57 UTC  DONE  all conditions hold
```
