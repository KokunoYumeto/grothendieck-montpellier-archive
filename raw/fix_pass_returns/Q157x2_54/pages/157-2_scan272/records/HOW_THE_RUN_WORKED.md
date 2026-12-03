# How the run worked: Q157x2_54_157-2_272

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_54_157-2_272

Page: cote 157-2, scan 272. Written by tools/done.py from out/progress.log, 2026-12-03 16:08:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:00:12 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=33
2026-12-03 16:01:07 UTC  CROP  P01 P01_c01.jpg scan_box=289,71,682,173 size=700x182
2026-12-03 16:01:08 UTC  CROP  P02 P02_c01.jpg scan_box=1297,299,1434,376 size=700x393
2026-12-03 16:01:08 UTC  CROP  P03 P03_c01.jpg scan_box=559,426,697,474 size=700x243
2026-12-03 16:01:09 UTC  CROP  P04 P04_c01.jpg scan_box=863,399,998,481 size=700x425
2026-12-03 16:01:09 UTC  CROP  P07 P07_c01.jpg scan_box=863,778,1421,876 size=700x123
2026-12-03 16:01:10 UTC  CROP  P11 P11_c01.jpg scan_box=1141,1102,1651,1192 size=700x124
2026-12-03 16:01:10 UTC  CROP  P12 P12_c01.jpg scan_box=1200,1337,1397,1403 size=700x235
2026-12-03 16:01:11 UTC  CROP  P13 P13_c01.jpg scan_box=219,1469,517,1557 size=700x207
2026-12-03 16:01:11 UTC  CROP  P16 P16_c01.jpg scan_box=610,1656,864,1747 size=700x251
2026-12-03 16:01:12 UTC  CROP  P17 P17_c01.jpg scan_box=607,1747,704,1858 size=612x700
2026-12-03 16:01:12 UTC  CROP  P20 P20_c01.jpg scan_box=1202,1800,1419,1880 size=700x258
2026-12-03 16:01:13 UTC  CROP  P33 P33_c01.jpg scan_box=1578,2208,1665,2293 size=700x684
2026-12-03 16:01:13 UTC  CROP  P34 P34_c01.jpg scan_box=16,1646,230,1861 size=697x700
2026-12-03 16:02:44 UTC  CROP  P34 P34_c02.jpg scan_box=7,1503,459,1882 size=700x587 on=page.jpg
2026-12-03 16:02:45 UTC  CROP  P11 P11_c02.jpg scan_box=595,1138,759,1232 size=700x401
2026-12-03 16:02:45 UTC  CROP  P10 P10_c01.jpg scan_box=1103,911,1321,968 size=700x183
2026-12-03 16:04:34 UTC  READINGS  places=13 letters=13 seen_sha256=2f88399347e565b07f07edb56a7e9230584417bfba0eafa7f788c4c1b3bc466c
2026-12-03 16:08:23 UTC  APPLY  places=13 changed=11 page_sha256=bbdbb3e3ca403c91b1c5c77cd2b8bbee2fcb36ec4389c6d64de1e885c2c347db answers_sha256=310b7ec514d6c57b4c78ea1950a0ba336952565da6e6a2081641279cb348cfca unknown_commands=0
2026-12-03 16:08:23 UTC  DONE  all conditions hold
2026-12-03 16:08:48 UTC  DONE  all conditions hold
```
