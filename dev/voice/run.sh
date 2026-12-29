#!/bin/bash
export MALLOC_ARENA_MAX=2 MALLOC_TRIM_THRESHOLD_=100000 OMP_NUM_THREADS=${T:-2} HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false PYTHONWARNINGS=ignore
. /home/claude/tts/v/bin/activate; cd /home/claude/tts; exec python "$@"
