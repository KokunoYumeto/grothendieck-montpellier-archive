# How the run worked: Q157x2_76_157-2_378

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_76_157-2_378

Page: cote 157-2, scan 378. Written by tools/done.py from out/progress.log, 2026-12-03 18:13:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:08:31 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=18
2026-12-03 18:09:19 UTC  CROP  P01 P01_c01.jpg scan_box=656,15,778,94 size=700x453
2026-12-03 18:09:19 UTC  CROP  P02 P02_c01.jpg scan_box=599,100,736,174 size=700x378
2026-12-03 18:09:19 UTC  CROP  P03 P03_c01.jpg scan_box=1281,99,1487,175 size=700x258
2026-12-03 18:09:19 UTC  CROP  P05 P05_c01.jpg scan_box=644,165,984,246 size=700x167
2026-12-03 18:09:19 UTC  CROP  P06 P06_c01.jpg scan_box=873,306,1065,401 size=700x346
2026-12-03 18:09:20 UTC  CROP  P08 P08_c01.jpg scan_box=1042,583,1207,688 size=700x445
2026-12-03 18:09:20 UTC  CROP  P16 P16_c01.jpg scan_box=648,1843,1159,1962 size=700x163
2026-12-03 18:09:20 UTC  CROP  X01 X01_c01.jpg scan_box=708,2065,969,2149 size=700x225 on=G04
2026-12-03 18:10:09 UTC  CROP  X02 X02_c01.jpg scan_box=553,468,627,514 size=700x435 on=G01
2026-12-03 18:10:28 UTC  READINGS  places=7 letters=7 seen_sha256=d07abf124d4dcf6bbbd8c6afc5a29117c6e4f7e95243ea0452808a0fea6183ef
2026-12-03 18:12:10 UTC  CROP  P06 P06_c02.jpg scan_box=1055,267,1278,361 size=700x295
2026-12-03 18:13:00 UTC  APPLY  places=7 changed=8 page_sha256=e7f75a162570ca675d3cff919f097fe32612cab19f1e190774a9b0b7ca0adaf4 answers_sha256=56121d9c9d79f54510108c8dffa7e11581e6f72aeb8089b2513c4b343164e0be unknown_commands=0
2026-12-03 18:13:00 UTC  DONE  all conditions hold
```
