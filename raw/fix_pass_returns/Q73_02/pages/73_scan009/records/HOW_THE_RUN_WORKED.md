# How the run worked: Q73_02_73_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_02_73_009

Page: cote 73, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:43:00 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=5
2026-12-02 12:44:18 UTC  CROP  P01 P01_c01.jpg scan_box=397,196,820,305 size=700x180
2026-12-02 12:44:18 UTC  CROP  P01 P01_c02.jpg scan_box=302,523,737,623 size=700x161
2026-12-02 12:44:18 UTC  CROP  P02 P02_c01.jpg scan_box=351,1266,682,1432 size=700x351
2026-12-02 12:44:19 UTC  CROP  P03 P03_c01.jpg scan_box=1067,1052,1287,1341 size=533x700 on=G02
2026-12-02 12:44:19 UTC  CROP  P04 P04_c01.jpg scan_box=1202,1678,1678,1890 size=700x312 on=G05
2026-12-02 12:44:19 UTC  CROP  P04 P04_c02.jpg scan_box=454,1598,1075,1738 size=700x158 on=G05
2026-12-02 12:44:19 UTC  CROP  P05 P05_c01.jpg scan_box=287,2002,712,2311 size=700x509
2026-12-02 12:44:19 UTC  CROP  P06 P06_c01.jpg scan_box=1460,1919,1676,2355 size=347x700
2026-12-02 12:46:48 UTC  READINGS  places=6 letters=11 seen_sha256=cf188d596b78a1f219e87ba9904dbe46d98e0333bb2f44387b7d05475660ccf3
2026-12-02 12:48:21 UTC  CROP  P03 P03_c02.jpg scan_box=1362,1068,1498,1168 size=700x515 on=G02
2026-12-02 12:50:57 UTC  APPLY  places=6 changed=5 page_sha256=b83949d59eda8f3d0fa35a866b3dbab5b860544ca200559ebe63cefdc65459c0 answers_sha256=abf8b7a50b831c663c1b3f03ba29226d1a3d7a75e30355900aff921590957c04 unknown_commands=0
2026-12-02 12:50:57 UTC  DONE  all conditions hold
2026-12-02 13:27:10 UTC  DONE  all conditions hold
```
