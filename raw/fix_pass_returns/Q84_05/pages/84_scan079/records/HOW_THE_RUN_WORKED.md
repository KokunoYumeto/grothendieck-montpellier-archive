# How the run worked: Q84_05_84_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_05_84_079

Page: cote 84, scan 79. Written by tools/done.py from out/progress.log, 2026-12-02 13:19:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:56:15 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=19
2026-12-02 12:57:11 UTC  CROP  P07 P07_c01.jpg scan_box=374,282,481,367 size=700x556
2026-12-02 12:57:12 UTC  CROP  P08 P08_c01.jpg scan_box=807,361,1081,443 size=700x209
2026-12-02 12:57:12 UTC  CROP  P10 P10_c01.jpg scan_box=1125,1056,1351,1134 size=700x242
2026-12-02 12:57:13 UTC  CROP  P11 P11_c01.jpg scan_box=582,1261,960,1362 size=700x187
2026-12-02 12:57:13 UTC  CROP  P16 P16_c01.jpg scan_box=826,1687,1151,1793 size=700x228
2026-12-02 12:57:13 UTC  CROP  P18 P18_c01.jpg scan_box=499,1991,728,2092 size=700x309
2026-12-02 12:57:14 UTC  CROP  X01 X01_c01.jpg scan_box=1371,1348,1575,1424 size=700x261 on=G02
2026-12-02 12:57:14 UTC  CROP  P19 P19_c01.jpg scan_box=1005,2186,1230,2271 size=700x264
2026-12-02 12:58:21 UTC  READINGS  places=6 letters=11 seen_sha256=d0b35342ae7380d08b9305ac933bb7608f26fc4b9996a2f21f91806ce307d877
2026-12-02 12:59:58 UTC  APPLY  places=6 changed=5 page_sha256=9d88bb1dd598d137c80137c817398820d43a484e5e10915cca3584d03fc59816 answers_sha256=a5d9b0fdc7f3932fce7894d194699c72b1ad1c3f6559d6daac2ba60d9dda167c unknown_commands=0
2026-12-02 12:59:59 UTC  DONE  all conditions hold
2026-12-02 13:19:56 UTC  DONE  all conditions hold
```
