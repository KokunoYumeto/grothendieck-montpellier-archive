# How the run worked: Q87_07_87_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_07_87_037

Page: cote 87, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:45:39 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=11
2026-12-02 12:47:36 UTC  CROP  P02 P02_c01.jpg scan_box=437,164,525,246 size=700x652
2026-12-02 12:47:36 UTC  CROP  P03 P03_c01.jpg scan_box=1343,187,1428,253 size=700x544
2026-12-02 12:47:37 UTC  CROP  P04 P04_c01.jpg scan_box=248,261,333,335 size=700x609
2026-12-02 12:47:37 UTC  CROP  P05 P05_c01.jpg scan_box=1153,253,1257,330 size=700x518
2026-12-02 12:47:37 UTC  CROP  P06 P06_c01.jpg scan_box=1248,262,1341,339 size=700x580
2026-12-02 12:47:37 UTC  CROP  P07 P07_c01.jpg scan_box=980,326,1122,421 size=700x468
2026-12-02 12:47:38 UTC  CROP  P08 P08_c01.jpg scan_box=593,460,966,537 size=700x145
2026-12-02 12:47:38 UTC  CROP  P09 P09_c01.jpg scan_box=256,673,403,743 size=700x333
2026-12-02 12:47:38 UTC  CROP  P10 P10_c01.jpg scan_box=922,599,1141,716 size=700x374
2026-12-02 12:47:38 UTC  CROP  P12 P12_c01.jpg scan_box=33,637,308,885 size=700x631
2026-12-02 12:49:06 UTC  READINGS  places=10 letters=19 seen_sha256=98ebe6406b68451a18b6c85f7151479c4fcba981ce0271ebef72ae6775b331cc
2026-12-02 12:49:41 UTC  CROP  P12 P12_c02.jpg scan_box=31,807,145,887 size=700x491
2026-12-02 12:50:41 UTC  CROP  P12 P12_c03.jpg scan_box=35,851,120,919 size=700x560 on=page.jpg
2026-12-02 12:51:29 UTC  CROP  P07 P07_c02.jpg scan_box=646,259,753,326 size=700x438 on=G01
2026-12-02 12:53:53 UTC  APPLY  places=10 changed=3 page_sha256=49af2ac894f569b12892fd7edba9767630fd6a6cb2fe8f979b3d75c9d94bbce3 answers_sha256=ab3ec6db68e8dadcebb5193e1f934d8843d06ffb2a11b242179626a4bb594e09 unknown_commands=0
2026-12-02 12:53:53 UTC  DONE  all conditions hold
2026-12-02 13:30:08 UTC  DONE  all conditions hold
```
