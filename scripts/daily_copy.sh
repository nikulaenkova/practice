#!/bin/bash
# Ежедневное копирование одного файла, запускает cron. Результат каждого запуска пишется в лог.
file="$HOME/practice/report.txt"
copy="$HOME/daily/report_$(date +%F_%H-%M).txt"
log="$HOME/daily/copy.log"
mkdir -p "$HOME/daily"
if cp "$file" "$copy"; then
    echo "$(date '+%F %T') OK $file -> $copy" >> "$log"
else
    echo "$(date '+%F %T') ERROR: $file not copied" >> "$log"
fi
