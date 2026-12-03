# How the run worked: Q157x5a_22_157-5_636

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_22_157-5_636

Page: cote 157-5, scan 636. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:56 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=7
2026-12-03 15:44:31 UTC  CROP  P01 P01_c01.jpg scan_box=226,94,359,155 size=700x321
2026-12-03 15:44:31 UTC  CROP  P05 P05_c01.jpg scan_box=1407,844,1677,961 size=700x303
2026-12-03 15:44:31 UTC  CROP  P06 P06_c01.jpg scan_box=681,1113,792,1198 size=700x536
2026-12-03 15:44:31 UTC  CROP  P07 P07_c01.jpg scan_box=812,1511,1071,1660 size=700x403
2026-12-03 15:45:01 UTC  READINGS  places=4 letters=4 seen_sha256=cefbef904bdf13dd760c8b7ecf6fc86e8add1154009891e35345b85ce3ebbb8d
2026-12-03 15:46:05 UTC  CROP  P06 P06_c02.jpg scan_box=1023,472,1119,561 size=700x649
2026-12-03 15:46:05 UTC  CROP  P06 P06_c03.jpg scan_box=249,1126,418,1240 size=700x472
2026-12-03 15:46:28 UTC  CROP  P06 P06_c04.jpg scan_box=264,761,408,854 size=700x452
2026-12-03 15:47:09 UTC  APPLY  places=4 changed=4 page_sha256=a8f8aaed0a00ac2031b36c8a96bcd05aa67677104e6a93b8ea51758db2939343 answers_sha256=f9e54c03a988db55553246eeaef5b6aac4c0ff02a5abd73d1e55ff0edccca1aa unknown_commands=0
2026-12-03 15:47:09 UTC  DONE  all conditions hold
```
