#!/usr/bin/env bash
# Mix the voice and sound effects into assets/mix.wav. Run from inside a video folder:  bash ../tools/mix.sh
# Voice -> -14 LUFS, SFX -> about 22 dB under the voice (set SFX_DB=-20 ... -26 to change), soft limiter on top.
# The bee's buzz (the channel's sound signature), if a video has one, goes in sfx/bee.wav: it is mixed on its own,
# its loudest moment about 10 dB under the voice (set BEE_DB to change).
# Uses fixed volume gains measured with ebur128. Do NOT use ffmpeg loudnorm here: in the finance channel it
# silently dropped the last ~3 s of the voice.
set -euo pipefail
SFX_DB=${SFX_DB:--22}
BEE_DB=${BEE_DB:--10}
VOICE=assets/voice.mp3; [ -f assets/voice.wav ] && VOICE=assets/voice.wav   # an edited voice (pauses trimmed) wins
lufs() { ffmpeg -hide_banner -nostats -i "$1" -af ebur128 -f null - 2>&1 | awk '/^ *I:/{v=$2} END{print v}'; }
gv=$(python3 -c "print(round(-14-($(lufs $VOICE)),2))")
peak() { ffmpeg -v verbose -nostats -i "$1" -af "ebur128=framelog=verbose" -f null - 2>&1 | sed -n 's/.* S: *\(-\{0,1\}[0-9.]*\).*/\1/p' | sort -g | tail -1; }
ins="[0:a]aresample=48000,volume=${gv}dB[v]"; mixin="[v]"; n=1; args=(-i "$VOICE")
if [ -f sfx/sfx.wav ]; then
  gs=$(python3 -c "print(round(-14+($SFX_DB)-($(lufs sfx/sfx.wav)),2))")
  args+=(-i sfx/sfx.wav); ins="$ins;[$n:a]aresample=48000,volume=${gs}dB[s]"; mixin="$mixin[s]"; n=$((n+1))
fi
if [ -f sfx/bee.wav ]; then   # level set from the buzz's loudest 3-second stretch (short-term loudness)
  gb=$(python3 -c "print(round(-14+($BEE_DB)-($(peak sfx/bee.wav)),2))")
  args+=(-i sfx/bee.wav); ins="$ins;[$n:a]aresample=48000,volume=${gb}dB[b]"; mixin="$mixin[b]"; n=$((n+1))
fi
ffmpeg -v error -y "${args[@]}" -filter_complex \
  "$ins;${mixin}amix=inputs=$n:normalize=0:duration=longest,alimiter=limit=0.84:level=false[m]" \
  -map "[m]" -ac 2 -ar 48000 assets/mix.wav
echo "assets/mix.wav: $(lufs assets/mix.wav) LUFS (voice gain ${gv} dB${gs:+, sfx gain ${gs} dB}${gb:+, bee gain ${gb} dB})"
