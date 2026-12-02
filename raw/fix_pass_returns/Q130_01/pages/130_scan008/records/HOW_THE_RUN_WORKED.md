# How the run worked: Q130_01_130_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_01_130_008

Page: cote 130, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 12:54:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 6 |

| confidence | places |
|---|---|
| high | 7 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:46:19 UTC  PLACES  places=7 pictures=1 his=0 placed_by_map=6
2026-12-02 12:47:23 UTC  CROP  P01 P01_c01.jpg scan_box=1442,26,1636,190 size=700x592 on=page.jpg
2026-12-02 12:47:24 UTC  CROP  P02 P02_c01.jpg scan_box=657,231,745,284 size=700x422
2026-12-02 12:47:24 UTC  CROP  P03 P03_c01.jpg scan_box=794,232,945,283 size=700x236
2026-12-02 12:47:24 UTC  CROP  P04 P04_c01.jpg scan_box=987,233,1120,282 size=700x258
2026-12-02 12:47:24 UTC  CROP  P05 P05_c01.jpg scan_box=656,361,812,414 size=700x238
2026-12-02 12:47:24 UTC  CROP  P06 P06_c01.jpg scan_box=855,359,993,414 size=700x279
2026-12-02 12:47:25 UTC  CROP  P07 P07_c01.jpg scan_box=98,91,624,578 size=700x648 on=page.jpg
2026-12-02 12:47:25 UTC  CROP  P07 P07_c02.jpg scan_box=502,45,959,422 size=700x577 on=page.jpg
2026-12-02 12:48:20 UTC  READINGS  places=7 letters=14 seen_sha256=36eb7c1314758afe6183a9234348d6b2bf242883cfb5ec43be6ad31bddb8ed0a
2026-12-02 12:49:26 UTC  CROP  P07 P07_c03.jpg scan_box=125,197,312,353 size=700x584 on=G01
2026-12-02 12:50:46 UTC  APPLY  places=7 changed=3 page_sha256=3b597aad166ce4f4e91ae1b2b3477aa420eaa57c25e84dbaf3caa84ccb0d6717 answers_sha256=85573e2b21752993234c1f18631f25c0bc0b8850f015af672b66d090e3e53461 unknown_commands=1
2026-12-02 12:50:47 UTC  DONE  all conditions hold
2026-12-02 12:52:41 UTC  APPLY  places=7 changed=2 page_sha256=b3663176d635204a1a6c206ec55107ab65e920c8a515851c86c87772644b7d42 answers_sha256=3fe718ed2d5287f3538597c84ea4475ca072579872aec8ec554918e201457ccc unknown_commands=0
2026-12-02 12:52:41 UTC  DONE  all conditions hold
2026-12-02 12:54:01 UTC  DONE  all conditions hold
```
