from moviepy.editor import AudioFileClip

class Description:
    def __init__(self, keywords):
        self.keywords = keywords

    def Title(self, final_title, filename):
        if filename == "original":
            print(final_title, "(Lyrics)")
            # final_title = final_title + "(Lyrics)"
            # final_title = final_title.replace(" ", "_")
            self.title = final_title
            return final_title
        else:
            print(final_title, "(Polish Lyrics)")
            # final_title = final_title + "(Polish Lyrics)"
            # final_title = final_title.replace(" ", "_")
            self.title = final_title
            return final_title
        

    """this is a hard section to understand"""
    def count_time_beginning(self, i, tag_list):
        total_seconds = tag_list[i] + 1
        self.minuty = total_seconds // 60
        self.sekundy = total_seconds % 60
        
        self.minuty = f"{int(self.minuty):02}"
        self.sekundy = f"{int(round(self.sekundy)):02}"

    def count_time_end(self, i, tag_list):
        if i < len(tag_list):
            total_seconds = tag_list[i]
        else:
            with AudioFileClip("content/audio.mp3") as audio:
                total_seconds = int(audio.duration)
        
        self.minuty = total_seconds // 60
        self.sekundy = total_seconds % 60
        
        self.minuty = f"{int(self.minuty):02}"
        self.sekundy = f"{int(round(self.sekundy)):02}"

    def key_moments(self, tag_list):
        with open('content/original.txt', 'r', encoding='utf-8') as t:
            lines = t.readlines()

        double_line = []
        temp_line = ""
        for number, line in enumerate(lines):
            if number % 2 == 0:
                temp_line = line.strip()
            else:
                line = line.strip()
                double_line.append([temp_line, line])
                temp_line = ""
        if temp_line:
            double_line.append([temp_line])

        key_moment_text = []
        self.count_time_beginning(0, tag_list)
        key_moment_text.append(f"00:00 - {self.minuty}:{self.sekundy} - Melodia\n")
        
        for i in range(len(tag_list) - 2):
            self.count_time_beginning(i, tag_list)
            part_of_key_moment = f"{self.minuty}:{self.sekundy}"
            self.count_time_end(i + 1, tag_list)

            text = ";  ".join(double_line[i])
            key_moment_text.append(f"{part_of_key_moment} - {self.minuty}:{self.sekundy} - {text}\n")
        
        # Dodanie jednej sekundy do ostatniego momentu
        last_seconds = int(round(float(self.sekundy))) + 1
        if last_seconds >= 60:
            last_minutes = int(float(self.minuty)) + 1
            last_seconds -= 60
        else:
            last_minutes = int(float(self.minuty))
        
        part_of_key_moment = f"{last_minutes:02}:{last_seconds:02}"
        with AudioFileClip("content/audio.mp3") as audio:
            end_time = int(audio.duration)
            self.minuty = end_time // 60
            self.sekundy = end_time % 60
        key_moment_text.append(f"{part_of_key_moment} - {self.minuty:02}:{int(round(self.sekundy)):02} - Melodia\n")
        
        return key_moment_text
    """the end of hard section"""

    
    def Descriptioner(self, final_title, tag_list):
        index = final_title.find(" - ") # Find the index of the first occurrence of " - "
        if index != -1: # Split the string based on the found index
            author = final_title[:index]
            title = final_title[index + len(" - "):]
        final_title = " - ".join([title, author])
        final_title += "(Lyrics)"

        #keywords
        my_keywords = [final_title, title, author, title + " " + author, author + " " + title, "tekst piosenki", title + " lyrics", author + " lyrics", title + " " + author + " lyrics", "hity", "piosenki", "najlepsze hity "+ author, "muzyka", "najlepsze utwory piosenek", "tekst na ekranie", "utwory" + author, "polskie utwory", "polskie piosenki", "Lyrics", "Lyrics/Tekst", "Tekst/Lyrics"]
        complete_keywords_list = set(my_keywords + self.keywords)

        self.key_moments(tag_list)

        text = open("content/original.txt", "r", encoding="utf-8")
        text = text.read()
        des = f"""This is the final version with lyrics: "{final_title}"

Original creator of the song: {author}
{text}"""
        
        with open("data/description.txt", "w", encoding="utf-8") as file:
            file.write(des)

        des = f"""

{", ".join(complete_keywords_list)}
"""
        with open("data/description_polish.txt", "w", encoding="utf-8") as file:
            file.write(des)
        



# testy
# tag_list = [48.09, 55.92, 63.62, 72.58, 80.39, 87.42, 93.86, 97.27, 103.86, 112.62, 120.80, 129.09, 135.97, 142.33, 146.62, 154.59, 160.44, 168.05, 176.89, 180.40, 188.91, 192.56, 196.45, 204.59, 208.55, 210.76]
# final_title = "Tate McRae - Greedy"
# filename = "original"
# keywords = []
# descriptioner = Description(keywords)
# video_title = descriptioner.Title(final_title, filename)
# descriptioner.Descriptioner(final_title, tag_list)