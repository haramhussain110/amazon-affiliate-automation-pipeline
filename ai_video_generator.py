import requests
import csv
import os 
from moviepy import ImageClip,TextClip,CompositeVideoClip,AudioFileClip,ColorClip

csv_file ="F:/Automation/products.csv"
output_dir = "F:/Automation/videos/"
Music_file = "F:/Automation/music.mp3"
video_duration = 8

os.makedirs(output_dir,exist_ok=True)
Header = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64)AppleWebKit/537.36"}


def download_images(img_url,save_path):
    r = requests.get(img_url,headers=Header ,timeout=10)
    if r.status_code == 200:
        with open(save_path,"wb") as f:
            f.write(r.content)
        return True
    return False    

# def make_caption(title):
#     short =title.split(",")[0][:50]
#     return f"{short} \n link in bio !\n#amazon #TikTokMadeMeBuyIt"
import random 
def make_caption(title):
    #title extract the product name 
    product_name =title.split(",")[0].strip()
    #random hook -tiktok style 
    hooks = ["Stop scrolling! 🛑",
        "Wait... this actually works? 👀",
        "POV: You finally found it 😍",
        "This sold out 3 times this month 🔥",
        "Why is nobody talking about this? 🤯",
        "I wish I knew about this sooner 😩",
    ]

    benefits =["Game-changer for your kitchen 🍳",
        "TikTok made me buy it... worth it 💯",
        "Solves a problem you didn't know you had ✨",
        "Amazon's best-kept secret 🤫",
        "Upgrade your daily routine 🚀",]
    hook = random.choice(hooks)
    benefit = random.choice(benefits)

    #short product name (max chars 60 bs)
    short_name =product_name[:60]
    caption=f"{hook}\n{short_name}\n{benefit}\n 🔗 Link in bio!\n#Amazon #TikTokMadeMeBuyIt #AmazonFinds"
    return caption

def make_video(image_path,caption,output_path):
    bg= ColorClip(size=(1080,1920 ), color =(20,20,20) ).with_duration(video_duration)
            #zoom 
    img_clip = ImageClip(image_path).with_duration(video_duration)
    img_clip = img_clip.resized(width=1000)

    base_w,base_h = img_clip.size
    def zoom_resize(t):
        zoom =1+0.15*(t/video_duration)
        return (int(base_w*zoom),int(base_h*zoom))
        
    img_clip =img_clip.resized(zoom_resize)
    img_clip = img_clip.with_position("center")
    # #image width resize center karo 
    # img_clip =ImageClip(image_path).with_duration(video_duration)
    # img_clip = img_clip.resized(width=1000)
    # img_clip = img_clip.with_position("center")

    #text overlay
    txt_clip =(TextClip(text =caption,font_size=45 ,color="White",stroke_color="black",stroke_width=2,size=(1000,None),method="caption"
                        ).with_duration(video_duration).with_position(("center",1500))        
    )

    final =CompositeVideoClip([bg,img_clip,txt_clip],size =(1080,1920))
    if os.path.exists(Music_file):
        audio=AudioFileClip(Music_file).subclipped(0,video_duration)
        final =final.with_audio(audio)

    final.write_videofile(output_path,fps=30,codec ="libx264")

def run():
    with open(csv_file,"r",encoding="utf-8")as f:
        reader = csv.DictReader(f)
        for i ,row in enumerate(reader):
            title = row["title"]
            img_url = row["image_url"]

            if not img_url:
                print(f"Image url is mising: {title[:30]}\n")
                continue
            img_path = f"{output_dir}product_{i+1}.jpg"
            vid_path = f"{output_dir}video{i+1}.mp4"

            print(f"processing:{title[:40]}")



            if download_images(img_url,img_path):
                caption =make_caption(title)
                make_video(img_path,caption,vid_path)
                print(f"video saved{vid_path}\n")
            else:
                print(f"image download fail \n")
run()