#!/bin/bash
# Копирует папку ~/practice в ~/backup/practice_ГГГГ-ММ-ДД. Скрипт состоит из 10 простых команд.
source_dir="$HOME/practice"                       # 1. что копируем
today=$(date +%F)                                 # 2. сегодняшняя дата
target_dir="$HOME/backup/practice_$today"         # 3. куда копируем, дата в имени
echo "Copy: $source_dir -> $target_dir"           # 4. показать, что будет сделано
ls "$source_dir" || exit 1                        # 5. проверить, что папка есть
mkdir -p "$target_dir"                            # 6. создать папку для копии
cp -r "$source_dir/." "$target_dir"               # 7. скопировать содержимое
diff -r "$source_dir" "$target_dir" && echo "OK: copies match"   # 8. сравнить
du -sh "$target_dir"                              # 9. размер копии
ls -l "$HOME/backup"                              # 10. список копий
