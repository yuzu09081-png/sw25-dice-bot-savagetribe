import discord
from discord import app_commands
import os
import random
from flask import Flask
from threading import Thread

# --- 1. Replit用 停止防止サーバー ---
app = Flask('')
@app.route('/')
def home(): return "Bot (Savage Tribe Edition) is running!"
def run(): app.run(host='0.0.0.0', port=8080)
def keep_alive(): Thread(target=run).start()

# --- 2. ボット設定 ---
TOKEN = os.getenv('DISCORD_BOT_TOKEN')
intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

# --- 3. ダイス関数 ---
def r1(): return random.randint(1, 6)
def r2(): return random.randint(2, 12)

@client.event
async def on_ready():
    await tree.sync()
    print(f'起動成功: {client.user.name}')

# --- 4. コマンド群 ---

# -- 経歴系 --
@tree.command(name="ksavagetribecareer", description="蛮族の経歴を振るよ")
async def ksavagetribecareer(interaction: discord.Interaction):
    # 表C固定
    await interaction.response.send_message(f"蛮族の経歴 C-{r1()}-{r1()}")

@tree.command(name="ksavagetribecoexistencecareer", description="人族と共存中蛮族の経歴を振るよ")
async def ksavagetribecoexistencecareer(interaction: discord.Interaction):
    # 表AまたはBからランダム
    c1 = random.choice(["A", "B"])
    await interaction.response.send_message(f"人族と共存中蛮族の経歴 {c1}-{r1()}-{r1()}")

# -- 種族ステータス (12種) --
@tree.command(name="kdiabolo", description="種族ディアボロを振るよ")
async def kdiabolo(interaction: discord.Interaction):
    # Fに+6
    await interaction.response.send_message(f"種族ディアボロ A{r2()},B{r2()},C{r2()},D{r2()},E{r1()},F{r1()+6}")

@tree.command(name="kdrake", description="種族ドレイクを振るよ")
async def kdrake(interaction: discord.Interaction):
    # Eに+6
    await interaction.response.send_message(f"種族ドレイク A{r1()},B{r1()},C{r2()},D{r2()},E{r2()+6},F{r2()}")

@tree.command(name="kbasilisk", description="種族バジリスクを振るよ")
async def kbasilisk(interaction: discord.Interaction):
    # Aに+6
    await interaction.response.send_message(f"種族バジリスク A{r1()+6},B{r2()},C{r2()},D{r2()},E{r1()},F{r1()}")

@tree.command(name="kdarktroll", description="種族ダークトロールを振るよ")
async def kdarktroll(interaction: discord.Interaction):
    # Dに+6
    await interaction.response.send_message(f"種族ダークトロール A{r2()},B{r1()},C{r2()},D{r2()+6},E{r1()},F{r2()}")

@tree.command(name="karbol", description="種族アルボルを振るよ")
async def karbol(interaction: discord.Interaction):
    # Dに+3 ※元ファイルではD(kdarbol4)が1d6の結果
    await interaction.response.send_message(f"種族アルボル A{r2()},B{r2()},C{r1()},D{r1()+3},E{r2()},F{r2()}")

@tree.command(name="kbabayaga", description="種族バーバヤガーを振るよ")
async def kbabayaga(interaction: discord.Interaction):
    # Fに+6
    await interaction.response.send_message(f"種族バーバヤガー A{r2()},B{r1()},C{r1()},D{r1()},E{r2()},F{r1()+6}")

@tree.command(name="kcentaur", description="種族ケンタウロスを振るよ")
async def kcentaur(interaction: discord.Interaction):
    # Aに+6
    await interaction.response.send_message(f"種族ケンタウロス A{r2()+6},B{r1()},C{r2()},D{r2()},E{r1()},F{r2()}")

@tree.command(name="kscissorscorpion", description="種族シザースコーピオンを振るよ")
async def kscissorscorpion(interaction: discord.Interaction):
    # Aに+6
    await interaction.response.send_message(f"種族シザースコーピオン A{r1()+6},B{r1()},C{r2()},D{r2()},E{r2()},F{r2()}")

@tree.command(name="kdawn", description="種族ドーンを振るよ")
async def kdawn(interaction: discord.Interaction):
    # Aに+6
    await interaction.response.send_message(f"種族ドーン A{r2()+6},B{r2()},C{r1()},D{r2()},E{r2()},F{r1()}")

@tree.command(name="kkobold", description="種族コボルトを振るよ")
async def kkobold(interaction: discord.Interaction):
    # 補正なし
    await interaction.response.send_message(f"種族コボルト A{r2()},B{r2()},C{r1()},D{r1()},E{r2()},F{r2()}")

# --- 5. 実行 ---
if __name__ == "__main__":
    keep_alive()
    if TOKEN:
        client.run(TOKEN)
    else:
        print("エラー: DISCORD_BOT_TOKEN が設定されていません。")