import json
import subprocess


#first i have to get strt and end of purushottam
target = "Purushotam"

def startandend(name: str):
    target = name.lower().strip()
    with open("input.json","r") as f:
        x = json.load(f)
        allsegments = x["segments"]
        for segment in allsegments:
            if target in segment["text"].lower():
                array = segment["words"]
                for word_info in array:
                    if target in word_info["word"].lower():
                        return word_info["start"], word_info["end"]
    return None , None                


start , end = startandend(target)

#cutting the video

#0 to before target
subprocess.run([
    "ffmpeg","-i","input.mp4","-ss","0","-to", str(start),"-c","copy","mainvideo_one.mp4"
])

#only purushottam
subprocess.run([
    "ffmpeg","-i","input.mp4","-ss",str(start),"-to",str(end),"-c","copy","personal.mp4"
])

#end of purushottam to end of video.
subprocess.run([
    "ffmpeg","-i","input.mp4","-ss",str(end),"-c","copy","mainvideo_two.mp4"
])


#for transcoding i need original resoulution of video.
def get_resolution(video):
    out = subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries", "stream=width,height",
         "-of","csv=p=0",video],capture_output=True,text=True).stdout.strip()
    w, h = out.split(",")
    return int(w), int(h)

w, h = get_resolution("input.mp4")

#my main videos should have same resolution.
subprocess.run(["ffmpeg","-i","mainvideo_one.mp4","-vf",f"scale={w}:{h}","-c:v","libx264","-c:a","aac","main1_out.mp4"])

subprocess.run(["ffmpeg","-i","mainvideo_two.mp4","-vf",f"scale={w}:{h}","-c:v","libx264","-c:a","aac","main2_out.mp4"])

#i want decrease resolution for personal video.
subprocess.run(["ffmpeg","-i","personal.mp4","-vf",f"scale={w//2}:{h//2}","-c:v","libx264","-c:a","aac","personal_out.mp4"])

#adaptive bitrate
#i am applying 360p,720p for main videos and only 360p for personal video.
# 360p
subprocess.run(["ffmpeg","-i","mainvideo_one.mp4","-vf","scale=640:360","-b:v","800k","main1_360.mp4"])
# 720p
subprocess.run(["ffmpeg","-i","mainvideo_one.mp4","-vf","scale=1280:720","-b:v","2800k","main1_720.mp4"])


# 360p
subprocess.run(["ffmpeg","-i","mainvideo_two.mp4","-vf","scale=640:360","-b:v","800k","main2_360.mp4"])
# 720p
subprocess.run(["ffmpeg","-i","mainvideo_two.mp4","-vf","scale=1280:720","-b:v","2800k","main2_720.mp4"])


#personal = 360p
subprocess.run(["ffmpeg","-i","personal.mp4","-vf","scale=640:360","-b:v","800k","personal_360.mp4"])


#generating hls for each
# for main1_360
subprocess.run(["ffmpeg","-i","main1_360.mp4","-c","copy","-f","hls","-hls_time","4","-hls_list_size","0","main1_360.m3u8"])
#for main1_720
subprocess.run(["ffmpeg","-i","main1_720.mp4","-c","copy","-f","hls","-hls_time","4","-hls_list_size","0","main1_720.m3u8"])
#for main2_360
subprocess.run(["ffmpeg","-i","main2_360.mp4","-c","copy","-f","hls","-hls_time","4","-hls_list_size","0","main2_360.m3u8"])
#for main2_720
subprocess.run(["ffmpeg","-i","main2_720.mp4","-c","copy","-f","hls","-hls_time","4","-hls_list_size","0","main2_720.m3u8"])
#for personal_360
subprocess.run(["ffmpeg","-i","personal_360.mp4","-c","copy","-f","hls","-hls_time","4","-hls_list_size","0","personal_360.m3u8"])


# ================== AUTO GENERATE CONCAT FILES ==================

with open("360.txt", "w") as f:
    f.write("file 'main1_360.mp4'\n")
    f.write("file 'personal_360.mp4'\n")
    f.write("file 'main2_360.mp4'\n")

with open("720.txt", "w") as f:
    f.write("file 'main1_720.mp4'\n")
    f.write("file 'main2_720.mp4'\n")

# ================================================================


#merging as per resolution
subprocess.run(["ffmpeg","-f","concat","-safe","0","-i","360.txt","-c","copy","final_360.mp4"])
subprocess.run(["ffmpeg","-f","concat","-safe","0","-i","720.txt","-c","copy","final_720.mp4"])


#generating HLs for final videos
subprocess.run(["ffmpeg","-i","final_360.mp4","-c","copy","-f","hls","-hls_time","4","-hls_list_size","0","360.m3u8"])
subprocess.run(["ffmpeg","-i","final_720.mp4","-c","copy","-f","hls","-hls_time","4","-hls_list_size","0","720.m3u8"])


# ================== CREATE MASTER PLAYLIST ==================

with open("master.m3u8", "w") as f:
    f.write("#EXTM3U\n")
    f.write("#EXT-X-VERSION:3\n\n")

    f.write("#EXT-X-STREAM-INF:BANDWIDTH=800000,RESOLUTION=640x360\n")
    f.write("360.m3u8\n\n")

    f.write("#EXT-X-STREAM-INF:BANDWIDTH=2800000,RESOLUTION=1280x720\n")
    f.write("720.m3u8\n")

