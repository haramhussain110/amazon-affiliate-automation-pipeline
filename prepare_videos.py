import shutil # files move/copy krna kay lia 
import os # folder check kay lia 
from datetime import datetime # ajj ka time batana ka lia 

def prepare_for_posting():
    videos_dir = "F:/Automation/videos/"
    ready_dir = "F:/Automation/ready_to_post/"
    os.makedirs(ready_dir,exist_ok=True)

    with open("F:/Automation/products.csv","r",encoding="utf-8")as f:
        import csv
        reader = list(csv.DictReader(f))  #csv.DictReader → CSV ki har row ko dictionary mein convert karta hai (column name key ban jata hai)
                                        #→ Saari rows ko list mein store kar liya taake baad mein loop chala sakein

    for i,row in enumerate(reader):
        video_file =f"{videos_dir}video{i+1}.mp4"
    if os.path.exists(video_file):

        today =datetime.now().strftime("%Y%m%d")
        new_video_name = f"{ready_dir}{today}_post{i+1}.mp4"
        new_caption_name = f"{ready_dir}{today}_post{i+1}_cation_text"
        
        shutil.copy(video_file,new_video_name)


        with open(new_caption_name,"w",encoding="utf-8")as cap_file:
             cap_file.write(row.get("title",""))
            
        print(f"ready{new_video_name}")