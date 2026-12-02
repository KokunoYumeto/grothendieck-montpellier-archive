# How the run worked: P79_30_79_273

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_30_79_273

Page: cote 79, scan 273. Written by tools/done.py from out/progress.log, 2026-12-02 08:31:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:21:51 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=2
2026-12-02 08:23:21 UTC  CROP  P01 P01_c01.jpg scan_box=37,990,248,1138 size=700x491
2026-12-02 08:23:21 UTC  CROP  P01 P01_c02.jpg scan_box=496,942,1078,1097 size=700x186
2026-12-02 08:23:22 UTC  CROP  P01 P01_c03.jpg scan_box=259,771,480,902 size=700x415
2026-12-02 08:23:22 UTC  CROP  P02 P02_c01.jpg scan_box=1055,1146,1310,1197 size=700x140
2026-12-02 08:25:08 UTC  READINGS  places=2 letters=4 seen_sha256=0eda598bf5b41feb9f14559f21888ae268b63211e0bbb67f84df1e7e5d86841c
2026-12-02 08:29:51 UTC  APPLY  places=2 changed=2 page_sha256=62c8ec5787efbc2e00527817b910b45dd1a74b174ffbdfa7faebedf250fa71bb answers_sha256=24adae05ba7126a042054b207c8b04100ed9070392dc3d6fb54594faf9434ad5 unknown_commands=0
2026-12-02 08:29:51 UTC  DONE  all conditions hold
2026-12-02 08:31:02 UTC  DONE  all conditions hold
```
