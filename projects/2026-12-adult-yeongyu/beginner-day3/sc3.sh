# sc3.sh b3|i3 scene  -> builds one scene
S=/private/tmp/claude-501/s/116767461858/scratchpad; case $1 in b3) d=beginner;; i3) d=intermediate;; esac
cd /Users/gimminju/Video-Edit/projects/2026-12-adult-yeongyu/$d-day3; /Users/gimminju/Video-Edit/tools/fx-venv/bin/python plate.py $S/$1 $2 > $S/$1/log_$2.txt 2>&1; grep -hE '^scene|SHORT|Error' $S/$1/log_$2.txt | grep -c scene | sed "s/^/$2 /"
