# How the run worked: Q149s_08_149_124

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_08_149_124

Page: cote 149, scan 124. Written by tools/done.py from out/progress.log, 2026-12-02 16:31:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 4 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:05:54 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=12
2026-12-02 16:23:27 UTC  CROP  P01 P01_c01.jpg scan_box=356,88,438,163 size=700x640
2026-12-02 16:23:27 UTC  CROP  P02 P02_c01.jpg scan_box=847,72,937,167 size=663x700
2026-12-02 16:23:27 UTC  CROP  P03 P03_c01.jpg scan_box=1139,83,1220,170 size=652x700
2026-12-02 16:23:27 UTC  CROP  P04 P04_c01.jpg scan_box=730,235,808,293 size=700x521
2026-12-02 16:23:27 UTC  CROP  P05 P05_c01.jpg scan_box=1209,323,1345,428 size=700x540
2026-12-02 16:23:28 UTC  CROP  P06 P06_c01.jpg scan_box=342,502,465,581 size=700x450
2026-12-02 16:23:28 UTC  CROP  P08 P08_c01.jpg scan_box=1203,1697,1376,1841 size=700x583 on=G02
2026-12-02 16:23:28 UTC  CROP  P11 P11_c01.jpg scan_box=1134,1974,1304,2081 size=700x441 on=G03
2026-12-02 16:23:28 UTC  CROP  X01 X01_c01.jpg scan_box=1331,90,1615,181 size=700x224 on=G01
2026-12-02 16:23:28 UTC  CROP  X02 X02_c01.jpg scan_box=315,2031,448,2108 size=700x405 on=G03
2026-12-02 16:24:26 UTC  READINGS  places=8 letters=15 seen_sha256=f508d963062d2ac015f48c5cf467c9eeaab0a9facbead7365239834e2b4ec103
2026-12-02 16:26:05 UTC  APPLY  places=8 changed=1 page_sha256=d2fd669f501d63c4d5ab6da64933ab7964d95efe254dc08a846d618245ba9f7a answers_sha256=a233cb05624e7cb111ac972431008071cf44a8f1c3b9e8c9629ec49c9f909f36 unknown_commands=0
2026-12-02 16:26:05 UTC  DONE  all conditions hold
2026-12-02 16:31:58 UTC  DONE  all conditions hold
```
