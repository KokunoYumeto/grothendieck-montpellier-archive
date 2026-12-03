# How the run worked: Q157x2_79_157-2_393

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_79_157-2_393

Page: cote 157-2, scan 393. Written by tools/done.py from out/progress.log, 2026-12-03 16:45:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:38:59 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=18
2026-12-03 16:40:04 UTC  CROP  P02 P02_c01.jpg scan_box=906,363,1010,438 size=700x505
2026-12-03 16:40:04 UTC  CROP  P07 P07_c01.jpg scan_box=1246,853,1394,926 size=700x345
2026-12-03 16:40:04 UTC  CROP  P08 P08_c01.jpg scan_box=1200,950,1412,1024 size=700x244
2026-12-03 16:40:04 UTC  CROP  P11 P11_c01.jpg scan_box=570,1475,732,1558 size=700x359
2026-12-03 16:40:05 UTC  CROP  P13 P13_c01.jpg scan_box=485,1636,716,1763 size=700x385
2026-12-03 16:40:05 UTC  CROP  P17 P17_c01.jpg scan_box=1400,1907,1651,1987 size=700x223
2026-12-03 16:40:05 UTC  CROP  P18 P18_c01.jpg scan_box=929,2111,1113,2227 size=700x441
2026-12-03 16:41:58 UTC  READINGS  places=7 letters=7 seen_sha256=3667700ee308d73c940805f5742eb3683712cec29d4159854d534aeb0688b9dd
2026-12-03 16:43:29 UTC  CROP  P18 P18_c02.jpg scan_box=767,2108,953,2231 size=700x463
2026-12-03 16:43:29 UTC  CROP  P01 P01_c01.jpg scan_box=1328,15,1660,124 size=700x230 on=page.jpg
2026-12-03 16:43:29 UTC  CROP  X01 X01_c01.jpg scan_box=954,593,1217,660 size=700x178 on=G02
2026-12-03 16:45:17 UTC  APPLY  places=7 changed=5 page_sha256=ff773683a9298268417362bdbfb6d69d4c67977e0f760f2d609f8324fb1e78b9 answers_sha256=c024288954dd7af8a1c14d51aba6961c626293b308c896b63a043c4a9c581aab unknown_commands=0
2026-12-03 16:45:17 UTC  DONE  all conditions hold
```
