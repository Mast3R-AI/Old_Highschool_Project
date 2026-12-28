class ClearText:
    def Extract_Author_and_title(self, file_filename):
        self.file_filename = file_filename
        with open('content/file.txt', 'r', encoding='utf-8') as t:
            for line in t:
                if 'Description' in line:
                    line0, line = line.split("content=\"")
                    line, line0 = line.split("- tekst piosenki, tłumaczenie piosenki i teledysk.")
                    line = line.strip()
                    line = line.replace("&#039;", "'")
                    line = line.replace("?" , "")
                    line = line.replace("[Official Video]", "")
                    print(line)
                    return line
    
    def ExtractText(self):
        start_status = False
        self.list_of_lines = []
        with open('content/file.txt', 'r', encoding='utf-8') as t:
            for line_number, line in enumerate(t):
                if '<h2 class="mb-2">Tekst piosenki:</h2>' in line:
                    start_status = True
                elif start_status:
                    if 'Dodaj interpretację do tego tekstu' in line:
                        break
                    else:
                        self.list_of_lines.append(line)
            if not start_status:
                print("Nie znaleziono w ExtractText!!! PROBLEM")
        self.SaveText()
        self.Extract_Original_Lyrics()
        self.Transalted_lyrics()

    def SaveText(self):
        with open('content/file.txt', 'w', encoding='utf-8') as t:
            for line in self.list_of_lines:
                if line != '' and "[" not in line and "Ref" not in line and "ref" not in line:
                    clean_line = line.strip()
                    clean_line = clean_line.replace('<br />', '\n').replace('<div class="inner-text">', '').replace('</div>', '')
                    t.write(clean_line)
    
    def Extract_Original_Lyrics(self):
        temp_list_lines = []
        temp_line = ""

        with open("content/file.txt", "r", encoding="utf-8") as t:
            for line in t:
                if "<" in line:
                    temp_line = line.split("<")[0]  # Pobierz tekst przed znakiem "<"
                    break  # Przerwij pętlę po znalezieniu znaku "<"
                else:
                    if line != "\n":
                        temp_list_lines.append(line)  # Zapisz linie, które nie zawierają "<"

        with open(f"content/{self.file_filename}", "w", encoding="utf-8") as t:
            t.write("".join(temp_list_lines) + temp_line)
    
    def Transalted_lyrics(self):
        with open("content/file.txt", "r", encoding="utf-8") as file:
            content = file.read()

        # Fragmenty tekstu, pomiędzy którymi chcesz zapisywać tekst
        poczatkowy_fragment = 'Pokaż tłumaczenie'
        koncowy_fragment = "Historia edycji tłumaczenia"

        start_index = content.find(poczatkowy_fragment)
        end_index = content.find(koncowy_fragment)

        if start_index != -1 and end_index != -1:
            start_index += len(poczatkowy_fragment)
            end_index -= len(koncowy_fragment)
            translated_text = content[start_index:end_index]  # Tekst pomiędzy fragmentami
            translated_text = translated_text[translated_text.find("<div class=\"inner-text \">") + len("<div class=\"inner-text \">"):]
            translated_text = translated_text[:translated_text.find("<p>&nbsp;</p>")]

            list_of_lines = []
            for line in translated_text:
                if line != '' and "[" not in line:
                    line = line.strip()
                    list_of_lines.append(line)

            # Zapisz tekst pomiędzy fragmentami do pliku
            with open("content/translated.txt", "w", encoding="utf-8") as output_file:
                output_file.write("".join(list_of_lines))
        else:
            print("Nie znaleziono fragmentów tekstu.")