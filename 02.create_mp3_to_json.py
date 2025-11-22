# ye code pure audio ke liye ha
import json
import whisper
import os 
model = whisper.load_model("large-v2")

audios = os.listdir("audios")

for audio in audios:

    name = audio.replace(".mp3", "")
    parts = audio.split("_", 1)  # split only once at first underscore

    if len(parts) == 2 and parts[0].isdigit():
        number = parts[0]
        title = parts[1].replace("_", " ")
        # print(number, title)
    # else:
    #     # For files without number (like 'sample.mp3')
    #     print(f"-: {name.replace('_', ' ')}")

   
    # result = model.transcribe(audio=f"audios/{audio}.mp3",
    result = model.transcribe(audio=f"audios/{audio}",
                                language = "hi",
                                task = "translate",
                                word_timestamps= False)
    chunks = []
    for segment in result["segments"]:
        chunks.append({"number":number,"title":title,"start": segment["start"],"end": segment["end"],"text": segment["text"]})

    chunks_with_metadata={"chunks":chunks,"text":result["text"]}
    with open (f"jsons/{audio}.json","w") as f:
        json.dump(chunks_with_metadata,f) 
        