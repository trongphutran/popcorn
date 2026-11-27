import os, discord, gspread, datetime as dt
from discord.ext import tasks
from zoneinfo import ZoneInfo
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("DISCORD_TOKEN")
text_channel_id = int(os.getenv("TEXT_CHANNEL_ID"))       # kênh để bot gửi tin
voice_channel_id = int(os.getenv("VOICE_CHANNEL_ID"))     # kênh voice Phim
sheet_name = os.getenv("SHEET_NAME")
time_zone = ZoneInfo("Asia/Ho_Chi_Minh")  # múi giờ VN

gc = gspread.service_account(filename="key.json")
intents = discord.Intents.default()
client = discord.Client(intents=intents)

# Chạy mỗi ngày lúc 9:00 giờ VN
@tasks.loop(time=dt.time(hour=9, minute=0, tzinfo=time_zone))
async def remind():
    today = dt.datetime.now(time_zone).strftime("%Y-%m-%d")
    rows = gc.open(sheet_name).sheet1.get_all_values()[1:]  # bỏ dòng tiêu đề
    films = [r[1] for r in rows if r and r[0] == today]
    if not films:
        return
    ch = client.get_channel(text_channel_id)
    await ch.send(
        f"Lịch phát sóng hôm nay `{today}`: `{', '.join(films)}`\n"
        f"Tại kênh <#{voice_channel_id}>\n"
        f"Welcome!!!"
    )

@client.event
async def on_ready():
    if not remind.is_running():
        remind.start()

client.run(token)