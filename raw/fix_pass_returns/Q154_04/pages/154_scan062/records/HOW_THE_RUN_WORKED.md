# How the run worked: Q154_04_154_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_04_154_062

Page: cote 154, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:59:58 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=5
2026-12-02 09:00:55 UTC  CROP  P01 P01_c01.jpg scan_box=144,136,326,173 size=700x142
2026-12-02 09:00:55 UTC  CROP  P02 P02_c01.jpg scan_box=805,430,1068,541 size=700x295
2026-12-02 09:00:56 UTC  CROP  P03 P03_c01.jpg scan_box=317,600,523,909 size=467x700
2026-12-02 09:00:56 UTC  CROP  P03 P03_c02.jpg scan_box=520,548,903,905 size=700x652
2026-12-02 09:00:56 UTC  CROP  P03 P03_c03.jpg scan_box=878,582,1100,909 size=475x700
2026-12-02 09:00:56 UTC  CROP  P04 P04_c01.jpg scan_box=316,986,839,1098 size=700x150
2026-12-02 09:00:57 UTC  CROP  P04 P04_c02.jpg scan_box=981,957,1612,1081 size=700x138
2026-12-02 09:00:57 UTC  CROP  P05 P05_c01.jpg scan_box=328,1112,860,1230 size=700x155
2026-12-02 09:00:57 UTC  CROP  P05 P05_c02.jpg scan_box=1192,1106,1718,1229 size=700x164
2026-12-02 09:01:37 UTC  READINGS  places=5 letters=10 seen_sha256=7a0f733c7e6dcec95d8f76f033e78c26a3a66a518fff402854986f5e7ee28456
2026-12-02 09:02:41 UTC  APPLY  places=5 changed=3 page_sha256=e9ea1d5ef4e915ce065404b53b42fa1694fdb917cd7f88358b02c7f535208126 answers_sha256=cf3b53fdf4c1a25104e443f723fab8d765b5d51c263ae028c302f0127c076edd unknown_commands=0
2026-12-02 09:02:41 UTC  DONE  all conditions hold
2026-12-02 09:33:22 UTC  APPLY  places=5 changed=3 page_sha256=97004a5f43148cfb3464916e8c0b6252f8d0a173a051e64265ab0fe4bbb3ee62 answers_sha256=4b17ad33de358d2c2403ff421d3bbbfc9c5724fe6a3c2879f2976bed22fe934e unknown_commands=0
2026-12-02 09:33:22 UTC  DONE  all conditions hold
2026-12-02 09:34:10 UTC  DONE  all conditions hold
```
