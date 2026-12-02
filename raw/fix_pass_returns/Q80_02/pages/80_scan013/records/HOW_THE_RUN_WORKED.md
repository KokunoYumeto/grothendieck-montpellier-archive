# How the run worked: Q80_02_80_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_02_80_013

Page: cote 80, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| PLAIN | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:35:44 UTC  PLACES  places=10 pictures=1 his=0 placed_by_map=0
2026-12-02 09:36:13 UTC  CROP  P01 P01_c01.jpg scan_box=216,309,287,380 size=700x700 on=page.jpg
2026-12-02 09:36:13 UTC  CROP  P03 P03_c01.jpg scan_box=401,344,488,429 size=700x684 on=page.jpg
2026-12-02 09:36:13 UTC  CROP  P05 P05_c01.jpg scan_box=504,255,567,329 size=596x700 on=page.jpg
2026-12-02 09:36:14 UTC  CROP  P06 P06_c01.jpg scan_box=547,393,640,491 size=664x700 on=page.jpg
2026-12-02 09:36:14 UTC  CROP  P07 P07_c01.jpg scan_box=653,523,719,595 size=642x700 on=page.jpg
2026-12-02 09:36:14 UTC  CROP  P08 P08_c01.jpg scan_box=550,616,634,714 size=600x700 on=page.jpg
2026-12-02 09:36:14 UTC  CROP  P09 P09_c01.jpg scan_box=515,781,575,853 size=583x700 on=page.jpg
2026-12-02 09:36:14 UTC  CROP  P10 P10_c01.jpg scan_box=368,681,453,779 size=607x700 on=page.jpg
2026-12-02 09:36:14 UTC  CROP  P11 P11_c01.jpg scan_box=187,727,260,798 size=700x681 on=page.jpg
2026-12-02 09:36:15 UTC  CROP  P12 P12_c01.jpg scan_box=271,491,355,608 size=503x700 on=page.jpg
2026-12-02 09:36:56 UTC  READINGS  places=10 letters=20 seen_sha256=66bef8d4dbafeed37ddf49cad20ad471c299b979de42b314e69d8d3e977578be
2026-12-02 09:45:38 UTC  APPLY  places=10 changed=1 page_sha256=afe3d091172eca95faa2a2b9b55b469d2136b6845e5295a613bc59a4d79bab94 answers_sha256=b0f5c132bc2b47f2e0c246f80bd8c35a9c47ce3c8ec9d1022443ef47f7aad996 unknown_commands=0
2026-12-02 09:45:38 UTC  DONE  all conditions hold
2026-12-02 09:51:45 UTC  DONE  all conditions hold
```
