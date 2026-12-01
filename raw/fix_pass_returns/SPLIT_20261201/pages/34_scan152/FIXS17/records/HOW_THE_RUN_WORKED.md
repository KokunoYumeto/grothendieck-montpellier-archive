# How the run worked: FIXS17_34_152

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS17_34_152

Page: cote 34, scan 152. Written by tools/done.py from out/progress.log, 2026-12-01 15:16:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:14:29 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=6
2026-12-01 15:14:44 UTC  CROP  P01 P01_c01.jpg scan_box=221,42,548,110 size=700x146
2026-12-01 15:14:44 UTC  CROP  P11 P11_c01.jpg scan_box=501,611,708,708 size=700x328
2026-12-01 15:14:44 UTC  CROP  P13 P13_c01.jpg scan_box=1163,871,1417,1005 size=700x369
2026-12-01 15:14:44 UTC  CROP  P20 P20_c01.jpg scan_box=531,1343,887,1507 size=700x322
2026-12-01 15:14:44 UTC  CROP  P26 P26_c01.jpg scan_box=518,1879,693,1958 size=700x316
2026-12-01 15:14:44 UTC  CROP  P27 P27_c01.jpg scan_box=928,1857,1287,1927 size=700x136
2026-12-01 15:15:12 UTC  READINGS  places=6 letters=10 seen_sha256=afdb31cff414e84bee943ef5e8be75dc8ba1771d275046ed8dcc71e773b07936
2026-12-01 15:15:48 UTC  CROP  P26 P26_c02.jpg scan_box=584,1878,857,1991 size=700x290 on=G05
2026-12-01 15:15:48 UTC  CROP  P13 P13_c02.jpg scan_box=1209,885,1293,926 size=700x342 on=G03
2026-12-01 15:16:20 UTC  APPLY  places=6 changed=2 page_sha256=e6555574044b19b8917284b75e630548bfbd7b59a6611c361e01a07145f36d53 answers_sha256=fa4374401d67cf4e5cefb23b6359f7bcd01004f576a21d28de9b420c6816c7dc unknown_commands=0
2026-12-01 15:16:23 UTC  DONE  all conditions hold
```
