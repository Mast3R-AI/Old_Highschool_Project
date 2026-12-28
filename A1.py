from A2Tkinter import Tkinter_window
from C1Download import Download
from C2Keywords import Keywords
from C3GetText import GetText
from C4ClearText import ClearText
from C5FixAudio import FixAudio
from C6Pygame import PygameWindow
from C7Database import SaveData
from C8CreateDescription import Description
from C10CreateFinalFiles import Main_Create
from C9CreateMiniature import Miniature

tkinter = Tkinter_window()
try:
    youtube_url, website_url = tkinter.get_links()
    print(youtube_url)
    print(type(youtube_url))
    print(website_url)
except Exception as e:
    if str(e) == "cannot unpack non-iterable NoneType object":
        print("Nie wprowadzono wszystkich danych do okna")
        print(e)
        exit()

file_filename = "original.txt"
font_file = "SansitaSwashed.ttf"
downloader = Download(youtube_url)
downloader.InstantDownloadAudio()

key = Keywords()
keywords = key.GetKeywords(youtube_url)

if "tekstowo.pl" in website_url:
    GetText(website_url) #get html code from website
    cleaner = ClearText()
    final_title = cleaner.Extract_Author_and_title(file_filename)
    cleaner.ExtractText()  
else:
    print(website_url)
    with open('content/file.txt', 'w', encoding='utf-8') as t:
        t.write(website_url)
    tkinter.Input_Author_and_Title()
    final_title = tkinter.return_final_title()
    print(final_title)
    #take title and author

FixAudio()

tag_list = []
window = PygameWindow()
tag_list = window.TagList()
print(f"final list of tag's {tag_list}")
if tag_list == []:
    print("There are no tags to use. The video will have no text.")
else: #saving data only when the tag list is not empty, so that there is no error
    if "tekstowo.pl" in website_url:
        data_set = youtube_url + "#" + website_url + "#" + ', '.join(map(str, tag_list))
        SaveData(data_set) #Zapisanie danych w pliku txt o nazwie data.txt


descriptioner = Description(keywords)
Miniature(final_title, font_file) #create a miniature
descriptioner.Descriptioner(final_title, tag_list) #create a description
status = True
for filename in ["original"]: # "original", "translated" those are two options. translated is for a case when you attach automated translator and then you can automatically create translated versions of lyrics
    print(filename)
    video_title = descriptioner.Title(final_title, filename)
    Main_Create(tag_list, filename, video_title, font_file)
