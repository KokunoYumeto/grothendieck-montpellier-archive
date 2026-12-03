# How the run worked: Q8_86_8_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_86_8_017

Page: cote 8, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 08:28:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:21:55 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=1
2026-12-03 08:22:53 UTC  CROP  P01 P01_c01.jpg scan_box=811,361,990,463 size=700x399
2026-12-03 08:22:53 UTC  CROP  P01 P01_c02.jpg scan_box=1053,448,1315,552 size=700x278
2026-12-03 08:22:53 UTC  CROP  P02 P02_c01.jpg scan_box=1314,1282,1624,1523 size=700x544 on=page.jpg
2026-12-03 08:22:53 UTC  CROP  P03 P03_c01.jpg scan_box=29,252,225,330 size=700x279
2026-12-03 08:22:53 UTC  CROP  P04 P04_c01.jpg scan_box=29,307,223,397 size=700x325
2026-12-03 08:22:54 UTC  CROP  P05 P05_c01.jpg scan_box=29,334,191,438 size=700x449
2026-12-03 08:23:25 UTC  CROP  P01 P01_c03.jpg scan_box=1063,307,1660,421 size=700x134
2026-12-03 08:24:39 UTC  READINGS  places=5 letters=10 seen_sha256=ebc857ec7665057c9c966d357ef335477c31dc7f79bbfb9b6641524ef52a8c02
2026-12-03 08:27:48 UTC  APPLY-STOPPED  rows P01 and P03 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:28:12 UTC  APPLY  places=5 changed=3 page_sha256=d2699c8a5f909e8fed01581f923abc2dfdc1826768b07baf3edba4137d9ebd11 answers_sha256=c8fe68e69bec7036c0aee722bcc76ee9ec39dd9d5f4e997df195a53a0739a551 unknown_commands=0
2026-12-03 08:28:12 UTC  DONE  all conditions hold
```
