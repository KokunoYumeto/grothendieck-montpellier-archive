# How the run worked: Q157x1_19_157-1_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_19_157-1_092

Page: cote 157-1, scan 92. Written by tools/done.py from out/progress.log, 2026-12-03 18:13:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:08:48 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=13
2026-12-03 18:09:35 UTC  CROP  P01 P01_c01.jpg scan_box=265,366,443,430 size=700x252
2026-12-03 18:09:36 UTC  CROP  P02 P02_c01.jpg scan_box=611,585,855,705 size=700x344
2026-12-03 18:09:36 UTC  CROP  P04 P04_c01.jpg scan_box=914,1241,1065,1283 size=700x195
2026-12-03 18:09:36 UTC  CROP  P05 P05_c01.jpg scan_box=1209,1245,1448,1337 size=700x269
2026-12-03 18:09:36 UTC  CROP  P08 P08_c01.jpg scan_box=292,1693,617,1779 size=700x185
2026-12-03 18:09:36 UTC  CROP  P09 P09_c01.jpg scan_box=600,1866,703,1926 size=700x408
2026-12-03 18:09:37 UTC  CROP  P10 P10_c01.jpg scan_box=886,1931,1135,2009 size=700x219
2026-12-03 18:09:37 UTC  CROP  P11 P11_c01.jpg scan_box=1204,1988,1658,2099 size=700x171
2026-12-03 18:09:37 UTC  CROP  P12 P12_c01.jpg scan_box=473,2172,656,2281 size=700x417
2026-12-03 18:09:37 UTC  CROP  P14 P14_c01.jpg scan_box=15,1868,518,2200 size=700x462 on=page.jpg
2026-12-03 18:09:37 UTC  CROP  P14 P14_c02.jpg scan_box=422,1605,825,1976 size=700x644 on=page.jpg
2026-12-03 18:10:30 UTC  CROP  P14 P14_c03.jpg scan_box=346,1729,630,2008 size=700x688 on=page.jpg
2026-12-03 18:11:15 UTC  READINGS  places=10 letters=10 seen_sha256=5ebd98fa889b4a75a0e6db8f0f43a7a9bd4d247f04a79b80fa2c90dec9e0a114
2026-12-03 18:13:11 UTC  APPLY  places=10 changed=7 page_sha256=7aeba4663b8323de438b88664d705159e128760d0c8e70643f141c027403b21a answers_sha256=b17eb4bfb4b0af645fa60bce69546af25027e18315887dfa496bd6a7f349bb65 unknown_commands=0
2026-12-03 18:13:11 UTC  DONE  all conditions hold
```
