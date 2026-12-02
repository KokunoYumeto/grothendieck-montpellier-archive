# How the run worked: Q148s_03_148_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_03_148_039

Page: cote 148, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 15:57:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:54:30 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=12
2026-12-02 15:55:09 UTC  CROP  P01 P01_c01.jpg scan_box=664,88,756,151 size=700x479
2026-12-02 15:55:09 UTC  CROP  P06 P06_c01.jpg scan_box=609,166,869,260 size=700x253
2026-12-02 15:55:09 UTC  CROP  P07 P07_c01.jpg scan_box=871,150,1020,285 size=700x634
2026-12-02 15:55:09 UTC  CROP  P08 P08_c01.jpg scan_box=1134,146,1257,288 size=606x700
2026-12-02 15:55:09 UTC  CROP  P08 P08_c02.jpg scan_box=1256,155,1394,288 size=700x675
2026-12-02 15:55:09 UTC  CROP  P09 P09_c01.jpg scan_box=205,354,843,600 size=700x270 on=page.jpg
2026-12-02 15:55:56 UTC  READINGS  places=5 letters=8 seen_sha256=51ad29fb5c7d30411159b12ae379141d5e922a3b648eb4a5da747c603552d89e
2026-12-02 15:56:33 UTC  CROP  P11 P11_c01.jpg scan_box=1054,796,1425,906 size=700x208
2026-12-02 15:57:06 UTC  APPLY  places=5 changed=1 page_sha256=07082439b7198ac3daf544bd1d9c6a65219f379d79b9e4d615030bfc65f2b88e answers_sha256=4101b840919fbe402772de80cb515247c047301eb68ea53d52d61ef55776e870 unknown_commands=0
2026-12-02 15:57:06 UTC  DONE  all conditions hold
```
