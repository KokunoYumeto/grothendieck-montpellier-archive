# How the run worked: Q10s_02_10_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_02_10_037

Page: cote 10, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:50:16 UTC  PLACES  places=4 pictures=6 his=0 placed_by_map=23
2026-12-02 15:51:03 UTC  CROP  P03 P03_c01.jpg scan_box=748,792,836,834 size=700x334
2026-12-02 15:51:04 UTC  CROP  P03 P03_c02.jpg scan_box=1139,786,1446,863 size=700x176
2026-12-02 15:51:04 UTC  CROP  P16 P16_c01.jpg scan_box=595,1638,677,1683 size=700x384
2026-12-02 15:51:04 UTC  CROP  P19 P19_c01.jpg scan_box=1304,1776,1442,1826 size=700x254
2026-12-02 15:51:04 UTC  CROP  P21 P21_c01.jpg scan_box=755,1909,927,1962 size=700x216
2026-12-02 15:51:04 UTC  CROP  P11 P11_c01.jpg scan_box=508,1430,632,1489 size=700x333
2026-12-02 15:52:21 UTC  READINGS  places=4 letters=5 seen_sha256=7c946f365d5be862c49a12b9d5aa1b75ac9e72125baecf6931eda54da41159c9
2026-12-02 15:53:48 UTC  APPLY  places=4 changed=0 page_sha256=fc7b057d04bdbd42a8facacfe56ec330735f675def00e5446631e78a1fc1b12c answers_sha256=42716d28b79c65feb9a4fc1c236b48a3ccae969d0954984862ad2e1f2ad84cd0 unknown_commands=0
2026-12-02 15:53:48 UTC  DONE  all conditions hold
```
