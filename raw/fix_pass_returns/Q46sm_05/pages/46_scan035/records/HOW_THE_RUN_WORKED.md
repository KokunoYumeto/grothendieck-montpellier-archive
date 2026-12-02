# How the run worked: Q46sm_05_46_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46sm_05_46_035

Page: cote 46, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 15:41:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:37:39 UTC  PLACES  places=4 pictures=7 his=0 placed_by_map=20
2026-12-02 15:39:06 UTC  CROP  P07 P07_c01.jpg scan_box=272,1261,338,1309 size=700x509
2026-12-02 15:39:06 UTC  CROP  P20 P20_c01.jpg scan_box=847,1967,1220,2025 size=700x109
2026-12-02 15:39:06 UTC  CROP  P21 P21_c01.jpg scan_box=0,2032,153,2151 size=700x544
2026-12-02 15:39:07 UTC  CROP  X01 X01_c01.jpg scan_box=554,829,1021,907 size=700x117 on=G04
2026-12-02 15:39:07 UTC  CROP  P03 P03_c01.jpg scan_box=1146,449,1380,499 size=700x150
2026-12-02 15:39:52 UTC  READINGS  places=4 letters=5 seen_sha256=919b6b3c1d4b92e61e31396f735626d9033ccc64358d59bc6ffc367d57b90d68
2026-12-02 15:40:27 UTC  CROP  P21 P21_c02.jpg scan_box=205,1839,233,1879 size=490x700 on=G07
2026-12-02 15:41:41 UTC  APPLY  places=4 changed=1 page_sha256=a57f4e9a7cb87de3a566de01e59568d871609e52a2f4eefd760f3ea8398bfc5d answers_sha256=d9e9ffa2821593b821325e78c30e6d12707c00597c1e8a2d148db7d6094f7b26 unknown_commands=0
2026-12-02 15:41:41 UTC  DONE  all conditions hold
```
