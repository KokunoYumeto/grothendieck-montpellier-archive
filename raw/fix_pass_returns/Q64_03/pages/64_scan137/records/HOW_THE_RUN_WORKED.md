# How the run worked: Q64_03_64_137

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_03_64_137

Page: cote 64, scan 137. Written by tools/done.py from out/progress.log, 2026-12-02 13:06:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:29:08 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=18
2026-12-02 12:30:01 UTC  CROP  P02 P02_c01.jpg scan_box=952,324,1162,407 size=700x277
2026-12-02 12:30:01 UTC  CROP  P03 P03_c01.jpg scan_box=504,374,776,441 size=700x172
2026-12-02 12:30:01 UTC  CROP  P04 P04_c01.jpg scan_box=591,410,1164,495 size=700x104
2026-12-02 12:30:01 UTC  CROP  P05 P05_c01.jpg scan_box=485,467,1173,563 size=700x98
2026-12-02 12:30:02 UTC  CROP  P05 P05_c02.jpg scan_box=811,562,1435,641 size=700x89
2026-12-02 12:30:02 UTC  CROP  P10 P10_c01.jpg scan_box=536,1180,865,1334 size=700x328
2026-12-02 12:30:02 UTC  CROP  P10 P10_c02.jpg scan_box=1016,1133,1287,1231 size=700x253
2026-12-02 12:30:02 UTC  CROP  P10 P10_c03.jpg scan_box=1429,1130,1605,1279 size=700x593
2026-12-02 12:30:02 UTC  CROP  P11 P11_c01.jpg scan_box=766,1537,1129,1630 size=700x179
2026-12-02 12:30:03 UTC  CROP  P14 P14_c01.jpg scan_box=559,1784,1025,1923 size=700x209
2026-12-02 12:30:03 UTC  CROP  P14 P14_c02.jpg scan_box=1028,1792,1439,1890 size=700x167
2026-12-02 12:30:03 UTC  CROP  P15 P15_c01.jpg scan_box=399,1990,520,2052 size=700x359
2026-12-02 12:30:03 UTC  CROP  P16 P16_c01.jpg scan_box=708,2027,924,2093 size=700x214
2026-12-02 12:30:03 UTC  CROP  P17 P17_c01.jpg scan_box=482,2126,743,2179 size=700x142
2026-12-02 12:31:27 UTC  READINGS  places=10 letters=18 seen_sha256=d490300887abe165ef5a20654073cf5724b64ba81b83a3476b2f7b9e044b8a78
2026-12-02 12:32:30 UTC  CROP  P03 P03_c02.jpg scan_box=500,397,551,434 size=700x508
2026-12-02 12:33:37 UTC  APPLY  places=10 changed=6 page_sha256=e53fd65d0061170d3dba8e5364eeb62f0a41cf016acfbbea04d34bc8fcb29f67 answers_sha256=f0e453bde142f8fed1c300351ea84daa6fac475bec4944f8e236613b859281b4 unknown_commands=0
2026-12-02 12:33:37 UTC  DONE  all conditions hold
2026-12-02 13:06:23 UTC  DONE  all conditions hold
```
