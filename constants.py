import os
from dotenv import load_dotenv
load_dotenv()

HEADERS = {
    'User-Agent' : 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36',
}

HEADERS_URBAN = {
    'Referer': 'https://www.urbandictionary.com/',
    'User-Agent' : 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36',
}

HEADERS_SP = {
    'Referer': 'https://sp-today.com/',
    'User-Agent' : 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36',
}

API_KEY = os.getenv("API_KEY")

BASE_GENIUS = 'https://genius.com/api/'
BASE_ANGHAMI = 'https://api.anghami.com/gateway.php?type=GETSearchResults&page=0&intra=true&output=jsonhp&disablecountryfilter=true&lang=ar&language=ar&web_medium=Web+Lyrics&filter_type=kalimat&count=18&query='
BASE_SONGTELL = 'https://www.songtell.com/_next/data/1joJU70PyJzZo5TqLzqQl/en/'
BASE_LRC = 'https://lrclib.net/api/'

BASE_URBAN = "https://api.urbandictionary.com/v0/autocomplete-extra?term="
BASE_SP = 'https://api-v2.sp-today.com/api/v1/'
BASE_OTD = 'https://www.britannica.com/on-this-day'

BASE_YTS_LIST = 'https://movies-api.accel.li/api/v2/list_movies.json?query_term='
BASE_YTS_DETAILS = 'https://movies-api.accel.li/api/v2/movie_details.json?movie_id='
BASE_OSUBS = 'https://www.opensubtitles.org/libs/suggest.php?format=json3&SubLanguageID=null&MovieName=' 
BASE_OSUBS_FILES = 'https://www.opensubtitles.org/en/search/sublanguageid-'
BASE_OSUBS_TV = 'https://dl.opensubtitles.org/en/download/s/sublanguageid-'

BASE_BOOKS_SEARCH = 'https://oceanofpdf.com/wp-admin/admin-ajax.php'
BASE_BOOKS_GET = 'https://degital5.com/Please-Wait-Your-Resource-is-Loading.php'

CHATID = os.getenv("CHATID")
