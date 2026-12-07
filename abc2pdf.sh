#! /bin/bash
abc="'./pdf/$@.abc'"
ps="'./pdf/$@.ps'"
pdf="'./pdf/$@.pdf'"
echo "processing $abc to $pdf"
#echo "abcm2ps $abc -O $ps"
eval "abcm2ps $abc -O $ps"
#echo "ps2pdf $ps $pdf"
eval "ps2pdf $ps $pdf"