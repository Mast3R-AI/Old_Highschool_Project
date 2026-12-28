from moviepy.editor import *
from moviepy.video.io.ffmpeg_tools import ffmpeg_extract_subclip

class Main_Create:
    def __init__(self, tag_list, filename, video_title, font_file):
        #import audio
        audio = AudioFileClip("content/audio.mp3")
        video = VideoFileClip("content/video.mp4")


        #make a video with appropriate lenght for audio
        input_video_path = "content/root_video.mp4"
        output_video_path = "content/video.mp4"
        start_time = 0
        end_time = int(audio.duration)
        ffmpeg_extract_subclip(input_video_path, start_time, end_time, targetname=output_video_path)


        t = open('content/original.txt', 'r', encoding='utf-8')

        ### Rozdzielanie tekstu na podwojne linie tekstu
        double_line = []
        for number, line in enumerate(t):
            if number % 2 == 0:
                temp_line = line
            else:
                double_line.append([temp_line, line])
                temp_line = ""
        if temp_line != "":
            double_line.append([temp_line])
        t.close()


        # Final preparing for rendering the video // rendering the video
        clip_list = []
        if len(double_line) == len(tag_list) - 1:
            for clip_number in range(len(double_line)):
                if clip_number == 0:
                    start_time = tag_list[0]
                    end_time = tag_list[1]
                else:
                    start_time = end_time
                    end_time = tag_list[clip_number + 1]
                
                ### Nie tykac bo sie zepsuje
                # Block of code that shape text on the video that it suits
                division_lenght = 40
                if len(double_line[clip_number]) == 2:
                    lineF = double_line[clip_number][0] # first line in element of list
                    lineS = double_line[clip_number][1] # second line in element of list
                    index_status = False

                    lineF = lineF.replace("\n", "")
                    lineS = lineS.replace("\n", "")
                    if len(lineF) >= division_lenght:
                        index = len(lineF) // 2
                        smaller_part_of_line = lineF[index:]
                        correct_index = smaller_part_of_line.find(' ') + index

                        line1 = lineF[:correct_index]
                        line2 = lineF[correct_index + 1:]
                        
                        double_line[clip_number][0] = line1 + "\n"
                        double_line[clip_number][1] = line2 + "\n"
                        index_status = True


                    #warunek dla drugiej linii
                    if len(lineS) >= division_lenght:
                        index = len(lineS) // 2
                        smaller_part_of_line = lineS[index:]
                        correct_index = smaller_part_of_line.find(' ') + index

                        line1 = lineS[:correct_index]
                        line2 = lineS[correct_index + 1:]
                        
                        if index_status:
                            double_line[clip_number].append(line1 + "\n")
                            double_line[clip_number].append(line2 + "\n")
                        else:
                            double_line[clip_number][1] = (line1 + "\n")
                            double_line[clip_number].append(line2 + "\n")
                    else:
                        if index_status:
                            double_line[clip_number].append(lineS + "\n")
                        else:
                            double_line[clip_number][1] = lineS + "\n"
                else:
                    lineF = double_line[clip_number][0]
                    lineF = lineF.replace("\n", "")
                    if len(lineF) >= division_lenght:
                        index = len(lineF) // 2
                        smaller_part_of_line = lineF[index:]
                        correct_index = smaller_part_of_line.find(' ') + index

                        line1 = lineF[:correct_index]
                        line2 = lineF[correct_index + 1:]
                        
                        double_line[clip_number][0] = line1 + "\n"
                        double_line[clip_number].append(line2 + "\n")
            

                #double_line[clip_number]      #content/{font_file}
                txt_clip = TextClip("".join(double_line[clip_number]), font=font_file, fontsize = 60, color="white", stroke_color="black", stroke_width=2) # standard fontsize = 60, font = SansitaSwashed, standard stroke_with = 2
                txt_clip = txt_clip.set_position("center").set_start(start_time).set_end(end_time)

                clip_list.append(txt_clip)

            text_video = CompositeVideoClip([video] + clip_list)
            text_video.fps = 24
            text_video = text_video.set_audio(audio)
            print(video_title)

            index = video_title.find(" - ") # Find the index of the first occurrence of " - "
            if index != -1: # Split the string based on the found index
                author = video_title[:index]
                title = video_title[index + len(" - "):]


            video_title = "_".join([title, author])
            text_video.write_videofile(f"data/{video_title}.mp4")
        else:
            print(f"ilosc w double_line: {len(double_line)} i ilosc tagow -1: {len(tag_list) - 1}")

#testy
# tag_list = [14.057, 27.26, 42.968, 45.466, 45.686, 45.876, 46.082, 46.36, 46.641, 47.07, 47.572, 48.09, 48.708]
# filename = "original"
# video_title = "test"
# Main_Create(tag_list, filename, video_title)