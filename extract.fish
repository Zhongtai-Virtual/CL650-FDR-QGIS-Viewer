#!/bin/env fish
set FDR_SYNC ~/MZT/company-shared/records/FDR
cd ~/Code/FDR
set FILE (ls $FDR_SYNC/ | fzf --preview "stat $FDR_SYNC/{}" --preview-window up,10,border-horizontal)
tar -xaf $FDR_SYNC/$FILE -C data
for gz in data/*.csv.gz
     zcat $gz >data/(path basename -E $gz)
end
