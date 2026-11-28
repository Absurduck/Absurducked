import cloudscraper
import json
from constants import BASE_GENIUS, HEADERS
from telebot import types
import re
from bs4 import BeautifulSoup as bs

class GeniusScraper:
    def __init__(self, query, branch):
        self.query = query
        self.scraper = cloudscraper.create_scraper(delay=10, browser={'custom': HEADERS['User-Agent']})
        self.branch = branch
        self.current_index = 0
        self.songs_matched = self.get_matches()
        self.songs_markup = None
        self.info_markup = self.get_info_markup()
        self.get_songs_markup()
        self.song_info = {}
        self.album_info = {}
        
    def get_matches(self):
        songs_matched = {}
        counter = 1
        with self.scraper as s: # 10 songs per page
            url = f'{BASE_GENIUS}search/{self.branch}?page=1&per_page=10&q={self.query.strip()}'
            r = s.get(url)
            if r.status_code == 200:
                parsed_json = json.loads(r.text)
                for hit in parsed_json['response']['sections'][0]['hits']:
                    songs_matched[str(counter)] = [
                                        hit['result']['full_title'].replace('by', '-'),
                                        hit['result']['id']
                                        ]
                    counter += 1
        return songs_matched

    def get_songs_markup(self):
        markup = types.InlineKeyboardMarkup()
        for key in list(self.songs_matched.keys())[self.current_index:self.current_index+5]:
            markup.row(types.InlineKeyboardButton(text=self.songs_matched[key][0], callback_data='selected' + key))
        if len(self.songs_matched.keys()) > 5 and self.current_index < 5:
            markup.row(types.InlineKeyboardButton(text='➡️', callback_data='right'))
        elif self.current_index >= 5 and self.current_index < len(self.songs_matched.keys()) - 5:
            markup.row(types.InlineKeyboardButton(text='⬅️', callback_data='left'), types.InlineKeyboardButton(text='➡️', callback_data='right'))
        elif len(self.songs_matched.keys()) != 0 and self.current_index >= 5:
            markup.row(types.InlineKeyboardButton(text='⬅️', callback_data='left'))
        if len(self.songs_matched.keys()) == 0:
            markup.row(types.InlineKeyboardButton(text='No results found', callback_data='ignore')) 
        if self.branch == 'song':
            markup.row(types.InlineKeyboardButton(text='Genius ✅', callback_data='genius_search'),
                        types.InlineKeyboardButton(text='أنغامي ☑️', callback_data='anghami_search'))
            # markup.row(types.InlineKeyboardButton(text='Songtell ☑️ (For songs meanings!)', callback_data='st_search'))
        markup.row(types.InlineKeyboardButton(text='Close', callback_data='result_no'))
        self.songs_markup = markup
    
    def get_info_markup(self):
        markup = types.InlineKeyboardMarkup([
            [types.InlineKeyboardButton(text='About the song', callback_data='info_about'),
             types.InlineKeyboardButton(text='Album tracklist', callback_data='info_album'),
            ],
            [types.InlineKeyboardButton(text='Done', callback_data='click_done')]
            ])
        return markup
    
    async def get_song(self, song_id):
        r = self.scraper.get(f'{BASE_GENIUS}songs/{song_id}', headers=HEADERS)
        if r.status_code == 200:
            parsed_json = json.loads(r.text)['response']['song']
            self.song_info['id'] = song_id
            self.song_info['full_title'] = parsed_json['full_title'].replace('by', '-')
            self.song_info['description'] = parsed_json['description_preview']
            self.song_info['image'] = parsed_json['song_art_image_url']
            self.song_info['date'] = parsed_json['release_date_for_display']
            if parsed_json.get('album'):
                self.song_info['album_path'] = parsed_json['album']['url'].split('genius.com')[1] 
            
        ly = self.scraper.get(f'https://genius.com/songs/{song_id}/embed.js', headers=HEADERS)
        if ly.status_code == 200:
            pattern = r'<div class=\\\\\\"rg_embed_body\\\\\\">.*?div>'
            match = re.search(pattern, ly.text)
            if match:
                matched = match.group(0)
                clean = matched.replace('\\\\\\', '').replace('\\\\', '\\').replace('\\/', '/').replace('<br>', '\n').replace('\\n', '')
                soup = bs(clean, features='lxml')
                lyrics = soup.text.strip()
                self.song_info['lyrics'] = lyrics
        
        if "album_path" in self.song_info:
            album = self.scraper.get(f'{BASE_GENIUS}page_data/album?page_path={self.song_info["album_path"]}', headers=HEADERS)
            if album.status_code == 200:
                parsed_json = json.loads(album.text)['response']['page_data']
                self.album_info['image'] = parsed_json['album']['cover_art_url']
                self.album_info['name'] = parsed_json['album']['name']
                self.album_info['description'] = parsed_json['album']['description_preview']
                self.album_info['date'] = parsed_json['album']['release_date_for_display']
                tracks = {}
                for i, track in enumerate(parsed_json['album_appearances']):
                    tracks[str(i)] = [track['song']['title'], track['song']['id']]
                self.album_info['tracks'] = tracks
