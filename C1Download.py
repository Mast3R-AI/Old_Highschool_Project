import pytube
# import re

class Download:
    def __init__(self, youtube_url):
        self.youtube_url = youtube_url
        self.path = "content/"

    def InstantDownloadAudio(self):
        status = True
        while status:
            try:
                self.youtube_object = pytube.YouTube(self.youtube_url)
                stream = self.youtube_object.streams.filter(only_audio=True)
                stream = stream.first()
                filename = "audio.mp3"
                stream.download(output_path="content/", filename=filename)
                status = False
            except Exception as e:
                print("Error #Audio")
                print(e)
                status = True
    
    # def InstantDownloadVideo(self): # zamiast oryginalnego video jest root_video.mp4 jako tlo
    #     status = True
    #     while status:
    #         try:
    #             youtube_object = pytube.YouTube(self.youtube_url)
    #             stream = youtube_object.streams.filter(only_video=True, resolution='720p')
    #             stream = stream.first()
    #             filename = "video.mp4" 
    #             stream.download(output_path="content/", filename=filename)
    #             status = False
    #         except:
    #             print("Error #Video")
    #             status = True
                
# testy
# youtube_url = "https://www.youtube.com/watch?v=rqJDO3TWnac"
# downloader = Download(youtube_url)
# downloader.InstantDownloadAudio()
# downloader.InstantDownloadVideo()


# youtube_object = pytube.YouTube(youtube_url)
# stream = youtube_object.streams.filter(only_video=True, resolution='720p')
# stream = stream.first()
# filename = "video.mp4"
# stream.download(output_path="content/", filename=filename)


#Wycina z video pozadany kawalek
# from moviepy.video.io.ffmpeg_tools import ffmpeg_extract_subclip

# input_video_path = "content/video.mp4"
# output_video_path = "content/wideo.mp4"

# start_time = 0  # Start od początku wideo
# end_time = 600  # 10 minut * 60 sekund

# ffmpeg_extract_subclip(input_video_path, start_time, end_time, targetname=output_video_path)

# testy 
# youtube_url = "https://www.youtube.com/watch?v=rqJDO3TWnac"
# downloader = Download(youtube_url)
# downloader.InstantDownloadAudio()


# opis ze strony internetowej
# import requests
# import re

# full_html = requests.get("https://www.youtube.com/watch?v=y7FBy4eIxig").text
# y = re.search(r'shortDescription":"', full_html)
# desc = ""
# count = y.start() + 19  # adding the length of the 'shortDescription":"
# while True:
#     # get the letter at current index in text
#     letter = full_html[count]
#     if letter == "\"":
#         if full_html[count - 1] == "\\":
#             # this is case where the letter before is a backslash, meaning it is not real end of description
#             desc += letter
#             count += 1
#         else:
#             break
#     else:
#         desc += letter
#         count += 1

# print(f'description: {desc}')