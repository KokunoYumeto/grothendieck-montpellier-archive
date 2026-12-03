# How the run worked: Q157x4_28_157-4_140

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_28_157-4_140

Page: cote 157-4, scan 140. Written by tools/done.py from out/progress.log, 2026-12-03 15:50:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:47 UTC  PLACES  places=3 pictures=6 his=0 placed_by_map=14
2026-12-03 15:47:30 UTC  CROP  P07 P07_c01.jpg scan_box=267,1420,761,1507 size=700x123 on=G04
2026-12-03 15:47:31 UTC  CROP  P07 P07_c02.jpg scan_box=995,1226,1373,1305 size=700x146
2026-12-03 15:47:31 UTC  CROP  P09 P09_c01.jpg scan_box=750,1651,943,1886 size=575x700
2026-12-03 15:47:31 UTC  CROP  P09 P09_c02.jpg scan_box=1240,1803,1661,1956 size=700x254
2026-12-03 15:47:31 UTC  CROP  P11 P11_c01.jpg scan_box=1239,1986,1540,2059 size=700x170
2026-12-03 15:48:40 UTC  READINGS  places=3 letters=3 seen_sha256=9eb851b3415145cd791ce42ef4d9f64203f4c006a0365376864d0dae8e1683ed
2026-12-03 15:49:22 UTC  CROP  P07 P07_c03.jpg scan_box=526,1361,795,1429 size=700x177 on=G04
2026-12-03 15:50:16 UTC  APPLY  places=3 changed=3 page_sha256=d074e763bb2423aa2e61c06572d20b7840887700c4f9f20753cbd32c6a3718f1 answers_sha256=343086c48a0404f2deb022be6fbdb20b59daeada9e0410c5c367abbd9a8774e4 unknown_commands=0
2026-12-03 15:50:17 UTC  DONE  all conditions hold
```
