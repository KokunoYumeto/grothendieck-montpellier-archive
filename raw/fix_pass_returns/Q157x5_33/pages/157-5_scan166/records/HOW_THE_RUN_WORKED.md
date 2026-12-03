# How the run worked: Q157x5_33_157-5_166

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_33_157-5_166

Page: cote 157-5, scan 166. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P05 (none (G02 x0.69)).

## The log

```
2026-12-03 15:49:01 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=22
2026-12-03 15:50:09 UTC  CROP  P01 P01_c01.jpg scan_box=986,132,1658,324 size=700x200
2026-12-03 15:50:09 UTC  CROP  P02 P02_c01.jpg scan_box=1281,339,1596,441 size=700x227
2026-12-03 15:50:09 UTC  CROP  P18 P18_c01.jpg scan_box=294,2256,449,2311 size=700x248
2026-12-03 15:50:10 UTC  CROP  P19 P19_c01.jpg scan_box=528,2198,674,2311 size=700x542
2026-12-03 15:50:10 UTC  CROP  P22 P22_c01.jpg scan_box=1435,2238,1652,2316 size=700x252
2026-12-03 15:50:10 UTC  CROP  P23 P23_c01.jpg scan_box=964,15,1664,168 size=700x153 on=page.jpg
2026-12-03 15:50:11 UTC  CROP  P24 P24_c01.jpg scan_box=12,7,508,515 size=683x700 on=page.jpg
2026-12-03 15:50:11 UTC  CROP  P25 P25_c01.jpg scan_box=12,1338,504,1722 size=700x546 on=page.jpg
2026-12-03 15:50:45 UTC  CROP  P01 P01_c02.jpg scan_box=1518,271,1649,333 size=700x331
2026-12-03 15:51:12 UTC  READINGS  places=9 letters=9 seen_sha256=e5541add9252e6884492dc410cf50b33b4e301ca4f0661df30139eb57a272fc3
2026-12-03 15:52:50 UTC  CROP  P23 P23_c02.jpg scan_box=12,211,400,519 size=700x556 on=page.jpg
2026-12-03 15:52:50 UTC  CROP  P24 P24_c02.jpg scan_box=1000,47,1656,152 size=700x112 on=page.jpg
2026-12-03 15:54:24 UTC  APPLY  places=9 changed=8 page_sha256=d489b2ff985168d83c3e8c089984b03bd8f4db3fb4b59d1fda2633fe9a4210f0 answers_sha256=202739d3bfb916f871f4379baf9d3ae9911f433ce39e1242ae3f84a18f1730cb unknown_commands=0
2026-12-03 15:54:25 UTC  DONE  all conditions hold
```
