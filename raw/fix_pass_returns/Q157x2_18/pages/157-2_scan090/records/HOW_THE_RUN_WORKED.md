# How the run worked: Q157x2_18_157-2_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_18_157-2_090

Page: cote 157-2, scan 90. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:38 UTC.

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
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:41:43 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=8
2026-12-03 20:41:52 UTC  CROP  P01 P01_c01.jpg scan_box=234,630,489,779 size=700x409
2026-12-03 20:41:52 UTC  CROP  P03 P03_c01.jpg scan_box=429,937,860,1097 size=700x260
2026-12-03 20:41:52 UTC  CROP  P05 P05_c01.jpg scan_box=272,1571,958,2192 size=700x634
2026-12-03 20:41:52 UTC  CROP  P05 P05_c02.jpg scan_box=913,1544,1662,2113 size=700x532
2026-12-03 20:41:52 UTC  CROP  P06 P06_c01.jpg scan_box=284,2260,469,2342 size=700x310
2026-12-03 20:41:52 UTC  CROP  P07 P07_c01.jpg scan_box=539,2221,776,2333 size=700x331
2026-12-03 20:41:52 UTC  CROP  P08 P08_c01.jpg scan_box=1284,2160,1667,2344 size=700x336
2026-12-03 20:41:53 UTC  CROP  P01 P01_c02.jpg scan_box=207,91,886,331 size=700x247 on=page.jpg
2026-12-03 20:42:06 UTC  READINGS  places=6 letters=6 seen_sha256=6e7e068e7f6a4596ee8021b7c7fc3929545e4bde06ca51b1b1fc819769746cc5
2026-12-03 20:42:36 UTC  APPLY  places=6 changed=3 page_sha256=38f11e828172bf1e61ec97219d53e8e1260edb41de50cd1ead03dfb77106fec0 answers_sha256=65ee2a9e423b1d9aa52b535435d570947974be7c11d287b98eb04466d4996264 unknown_commands=0
2026-12-03 20:42:37 UTC  DONE  all conditions hold
2026-12-03 20:45:38 UTC  DONE  all conditions hold
```
