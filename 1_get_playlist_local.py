import os
import mutagen as Files
from pathlib import Path

#path
caminhonome = (r'C:\Users\Plus\Desktop\Musik\House Vol.1 - Copy')

#setup
def get_playlist(folder):
    
    setup = []
    folder_path = Path(folder)
    #check folder error
    if not folder_path.exists():
        print(f'A pasta {folder} não foi encontrada.')
        return setup

    #search format
    extensions = ['.mp3','.wav']
    files_found = []

    #search files
    for ext in extensions:
        files_found.extend(list(folder_path.glob(f'**/*{ext}')))
    #check file error
    if not files_found:
        print(f'Nenhum arquivo de áudio encontrado na pasta {folder}')
        return []
    
    #setup 
    tracklist = []
    #get metadata
    for file_path in files_found:
        try: 
            audio = Files.File(file_path)
            if audio is None:
                continue

            #fallback: extract file name (Artist - Title)
            artist_default = "Unknown Artist"
            title_default = file_path.stem

            parts = file_path.stem.split('-', 1)
            if len(parts) == 2:
                artist_default = parts[0].strip()
                title_default = parts[1].strip()
            
            #metadatas with fallback
            metadata = {
                'file_name': file_path.name,
                'path': str(file_path),
                'format': file_path.suffix.lower(),
                'title': title_default,
                'artist': artist_default, 
                'BPM': 'Unknown',
                'Key': 'Unknown',
                'Year': 'Unknown',
                'Genre': 'Unknown'
            }

            #metadata with tags
            if audio.tags is not None:
                if metadata['format'] == '.mp3':
                    metadata['title'] = audio.tags.get('TIT2', [metadata['title']])[0]
                    metadata['artist'] = audio.tags.get('TPE1', [metadata['artist']])[0]
                    metadata['BPM'] = audio.tags.get('TBPM', [metadata['BPM']])[0]
                    metadata['Key'] = audio.tags.get('TKEY', [metadata['Key']])[0]
                    metadata['Year'] = audio.tags.get('TYER', [metadata['Year']])[0] #need to check! not found
                    metadata['Genre'] = audio.tags.get('TCON', [metadata['Genre']])[0]

                elif metadata['format'] == '.wav':
                    metadata['title'] = audio.tags.get('TITLE', [metadata['title']])[0]
                    metadata['artist'] = audio.tags.get('ARTIST', [metadata['artist']])[0]
                    metadata['Year'] = audio.tags.get('YEAR', [metadata['Year']])[0] #need to check! not found
                    metadata['Genre'] = audio.tags.get('GENRE', [metadata['Genre']])[0] #need to check! not found


            tracklist.append(metadata)

        #check reading error
        except Exception as e:
            print(f'Erro ao processar o arquivo {file_path}: {e}')

    return tracklist

#exec
my_tracklist = get_playlist(caminhonome)

#print tracks (count)
print(f'Total de faixas encontradas: {len(my_tracklist)}')

#print tracks (data)
print(f'{my_tracklist}')

                #metadata = audio.tags
                #if metadata is not None:
                   # if file_path.suffix == '.mp3':
                   #metadata = {
                        #'file_name': file_path.name,
                        #'path': str(file_path), 
                        #'title': audio.get('TIT2',[file_path.stem])[0],
                        #'artist': audio.get('TPE1',[file_path.stem])[0]
                   # }
                