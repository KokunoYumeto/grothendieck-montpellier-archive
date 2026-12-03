# How the run worked: Q157x5a_07_157-5_561

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_07_157-5_561

Page: cote 157-5, scan 561. Written by tools/done.py from out/progress.log, 2026-12-03 17:07:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 4 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:05:18 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=11
2026-12-03 17:05:58 UTC  CROP  P02 P02_c01.jpg scan_box=237,438,651,545 size=700x181
2026-12-03 17:05:59 UTC  CROP  P05 P05_c01.jpg scan_box=250,1749,359,1843 size=700x604
2026-12-03 17:05:59 UTC  CROP  P11 P11_c01.jpg scan_box=1189,2260,1352,2340 size=700x344
2026-12-03 17:05:59 UTC  CROP  P12 P12_c01.jpg scan_box=15,31,331,359 size=674x700 on=page.jpg
2026-12-03 17:06:42 UTC  READINGS  places=4 letters=4 seen_sha256=7188721a979f87cefa9d7e13807b5fd3cd0e596fcdc1a97c381cb2433d4dde34
2026-12-03 17:07:12 UTC  CROP  P06 P06_c01.jpg scan_box=563,1854,1435,1987 size=700x107 on=G03
2026-12-03 17:07:13 UTC  CROP  X01 X01_c01.jpg scan_box=610,610,1177,734 size=700x153 on=page.jpg
2026-12-03 17:07:36 UTC  APPLY  places=4 changed=4 page_sha256=3fa6bd6751f2c751a51e971c207c3654c3a43783e0c616b1ef30cc35d38b2255 answers_sha256=b8aa467425c7ff591637f38950adecb044c0ecb3f25107a50fb3a000efbf2ebe unknown_commands=0
2026-12-03 17:07:36 UTC  DONE  all conditions hold
```
