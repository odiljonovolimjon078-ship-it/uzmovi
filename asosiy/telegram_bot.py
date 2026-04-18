from aiogram import Bot, Dispatcher, executor, types
import requests

BOT_TOKEN = "8260666017:AAGb15QDMxx1DRh7eslwF_mQHPWCtejl1AE"
OMDB_API_KEY = "a127544d"

def get_movie(title):
    url = "http://www.omdbapi.com/"
    params = {
        "apikey": OMDB_API_KEY,
        "t": title,
        "type": "movie",
    }
    r = requests.get(url, params=params).json()
    if r.get("Response") == "False":
        print("❌ Film topilmadi")
        return None
    else:
        print("🎬", r.get("Title"), r.get("Year"))
        print("Poster:", r.get("Poster"))
        return r

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer("🎬 Kino nomini yozing, masalan: Interstellar, Titanic, It…")


@dp.message_handler()
async def search_movie(message: types.Message):
    query = message.text  
    url = "http://www.omdbapi.com/"
    params = {
        "apikey": OMDB_API_KEY,
        "type": "movie",
        "s": query,
    }

    r = requests.get(url, params=params).json()
    movies = r.get("Search", [])

    if not movies:
        await message.answer("❌ Film topilmadi")
        return

    for movie in movies[:1]:
        title = movie.get("Title")
        year = movie.get("Year")
        poster = movie.get("Poster")
        link = f"https://uzmovi.tv/search?q={title}&clk="

        text = f"🎬 <b>{title}</b>\n📅 {year}"
        kb = types.InlineKeyboardMarkup()
        kb.add(types.InlineKeyboardButton("▶️ Uzmovi’da ko‘rish", url=link))

        if poster != "N/A":
            await message.answer_photo(
                photo=poster,
                caption=text,
                reply_markup=kb,
                parse_mode="HTML"
            )
        else:
            await message.answer(text, reply_markup=kb, parse_mode="HTML")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)



