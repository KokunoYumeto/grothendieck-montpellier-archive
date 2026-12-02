# How the run worked: Q119_01_119_243

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_01_119_243

Page: cote 119, scan 243. Written by tools/done.py from out/progress.log, 2026-12-02 19:44:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:31:27 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=8
2026-12-02 19:32:13 UTC  CROP  P01 P01_c01.jpg scan_box=1432,515,1578,572 size=700x273
2026-12-02 19:32:14 UTC  CROP  P03 P03_c01.jpg scan_box=539,664,614,724 size=700x560
2026-12-02 19:32:14 UTC  CROP  P06 P06_c01.jpg scan_box=1433,1144,1600,1199 size=700x231
2026-12-02 19:32:15 UTC  CROP  P07 P07_c01.jpg scan_box=1268,1293,1460,1347 size=700x197
2026-12-02 19:32:16 UTC  CROP  P08 P08_c01.jpg scan_box=1230,1507,1519,1562 size=700x133
2026-12-02 19:32:50 UTC  CROP  P07 P07_c02.jpg scan_box=1281,1300,1332,1336 size=700x494
2026-12-02 19:32:51 UTC  CROP  P07 P07_c03.jpg scan_box=1348,1297,1405,1335 size=700x467
2026-12-02 19:33:38 UTC  READINGS  places=8 letters=16 seen_sha256=586def0c5c23b6ece4425f076ced2dc338500e045616842a6e86e595702b504d
2026-12-02 19:35:32 UTC  APPLY  places=8 changed=3 page_sha256=e464814c1372fe07a041892a390ead3869032f84a2d81529b87a3051e43b5638 answers_sha256=f56cb5b0c68978999da09dbe402087ef742b49eb3345522ead0c127fedce84aa unknown_commands=0
2026-12-02 19:35:33 UTC  DONE  all conditions hold
2026-12-02 19:44:31 UTC  DONE  all conditions hold
```
