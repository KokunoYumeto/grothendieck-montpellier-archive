# How the run worked: Q57_32_57_228

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_32_57_228

Page: cote 57, scan 228. Written by tools/done.py from out/progress.log, 2026-12-03 18:14:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:11:36 UTC  PLACES  places=4 pictures=6 his=0 placed_by_map=11
2026-12-03 18:12:11 UTC  CROP  P04 P04_c01.jpg scan_box=266,756,354,812 size=700x445
2026-12-03 18:12:11 UTC  CROP  P05 P05_c01.jpg scan_box=1438,760,1566,820 size=700x328
2026-12-03 18:12:11 UTC  CROP  P07 P07_c01.jpg scan_box=1277,1198,1410,1254 size=700x295
2026-12-03 18:12:11 UTC  CROP  P11 P11_c01.jpg scan_box=700,1853,865,1909 size=700x238
2026-12-03 18:12:43 UTC  CROP  X01 X01_c01.jpg scan_box=859,894,931,958 size=700x622 on=G02
2026-12-03 18:12:55 UTC  READINGS  places=4 letters=8 seen_sha256=cbd7829058c236eae933bc25a08a7c3d01b0afa2e0d3329b6c9bef5a56afd839
2026-12-03 18:14:21 UTC  APPLY  places=4 changed=3 page_sha256=5ca57f9a0ee1c2793482ded5856a24c1bb3ddb9c9f8723006499f1777fd00a76 answers_sha256=cacfc3500b041754d57f0ef58e476878cefc83a5b2f34f2e91a2819ca2b06f8b unknown_commands=0
2026-12-03 18:14:22 UTC  DONE  all conditions hold
```
