# How the run worked: Q157x2_34_157-2_169

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_34_157-2_169

Page: cote 157-2, scan 169. Written by tools/done.py from out/progress.log, 2026-12-03 15:51:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:02 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=13
2026-12-03 15:49:44 UTC  CROP  P02 P02_c01.jpg scan_box=534,491,693,548 size=700x251
2026-12-03 15:49:44 UTC  CROP  P04 P04_c01.jpg scan_box=1229,781,1382,851 size=700x320
2026-12-03 15:49:44 UTC  CROP  P05 P05_c01.jpg scan_box=786,1125,1058,1178 size=700x136
2026-12-03 15:49:44 UTC  CROP  P06 P06_c01.jpg scan_box=551,1383,692,1454 size=700x352
2026-12-03 15:49:45 UTC  CROP  P08 P08_c01.jpg scan_box=1280,1419,1439,1492 size=700x321
2026-12-03 15:49:45 UTC  CROP  P09 P09_c01.jpg scan_box=413,1712,741,1790 size=700x166
2026-12-03 15:49:45 UTC  CROP  P10 P10_c01.jpg scan_box=1394,1680,1493,1755 size=700x530
2026-12-03 15:49:46 UTC  CROP  P13 P13_c01.jpg scan_box=504,1962,704,2024 size=700x217
2026-12-03 15:50:43 UTC  READINGS  places=8 letters=8 seen_sha256=6840cfeab2aba85a70e08cf1e2fcbabf7c4adbeaea848be5b202aff90d874dad
2026-12-03 15:51:43 UTC  APPLY  places=8 changed=6 page_sha256=cdbe21d9385c82a3caf882e269421be67fa3879ca423d5166f716175b50559d8 answers_sha256=0d7434f51cc65a578ada968447184c51f8e996806dbc85c545f174747a0d435c unknown_commands=0
2026-12-03 15:51:44 UTC  DONE  all conditions hold
```
