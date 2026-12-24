# addtag.sh in.mp4 out.mp4 : put the coin ending on the end
i=$(realpath $1);o=$2;D=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 $i|tr -d ,)
T=/home/claude/coin; printf "file '$i'\nfile '$T/tag_v.mp4'\n" > /tmp/l_$$.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i /tmp/l_$$.txt -map 0:v -c copy /tmp/v_$$.mp4
ffmpeg -nostdin -v error -y -i $i -i $T/tag.wav -filter_complex "[0:a]aresample=48000,apad,atrim=0:$D[a];[a][1:a]concat=n=2:v=0:a=1[o]" -map '[o]' -c:a pcm_s16le /tmp/a_$$.wav
ffmpeg -nostdin -v error -y -i /tmp/v_$$.mp4 -i /tmp/a_$$.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $o; rm -f /tmp/?_$$.*
