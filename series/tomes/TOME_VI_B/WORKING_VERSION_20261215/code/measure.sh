#!/bin/bash
{ date -u; echo "$@"; df -h . /dev/shm /tmp; grep -E '^(MemTotal|MemFree|MemAvailable|SwapFree):' /proc/meminfo; for item in memory.max memory.current; do echo "$item"; cat /sys/fs/cgroup/$item 2>/dev/null || echo unavailable; done; } | tee -a run/TOME_VI_B/records/C2_RESOURCES.log
