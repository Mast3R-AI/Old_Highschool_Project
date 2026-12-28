import subprocess

class SaveData: #klasa wywolywana w pliku glownym zapisujaca dane
    def __init__(self, data_set):
        filename = "data/data.txt"
        komenda = f'echo {data_set} >> {filename}'
        subprocess.run(komenda, shell=True)