# How the run worked: Q157x4_12_157-4_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_12_157-4_060

Page: cote 157-4, scan 60. Written by tools/done.py from out/progress.log, 2026-12-03 16:21:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:59:01 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=18
2026-12-03 16:00:02 UTC  CROP  P04 P04_c01.jpg scan_box=638,450,909,580 size=700x336
2026-12-03 16:00:02 UTC  CROP  P05 P05_c01.jpg scan_box=907,500,1148,652 size=700x441
2026-12-03 16:00:02 UTC  CROP  P06 P06_c01.jpg scan_box=397,835,615,936 size=700x324
2026-12-03 16:00:02 UTC  CROP  P07 P07_c01.jpg scan_box=1030,778,1165,866 size=700x456
2026-12-03 16:00:02 UTC  CROP  P10 P10_c01.jpg scan_box=953,1033,1353,1163 size=700x228
2026-12-03 16:00:03 UTC  CROP  P11 P11_c01.jpg scan_box=1425,1227,1517,1300 size=700x555
2026-12-03 16:00:03 UTC  CROP  P13 P13_c01.jpg scan_box=506,1646,629,1717 size=700x404
2026-12-03 16:00:03 UTC  CROP  P19 P19_c01.jpg scan_box=9,1036,454,1698 size=471x700
2026-12-03 16:02:34 UTC  CROP  P19 P19_c02.jpg scan_box=268,1023,523,1236 size=700x585
2026-12-03 16:02:35 UTC  CROP  P19 P19_c03.jpg scan_box=135,1448,221,1550 size=590x700
2026-12-03 16:03:21 UTC  READINGS  places=8 letters=8 seen_sha256=c935e159eb84cb99887609da31fe1cec3df3add5d70269d08dc70f939cd48732
2026-12-03 16:08:06 UTC  APPLY  places=8 changed=7 page_sha256=36d9c11884c4f8bc7463ad935d26d3f119cd002b233fa11cb87ef98192c05a27 answers_sha256=3f4048a3b5e513a3a25e3bdbfda080ce6a0c39a9c9fc075de4c59a1e1c82ede6 unknown_commands=0
2026-12-03 16:08:06 UTC  DONE  all conditions hold
2026-12-03 16:21:51 UTC  DONE  all conditions hold
```
