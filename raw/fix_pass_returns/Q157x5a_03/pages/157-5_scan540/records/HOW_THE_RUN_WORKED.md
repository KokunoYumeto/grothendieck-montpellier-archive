# How the run worked: Q157x5a_03_157-5_540

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_03_157-5_540

Page: cote 157-5, scan 540. Written by tools/done.py from out/progress.log, 2026-12-03 17:29:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:24:33 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=19
2026-12-03 17:25:19 UTC  CROP  P01 P01_c01.jpg scan_box=1104,69,1505,193 size=700x216
2026-12-03 17:25:21 UTC  CROP  P08 P08_c01.jpg scan_box=1050,491,1406,636 size=700x285
2026-12-03 17:25:22 UTC  CROP  P14 P14_c01.jpg scan_box=1004,1729,1294,1897 size=700x406
2026-12-03 17:25:23 UTC  CROP  P19 P19_c01.jpg scan_box=753,2257,1016,2353 size=700x256
2026-12-03 17:26:19 UTC  READINGS  places=4 letters=4 seen_sha256=3ceff5546a75c3e89a17711f1c10b6176701b1d39424b9f1905d728fc59d0690
2026-12-03 17:27:53 UTC  CROP  X02 X02_c01.jpg scan_box=917,778,1010,1022 size=267x700 on=G02
2026-12-03 17:27:54 UTC  CROP  X02 X02_c02.jpg scan_box=939,1144,1018,1196 size=700x461 on=G02
2026-12-03 17:27:55 UTC  CROP  X01 X01_c01.jpg scan_box=1069,498,1196,562 size=700x353 on=G01
2026-12-03 17:27:56 UTC  CROP  X03 X03_c01.jpg scan_box=975,1590,1216,1677 size=700x253 on=G04
2026-12-03 17:29:31 UTC  APPLY  places=4 changed=6 page_sha256=ce62f30b19303ac7037bd0fff7693c1008fdcb4166974eb5d95d788c4c33f9cb answers_sha256=fa73ce9b9c06da90f24366f97464702dbf3b5762b9d4dcaba28c6c92696871cf unknown_commands=0
2026-12-03 17:29:31 UTC  DONE  all conditions hold
```
