while [ $# -gt 0 ]; do a=$1; b=$2; shift 2; f=s$a.mp4; for k in 1 2 3; do [ -f $f ] || python3 render.py r $a $b $f >> log_$a.txt 2>&1; done; done
