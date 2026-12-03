# How the run worked: Q157x5_49_157-5_246

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_49_157-5_246

Page: cote 157-5, scan 246. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:01 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=20
2026-12-03 15:43:07 UTC  CROP  P01 P01_c01.jpg scan_box=662,73,876,203 size=700x425
2026-12-03 15:43:07 UTC  CROP  P02 P02_c01.jpg scan_box=1175,95,1397,164 size=700x218
2026-12-03 15:43:08 UTC  CROP  P08 P08_c01.jpg scan_box=796,657,966,732 size=700x309
2026-12-03 15:43:08 UTC  CROP  P11 P11_c01.jpg scan_box=235,1042,361,1149 size=700x594 on=G04
2026-12-03 15:43:08 UTC  CROP  P12 P12_c01.jpg scan_box=722,1009,955,1144 size=700x406 on=G04
2026-12-03 15:43:08 UTC  CROP  P15 P15_c01.jpg scan_box=1018,1320,1154,1411 size=700x468 on=G04
2026-12-03 15:43:09 UTC  CROP  P18 P18_c01.jpg scan_box=638,2192,869,2275 size=700x252
2026-12-03 15:43:09 UTC  CROP  P19 P19_c01.jpg scan_box=1010,2258,1180,2324 size=700x272
2026-12-03 15:43:09 UTC  CROP  P21 P21_c01.jpg scan_box=1250,504,1667,593 size=700x149 on=G02
2026-12-03 15:43:09 UTC  CROP  P21 P21_c02.jpg scan_box=704,617,1192,689 size=700x103 on=G02
2026-12-03 15:43:10 UTC  CROP  X01 X01_c01.jpg scan_box=576,1894,902,2104 size=700x451 on=G04
2026-12-03 15:44:31 UTC  READINGS  places=9 letters=9 seen_sha256=87b165f569638b5c0de809088ad1d00fb2ccf7605a91a90a0798cde4954c7ddc
2026-12-03 15:45:36 UTC  CROP  P08 P08_c02.jpg scan_box=885,605,1013,728 size=700x673 on=G02
2026-12-03 15:47:19 UTC  APPLY  places=9 changed=6 page_sha256=3f7e1b5bfac03ab088a736a603ffc639269e0b5c9b037d7b3b5f32871bdcc5e6 answers_sha256=98c165c61c664185740b4a3193d41bd0f96fbaeb70f0ebb46f671837eca0ed6a unknown_commands=0
2026-12-03 15:47:19 UTC  DONE  all conditions hold
```
