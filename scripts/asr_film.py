"""python scripts/asr_film.py <fisier audio> <out.json>: transcrierea mixului final"""
import sys,json
from faster_whisper import WhisperModel
s,_=WhisperModel("large-v3",device="cpu",compute_type="int8").transcribe(sys.argv[1],language="ro",word_timestamps=True,vad_filter=True,condition_on_previous_text=False)
json.dump([[round(g.start,1),g.text,[w.word for w in g.words if w.probability<.45]] for g in s],open(sys.argv[2],"w"),ensure_ascii=False,indent=0)
