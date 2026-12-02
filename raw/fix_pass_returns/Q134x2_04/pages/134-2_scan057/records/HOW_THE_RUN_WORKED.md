# How the run worked: Q134x2_04_134-2_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_04_134-2_057

Page: cote 134-2, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 19:55:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:44:56 UTC  PLACES  places=3 pictures=5 his=0 placed_by_map=11
2026-12-02 19:45:36 UTC  CROP  P02 P02_c01.jpg scan_box=902,663,977,714 size=700x476
2026-12-02 19:45:36 UTC  CROP  P10 P10_c01.jpg scan_box=1379,1856,1504,1908 size=700x291
2026-12-02 19:45:37 UTC  CROP  P10 P10_c02.jpg scan_box=252,1942,423,1995 size=700x217
2026-12-02 19:45:37 UTC  CROP  P12 P12_c01.jpg scan_box=890,77,1144,179 size=700x281
2026-12-02 19:45:37 UTC  CROP  P12 P12_c02.jpg scan_box=1140,70,1566,203 size=700x219
2026-12-02 19:45:48 UTC  READINGS  places=3 letters=4 seen_sha256=eb484c448d4a810f974d0cb1044b4aae521461f08676e52788fd4b3a87d47595
2026-12-02 19:46:52 UTC  CROP-REFUSED  P12 used=5 cap=5
2026-12-02 19:48:18 UTC  APPLY  places=3 changed=4 page_sha256=93b2509dfe34a0a119ebe67eddd1875e72242bedc24be5deb7e96d46baf6c256 answers_sha256=463a0c49fad987e0ef111c4cfc03604390c5248a20e5afea20615ab8260f74a4 unknown_commands=0
2026-12-02 19:48:19 UTC  DONE-NOT-YET  1 missing
2026-12-02 19:48:25 UTC  CROP  X01 X01_c01.jpg scan_box=285,241,422,343 size=700x521 on=page.jpg
2026-12-02 19:48:30 UTC  APPLY  places=3 changed=4 page_sha256=93b2509dfe34a0a119ebe67eddd1875e72242bedc24be5deb7e96d46baf6c256 answers_sha256=463a0c49fad987e0ef111c4cfc03604390c5248a20e5afea20615ab8260f74a4 unknown_commands=0
2026-12-02 19:48:30 UTC  DONE  all conditions hold
2026-12-02 19:55:26 UTC  DONE  all conditions hold
```
