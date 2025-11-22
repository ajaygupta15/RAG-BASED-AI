import os
import json
import math


n = 20

for filename in os.listdir("jsons"):
    if filename.endswith(".json"):
        file_path = os.path.join("jsons", filename)
        with open(file_path, "r",encoding="utf-8") as f:
            data = json.load(f)
            new_chunks = []
            num_chunks = len(data["chunks"])
            num_groups = math.ceil(num_chunks / n)

            for i in range(num_groups):
                start_index = i * n
                end_index = min((i + 1) * n, num_chunks)

                chunks_group = data["chunks"][start_index:end_index]

                new_chunks.append({
                 "number": data["chunks"][0]["number"],
                 "title": data["chunks"][0]["title"],
                 'start': chunks_group[0]['start'],
                 'end': chunks_group[-1]['end'],
                 "text": " ".join([chunk["text"] for chunk in chunks_group])
                })

                os.makedirs("newjsons", exist_ok=True)
                with open(os.path.join("newjsons", filename), "w",encoding="utf-8") as join_file:
                    json.dump({"chunks": new_chunks}, join_file, ensure_ascii=False, indent=4)
                
                
                
                

         