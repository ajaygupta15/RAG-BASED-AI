# speech to text(stt)
# this code only for  simple.mp3 ke liye ha
import json
import whisper

model = whisper.load_model("large-v2")
result = model.transcribe(audio="audios/sample.mp3",
                        language = "hi",
                         task = "translate",
                         word_timestamps= False)

# print(result["segments"])
chunks = []
for segment in result["segments"]:
    chunks.append({"start": segment["start"],"end": segment["end"],"text": segment["text"]})
print(chunks)
with open ("output.json","w") as f:
    json.dump(chunks,f) 