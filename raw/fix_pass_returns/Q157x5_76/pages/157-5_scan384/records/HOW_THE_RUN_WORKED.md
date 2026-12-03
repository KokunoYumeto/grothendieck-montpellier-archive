# How the run worked: Q157x5_76_157-5_384

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_76_157-5_384

Page: cote 157-5, scan 384. Written by tools/done.py from out/progress.log, 2026-12-03 19:20:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:14:22 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=18
2026-12-03 19:15:02 UTC  CROP  P01 P01_c01.jpg scan_box=244,93,480,191 size=700x291
2026-12-03 19:15:02 UTC  CROP  P02 P02_c01.jpg scan_box=429,139,702,278 size=700x356
2026-12-03 19:15:02 UTC  CROP  P02 P02_c02.jpg scan_box=689,154,1037,262 size=700x217
2026-12-03 19:15:02 UTC  CROP  P04 P04_c01.jpg scan_box=664,447,946,560 size=700x280
2026-12-03 19:15:02 UTC  CROP  P14 P14_c01.jpg scan_box=384,1938,1180,2045 size=700x94
2026-12-03 19:15:03 UTC  CROP  P14 P14_c02.jpg scan_box=1139,1900,1654,2027 size=700x173
2026-12-03 19:15:03 UTC  CROP  P16 P16_c01.jpg scan_box=789,2011,1081,2086 size=700x180
2026-12-03 19:15:03 UTC  CROP  P17 P17_c01.jpg scan_box=403,2172,661,2271 size=700x269
2026-12-03 19:15:03 UTC  CROP  P17 P17_c02.jpg scan_box=653,2127,1149,2264 size=700x193
2026-12-03 19:16:00 UTC  READINGS  places=6 letters=6 seen_sha256=030321603937a02516305ebff14f02d17766078234bc175cb50b65197a00e1bf
2026-12-03 19:17:58 UTC  CROP  P12 P12_c01.jpg scan_box=645,1517,863,1623 size=700x340 on=G04
2026-12-03 19:17:58 UTC  CROP  X01 X01_c01.jpg scan_box=1482,1587,1659,1717 size=700x514 on=G04
2026-12-03 19:19:38 UTC  APPLY  places=6 changed=3 page_sha256=d9e76eb7c6e03d01b07cdd05dab72b78faeaa402a1eabc99a6d8dd3fd928d265 answers_sha256=40ef0682708a37b6841873ec5b077dddd455576e5b4a1615123cd1bcbf5684a9 unknown_commands=0
2026-12-03 19:19:38 UTC  DONE  all conditions hold
2026-12-03 19:20:31 UTC  DONE  all conditions hold
```
