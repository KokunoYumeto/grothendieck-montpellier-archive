# How the run worked: Q157x3_02_157-3_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_02_157-3_009

Page: cote 157-3, scan 9. Written by tools/done.py from out/progress.log, 2026-12-03 18:48:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:45:12 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=14
2026-12-03 18:46:08 UTC  CROP  P02 P02_c01.jpg scan_box=1330,234,1664,326 size=700x193
2026-12-03 18:46:08 UTC  CROP  P02 P02_c02.jpg scan_box=1331,318,1667,442 size=700x258
2026-12-03 18:46:09 UTC  CROP  P03 P03_c01.jpg scan_box=1567,502,1669,590 size=700x604
2026-12-03 18:46:09 UTC  CROP  P04 P04_c01.jpg scan_box=611,630,1151,783 size=700x198
2026-12-03 18:46:09 UTC  CROP  P04 P04_c02.jpg scan_box=1146,651,1655,743 size=700x127
2026-12-03 18:46:09 UTC  CROP  P07 P07_c01.jpg scan_box=541,1536,1177,1718 size=700x200
2026-12-03 18:46:09 UTC  CROP  P10 P10_c01.jpg scan_box=484,1882,599,1947 size=700x396 on=G04
2026-12-03 18:46:09 UTC  CROP  P11 P11_c01.jpg scan_box=750,1925,944,2005 size=700x289 on=G04
2026-12-03 18:46:44 UTC  CROP  P07 P07_c02.jpg scan_box=614,1629,703,1706 size=700x606
2026-12-03 18:47:13 UTC  READINGS  places=6 letters=6 seen_sha256=dd08cf806cbe9187b0e412e9b35bb8799525d95072a0a57d2cb9bc6a1fe29b24
2026-12-03 18:48:16 UTC  APPLY  places=6 changed=6 page_sha256=dd8300999e998822a4f02816638dc675c88af6fbacb4dc43bee1d1e8d4a27818 answers_sha256=ebfcfa0bfc8714d0189ca5bfc09a962db572e03f8f0230f0e6e8b5929503fee2 unknown_commands=0
2026-12-03 18:48:16 UTC  DONE-NOT-YET  1 missing
2026-12-03 18:48:27 UTC  CROP  X01 X01_c01.jpg scan_box=1106,1873,1390,1989 size=700x286 on=G04
2026-12-03 18:48:42 UTC  APPLY  places=6 changed=6 page_sha256=27505cddec5759c47e9c411dec25d5cf3717f97a67584ed39bc2beb186170324 answers_sha256=ebfcfa0bfc8714d0189ca5bfc09a962db572e03f8f0230f0e6e8b5929503fee2 unknown_commands=0
2026-12-03 18:48:42 UTC  DONE  all conditions hold
```
