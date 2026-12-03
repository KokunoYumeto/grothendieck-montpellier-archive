# How the run worked: Q157x5_72_157-5_362

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_72_157-5_362

Page: cote 157-5, scan 362. Written by tools/done.py from out/progress.log, 2026-12-03 18:23:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:19:15 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=19
2026-12-03 18:20:05 UTC  CROP  P01 P01_c01.jpg scan_box=524,105,602,205 size=546x700
2026-12-03 18:20:05 UTC  CROP  P09 P09_c01.jpg scan_box=304,945,418,1006 size=700x375
2026-12-03 18:20:05 UTC  CROP  P10 P10_c01.jpg scan_box=410,1060,522,1135 size=700x469
2026-12-03 18:20:06 UTC  CROP  P14 P14_c01.jpg scan_box=582,1701,658,1793 size=578x700
2026-12-03 18:20:06 UTC  CROP  P17 P17_c01.jpg scan_box=1112,1920,1652,2059 size=700x180
2026-12-03 18:20:06 UTC  CROP  P17 P17_c02.jpg scan_box=438,2137,722,2226 size=700x219
2026-12-03 18:20:06 UTC  CROP  P19 P19_c01.jpg scan_box=1421,2143,1624,2240 size=700x334
2026-12-03 18:21:09 UTC  READINGS  places=6 letters=6 seen_sha256=fdb0d77a52c90793b21c82bd0fb4d0e5efcd39845a6e034139dc223476e5651f
2026-12-03 18:22:33 UTC  CROP  P17 P17_c03.jpg scan_box=257,2181,397,2250 size=700x345
2026-12-03 18:23:42 UTC  APPLY  places=6 changed=6 page_sha256=6c273c33d39b88fd565e21e1f4b55d0e8f6dde4a0ad12e99e98939753408a9bd answers_sha256=9e7e44086ac634f65334af8278548d6a29c44d92701c2604f43b83f0c83dbfb7 unknown_commands=0
2026-12-03 18:23:42 UTC  DONE  all conditions hold
```
