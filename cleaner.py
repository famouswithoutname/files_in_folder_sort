import pathlib
import shutil
import sys


video = ['AVI', 'MP4', 'MOV', 'MKV']
image = ['JPEG', 'PNG', 'JPG', 'SVG']
doc = ['DOC', 'DOCX', 'TXT', 'PDF', 'XLSX', 'PPTX']
music = ['MP3', 'OGG', 'WAV', 'AMR']
arch = ['ZIP', 'GZ', 'TAR']
files_formats = []
tree = {'Videos': [], 'Images': [], 'Documents': [], 'Songs': [], 'Archives': []}
def normalize(name):
    CYRILLIC_SYMBOLS = "абвгдеёжзийклмнопрстуфхцчшщъыьэюяєіїґ"
    TRANSLATION = ("a", "b", "v", "g", "d", "e", "e", "j", "z", "i", "j", "k", "l", "m", "n", "o", "p", "r", "s", "t", "u",
               "f", "h", "ts", "ch", "sh", "sch", "", "y", "", "e", "yu", "ya", "je", "i", "ji", "g")

    TRANS = {}

    for cs, tr in zip(CYRILLIC_SYMBOLS, TRANSLATION):
        TRANS[ord(cs)] = tr
        TRANS[ord(cs.upper())] = tr.capitalize()


    trans_name = ""
    for i in name:
        if i in ['!','@','#','$','%','^','&','*','(',')','-','=','+','[',']','{','}',';',':','"',"'",'<','>',',','.','?','/','\\','|','`','~',' ']:
            trans_name = trans_name + "_"
        elif ord(i) >= 65 and ord(i) <= 90 or ord(i) >= 97 and ord(i) <= 122 or ord(i) >= 48 and ord(i) <= 57:
            trans_name = trans_name + i  
        else:
            for key,val in TRANS.items():
                if ord(i) == key:
                    trans_name = trans_name + val
    return trans_name

    
def sort (path, counter = 0):
    p = pathlib.Path(path)  
    if p.exists() : # проверяем существует ли путь к файлу/папке
        files = []
        if counter > 0:
            tree['Videos' + f'/{p.name}'] = []
            tree['Images' + f'/{p.name}'] = []
            tree['Documents' + f'/{p.name}'] = []
            tree['Songs' + f'/{p.name}'] = []
            tree['Archives' + f'/{p.name}'] = []
        for f in p.iterdir(): # перебираем все файлы в папке
            files.append(f.name)
            if f.is_file() : #если это файл
                fileformat = f.suffix.upper()
                fileformat = fileformat.replace('.','')
                files_formats.append(fileformat)
                normalized_name = normalize(f.stem) + f.suffix
                # Видео
                if fileformat in video and counter == 0:
                    
                    pathlib.Path(path + '/Videos').mkdir(parents=True, exist_ok=True)
                    shutil.move(f'{path}/{f.name}', f'{path}/Videos/{normalized_name}')
                    tree['Videos'].append(normalized_name)
                elif fileformat in video and counter > 0:
                    
                    pathlib.Path(path + '/Videos').mkdir(parents=True, exist_ok=True)
                    shutil.move(f'{path}/{f.name}', f'{path}/Videos/{normalized_name}') 
                    tree['Videos' + f'/{p.name}'].append(normalized_name)
                # Изображения
                if fileformat in image and counter == 0:
                    pathlib.Path(path + '/Images').mkdir(parents=True, exist_ok=True)
                    shutil.move(f'{path}/{f.name}', f'{path}/Images/{normalized_name}')
                    tree['Images'].append(normalized_name)
                elif fileformat in image and counter > 0:
                    
                    pathlib.Path(path + '/Images').mkdir(parents=True, exist_ok=True)
                    shutil.move(f'{path}/{f.name}', f'{path}/Images/{normalized_name}')
                    tree['Images' + f'/{p.name}'].append(normalized_name)

                # Документы
                if fileformat in doc and counter == 0:
                    
                    pathlib.Path(path + '/Documents').mkdir(parents=True, exist_ok=True)
                    shutil.move(f'{path}/{f.name}', f'{path}/Documents/{normalized_name}')
                    tree['Documents'].append(normalized_name)
                
                elif fileformat in doc and counter > 0:
                    
                    pathlib.Path(path + '/Documents').mkdir(parents=True, exist_ok=True)
                    shutil.move(f'{path}/{f.name}', f'{path}/Documents/{normalized_name}')        
                    tree['Documents' + f'/{p.name}'].append(normalized_name)    
                
                # Музыка
                if fileformat in music and counter == 0:
                   
                    pathlib.Path(path + '/Songs').mkdir(parents=True, exist_ok=True)
                    shutil.move(f'{path}/{f.name}', f'{path}/Songs/{normalized_name}')
                    tree['Songs'].append(normalized_name)
                
                elif fileformat in music and counter > 0:
                    
                    pathlib.Path(path + '/Songs').mkdir(parents=True, exist_ok=True)
                    shutil.move(f'{path}/{f.name}', f'{path}/Songs/{normalized_name}')
                    tree['Songs' + f'/{p.name}'].append(normalized_name)    
                # Архивы
                if fileformat in arch and counter == 0:
                    
                    pathlib.Path(path + '/Archives').mkdir(parents=True, exist_ok=True)
                    shutil.unpack_archive(f'{path}/{f.name}', f'{path}/Archives/{normalized_name}')
                    tree['Archives'].append(normalized_name)
                
                elif fileformat in arch and counter > 0:
                    
                    pathlib.Path(path + '/Archives').mkdir(parents=True, exist_ok=True)
                    shutil.unpack_archive(f'{path}/{f.name}', f'{path}/Archives/{normalized_name}')
                    tree['Archives' + f'/{p.name}'].append(normalized_name)    

            elif f.is_dir() : # если папка
                newpath = path + "/" + f.name
                files = [] 
                
                if f.name not in ['Videos', 'Images', 'Documents', 'Songs', 'Archives']:
                    print("Зашли в папку!" + f.name)
                    #проверяем содержимое папки
                    for fif in pathlib.Path(newpath).iterdir():
                        files.append(fif.name)
                    
                    if files == []:
                        print("Folder empty. Delete!" + f.name)
                        pathlib.Path(newpath).rmdir()
                    sort(newpath, counter + 1)

            else :
                return None
    else:
        print("Wrong way")
        return None
    

def clear():
    path = sys.argv[1]
    if path == '':
        print("You didn't write the way")
    else:
        sort(path)
        print(files_formats)
        for key,val in tree.items():
            print(f'{key} : {val}')

if __name__ == "__main__":
    
    clear()