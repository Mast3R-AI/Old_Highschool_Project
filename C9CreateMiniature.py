from PIL import Image, ImageDraw, ImageFont

class Miniature:
    def __init__(self, final_title, font_file):
        index = final_title.find(" - ") # Find the index of the first occurrence of " - "
        if index != -1: # Split the string based on the found index
            author = final_title[:index]
            title = final_title[index + len(" - "):]

        image = Image.open('content/obraz.jpg')

        # Zmiana rozmiaru na 1280x720 pikseli
        image = image.resize((1280, 720))
        draw = ImageDraw.Draw(image)

        print("dlugosc tytulu wynosi: ", len(title))
        if len(title) <= 11:
            title_size = 225
        elif len(title) <= 18:
            title_size = 160
        elif len(title) <= 25:
            title_size = 123
        elif len(title) <= 30:
            title_size = 105
        # else:
        #     title_size = 75
            
        author_size = 150 - len(author)
        print(f"dlugosc autora wynosi: {len(author)}")
        double_author = [author]
        if len(author) > 10:
            author_size = 130
            if len(author) > 20:
                author_size = 110
                if len(author) > 30:
                    author_size = 90
                    index = len(author) // 2
                    smaller_part_of_line = author[index:]
                    correct_index = smaller_part_of_line.find(' ') + index

                    line1 = author[:correct_index]
                    line2 = author[correct_index + 1:]
                    
                    double_author[0] = (line1 + "\n")
                    double_author.append(line2 + "\n")

        font_title = ImageFont.truetype(f'content/{font_file}', size=title_size)
        font_author = ImageFont.truetype(f'content/{font_file}', size=author_size)

        # Obliczenie szerokości tekstu
        text_bbox_title = draw.textbbox((0, 0), title, font=font_title)
        text_width_title = text_bbox_title[2] - text_bbox_title[0]

        text_bbox_author = draw.textbbox((0, 0), "".join(double_author), font=font_author)
        text_width_author = text_bbox_author[2] - text_bbox_author[0]

        # Obliczenie pozycji tekstu na środku obrazu
        title_x = (1280 - text_width_title) // 2
        author_x = (1280 - text_width_author) // 2

        # Dodanie tekstu na obrazie
        draw.text((title_x, 125), title, fill='black', font=font_title)
        draw.text((author_x, 350), "".join(double_author), fill='white', font=font_author, stroke_width=5, stroke_fill="black")

        image.save('data/miniaturka.jpg')


# final_title = "Tate McRae - Greedy"
# final_title = "Sanah - Jestem twoją bajką"
# font_file = "SansitaSwashed.ttf"
# Miniature(final_title, font_file) #testy