# How the run worked: Q12s_02_12_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_02_12_029

Page: cote 12, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 15:59:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |

| decided by | places |
|---|---|
| PLAIN | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:05 UTC  PLACES  places=2 pictures=4 his=0 placed_by_map=12
2026-12-02 15:56:43 UTC  CROP  P05 P05_c01.jpg scan_box=786,613,979,691 size=700x283
2026-12-02 15:56:44 UTC  CROP  X01 X01_c01.jpg scan_box=694,1384,888,1493 size=700x393 on=G03
2026-12-02 15:56:44 UTC  CROP  P14 P14_c01.jpg scan_box=15,2027,152,2142 size=700x588
2026-12-02 15:57:36 UTC  CROP  X01 X01_c02.jpg scan_box=1155,1398,1475,1492 size=700x206 on=G03
2026-12-02 15:58:23 UTC  READINGS  places=2 letters=3 seen_sha256=85097934af9971b9593fa616dc3eff99ba32d15169556f1c6e510ded5018be7f
2026-12-02 15:59:16 UTC  APPLY  places=2 changed=2 page_sha256=baee62c0aaeb8f2a1ccc0bf8bddceef1d71beef385a31d84d4995fcf78f461eb answers_sha256=61c640c4670d7eaaa17b24961d36bc99dc00370a5e2a232d38f9d6c202586c9b unknown_commands=0
2026-12-02 15:59:16 UTC  DONE  all conditions hold
```
