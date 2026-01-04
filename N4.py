import random
import discord
from openai import OpenAI
import os
import asyncio

# =========================
#  KONFIGURASI & SETUP
# =========================
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN_N4")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY_N4")

client_llm = OpenAI(api_key=OPENAI_API_KEY)

intents = discord.Intents.default()
intents.message_content = True
bot = discord.Client(intents=intents)

# =========================
#  DATABASE KANJI & KOTOBA
# =========================
# (Data tetap sama seperti sebelumnya)
kanji_n4 = [
    # Manusia & Pekerjaan
    {"kanji":"員","onyomi":"イン","kunyomi":"","arti":"anggota, karyawan"},
    {"kanji":"仕","onyomi":"シ","kunyomi":"つか(える)","arti":"melayani, tugas"},
    {"kanji":"事","onyomi":"ジ","kunyomi":"こと","arti":"hal, urusan, sesuatu"},
    {"kanji":"者","onyomi":"シャ","kunyomi":"もの","arti":"orang (profesi)"},
    {"kanji":"運","onyomi":"ウン","kunyomi":"hako(bu)","arti":"keberuntungan, mengangkut"},
    {"kanji":"医","onyomi":"イ","kunyomi":"","arti":"dokter, medis"},
    {"kanji":"始","onyomi":"シ","kunyomi":"はじ(める)","arti":"mulai"},
    {"kanji":"終","onyomi":"シュウ","kunyomi":"お(わる)","arti":"selesai, akhir"},

    # Alam & Tempat
    {"kanji":"地","onyomi":"チ・ジ","kunyomi":"","arti":"tanah, bumi"},
    {"kanji":"図","onyomi":"ズ・ト","kunyomi":"はか(る)","arti":"gambar, peta, rencana"},
    {"kanji":"池","onyomi":"チ","kunyomi":"いけ","arti":"kolam"},
    {"kanji":"京","onyomi":"キョウ","kunyomi":"みやこ","arti":"ibu kota"},
    {"kanji":"都","onyomi":"ト・ツ","kunyomi":"みやこ","arti":"kota besar, ibu kota"},
    {"kanji":"町","onyomi":"チョウ","kunyomi":"まち","arti":"kota, kota kecil"},
    {"kanji":"村","onyomi":"ソン","kunyomi":"むら","arti":"desa"},
    {"kanji":"海","onyomi":"カイ","kunyomi":"うみ","arti":"laut"},
    {"kanji":"風","onyomi":"フウ","kunyomi":"かぜ","arti":"angin, gaya"},

    # Waktu & Arah
    {"kanji":"昼","onyomi":"チュウ","kunyomi":"ひる","arti":"siang"},
    {"kanji":"夜","onyomi":"ヤ","kunyomi":"よ・よる","arti":"malam"},
    {"kanji":"夕","onyomi":"セキ","kunyomi":"ゆう","arti":"sore"},
    {"kanji":"曜","onyomi":"ヨウ","kunyomi":"","arti":"hari dalam seminggu"},
    {"kanji":"春","onyomi":"シュン","kunyomi":"はる","arti":"musim semi"},
    {"kanji":"夏","onyomi":"カ","kunyomi":"なつ","arti":"musim panas"},
    {"kanji":"秋","onyomi":"シュウ","kunyomi":"あき","arti":"musim gugur"},
    {"kanji":"冬","onyomi":"トウ","kunyomi":"ふゆ","arti":"musim dingin"},

    # Pergerakan & Tindakan
    {"kanji":"走","onyomi":"ソウ","kunyomi":"はし(る)","arti":"berlari"},
    {"kanji":"歩","onyomi":"ホ","kunyomi":"ある(く)","arti":"berjalan"},
    {"kanji":"止","onyomi":"シ","kunyomi":"と(まる)","arti":"berhenti"},
    {"kanji":"動","onyomi":"ドウ","kunyomi":"うご(く)","arti":"bergerak"},
    {"kanji":"働","onyomi":"ドウ","kunyomi":"はたら(く)","arti":"bekerja"},
    {"kanji":"使","onyomi":"シ","kunyomi":"つか(う)","arti":"menggunakan"},
    {"kanji":"送","onyomi":"ソウ","kunyomi":"おく(る)","arti":"mengirim"},
    {"kanji":"洗","onyomi":"セン","kunyomi":"あら(う)","arti":"mencuci"},
    {"kanji":"急","onyomi":"キュウ","kunyomi":"いそ(ぐ)","arti":"cepat, buru-buru"},
    {"kanji":"開","onyomi":"カイ","kunyomi":"あ(ける)・ひら(く)","arti":"membuka"},
    {"kanji":"閉","onyomi":"ヘイ","kunyomi":"し(める)・と(じる)","arti":"menutup"},

    # Pemikiran & Perasaan
    {"kanji":"思","onyomi":"シ","kunyomi":"おも(う)","arti":"berpikir"},
    {"kanji":"考","onyomi":"コウ","kunyomi":"かんが(える)","arti":"memikirkan, mempertimbangkan"},
    {"kanji":"知","onyomi":"チ","kunyomi":"し(る)","arti":"tahu, mengetahui"},
    {"kanji":"引","onyomi":"イン","kunyomi":"ひ(く)","arti":"menarik"},
    {"kanji":"心","onyomi":"シン","kunyomi":"こころ","arti":"hati, jiwa"},
    {"kanji":"安","onyomi":"アン","kunyomi":"やす(い)","arti":"murah, tenang, aman"},

    # Kata Sifat & Kondisi
    {"kanji":"暗","onyomi":"アン","kunyomi":"くら(い)","arti":"gelap"},
    {"kanji":"明","onyomi":"メイ","kunyomi":"あか(るい)","arti":"terang, jelas"},
    {"kanji":"広","onyomi":"コウ","kunyomi":"ひろ(い)","arti":"luas"},
    {"kanji":"多","onyomi":"タ","kunyomi":"おお(い)","arti":"banyak"},
    {"kanji":"少","onyomi":"ショウ","kunyomi":"すく(ない)・すこ(し)","arti":"sedikit"},
    {"kanji":"重","onyomi":"ジュウ・チョウ","kunyomi":"おも(い)","arti":"berat, tumpuk"},
    {"kanji":"軽","onyomi":"ケイ","kunyomi":"かる(い)","arti":"ringan"},
    {"kanji":"早","onyomi":"ソウ","kunyomi":"はや(い)","arti":"cepat (waktu), pagi-pagi"},
    {"kanji":"太","onyomi":"タイ・タ","kunyomi":"ふと(い)","arti":"gemuk, tebal"},

    # Hubungan & Masyarakat
    {"kanji":"族","onyomi":"ゾク","kunyomi":"","arti":"keluarga, suku"},
    {"kanji":"親","onyomi":"シン","kunyomi":"おや・した(しい)","arti":"orang tua, akrab"},
    {"kanji":"兄","onyomi":"キョウ","kunyomi":"あに","arti":"kakak laki-laki"},
    {"kanji":"姉","onyomi":"シ","kunyomi":"あね","arti":"kakak perempuan"},
    {"kanji":"弟","onyomi":"ダイ・テイ","kunyomi":"おとうと","arti":"adik laki-laki"},
    {"kanji":"妹","onyomi":"マイ","kunyomi":"いもうと","arti":"adik perempuan"},
    {"kanji":"私","onyomi":"シ","kunyomi":"わたし・わたくし","arti":"saya, pribadi"},

    # Lainnya
    {"kanji":"英","onyomi":"エイ","kunyomi":"","arti":"inggris, hebat"},
    {"kanji":"料","onyomi":"リョウ","kunyomi":"","arti":"bahan, biaya"},
    {"kanji":"理","onyomi":"リ","kunyomi":"","arti":"alasan, kebenaran, logika"},
    {"kanji":"試","onyomi":"シ","kunyomi":"こころ(みる)・ため(す)","arti":"mencoba, ujian"},
    {"kanji":"験","onyomi":"ケン","kunyomi":"","arti":"efek, tes, ujian"},
    {"kanji":"答","onyomi":"トウ","kunyomi":"こた(える)","arti":"menjawab"},
    {"kanji":"用","onyomi":"ヨウ","kunyomi":"もち(いる)","arti":"menggunakan, keperluan"},
]

kotoba_n4 = [
    # --- KATA KERJA (動詞) ---
    {"kata": "送る", "arti": "mengirim/mengantar"},
    {"kata": "焼く", "arti": "memanggang/membakar"},
    {"kata": "貸す", "arti": "meminjamkan"},
    {"kata": "借りる", "arti": "meminjam"},
    {"kata": "返す", "arti": "mengembalikan"},
    {"kata": "置く", "arti": "meletakkan"},
    {"kata": "教える", "arti": "mengajar/memberitahu"},
    {"kata": "習う", "arti": "belajar (dengan guru)"},
    {"kata": "変わる", "arti": "berubah"},
    {"kata": "変える", "arti": "mengubah"},
    {"kata": "始める", "arti": "memulai"},
    {"kata": "終わる", "arti": "selesai/berakhir"},
    {"kata": "忘れる", "arti": "lupa"},
    {"kata": "覚える", "arti": "mengingat/menghafal"},
    {"kata": "考える", "arti": "berpikir/memikirkan"},
    {"kata": "決める", "arti": "memutuskan"},
    {"kata": "集める", "arti": "mengumpulkan"},
    {"kata": "運ぶ", "arti": "mengangkut/membawa"},
    {"kata": "動く", "arti": "bergerak"},
    {"kata": "止まる", "arti": "berhenti"},
    {"kata": "直す", "arti": "memperbaiki/membetulkan"},
    {"kata": "探す", "arti": "mencari"},
    {"kata": "選ぶ", "arti": "memilih"},
    {"kata": "手伝う", "arti": "membantu"},

    # --- KATA SIFAT -I (い形容詞) ---
    {"kata": "珍しい", "arti": "langka/jarang"},
    {"kata": "恥ずかしい", "arti": "malu"},
    {"kata": "素晴らしい", "arti": "luar biasa/hebat"},
    {"kata": "酷い", "arti": "kejam/parah"},
    {"kata": "怖い", "arti": "takut/menakutkan"},
    {"kata": "暗い", "arti": "gelap"},
    {"kata": "明るい", "arti": "terang/ceria"},
    {"kata": "広い", "arti": "luas"},
    {"kata": "狭い", "arti": "sempit"},
    {"kata": "重い", "arti": "berat"},
    {"kata": "軽い", "arti": "ringan"},
    {"kata": "苦い", "arti": "pahit"},
    {"kata": "甘い", "arti": "manis"},

    # --- KATA SIFAT -NA (な形容詞) ---
    {"kata": "特別", "arti": "spesial/khusus"},
    {"kata": "熱心", "arti": "tekun/semangat"},
    {"kata": "丁寧", "arti": "sopan/teliti"},
    {"kata": "失礼", "arti": "kurang sopan/permisi"},
    {"kata": "残念", "arti": "sayang sekali/menyesal"},
    {"kata": "複雑", "arti": "rumit/kompleks"},
    {"kata": "適当", "arti": "sesuai/pantas"},
    {"kata": "無理", "arti": "mustahil/tidak mungkin"},

    # --- KATA BENDA (名詞) ---
    {"kata": "台所", "arti": "dapur"},
    {"kata": "駐車場", "arti": "tempat parkir"},
    {"kata": "計画", "arti": "rencana"},
    {"kata": "将来", "arti": "masa depan"},
    {"kata": "最近", "arti": "akhir-akhir ini"},
    {"kata": "予習", "arti": "persiapan belajar"},
    {"kata": "復習", "arti": "mengulang pelajaran"},
    {"kata": "理由", "arti": "alasan"},
    {"kata": "意味", "arti": "arti/makna"},
    {"kata": "火事", "arti": "kebakaran"},
    {"kata": "習慣", "arti": "kebiasaan"},
    {"kata": "道具", "arti": "alat/perkakas"},
    {"kata": "紹介", "arti": "perkenalan"},
    {"kata": "都合", "arti": "keadaan/kesempatan"},
    {"kata": "予定", "arti": "jadwal/rencana"},
    {"kata": "連絡", "arti": "hubungi/kontak"},
    {"kata": "準備", "arti": "persiapan"},
    {"kata": "故障", "arti": "kerusakan"},
    {"kata": "事故", "arti": "kecelakaan"},
    {"kata": "技術", "arti": "teknik/teknologi"},

    # --- KETERANGAN & LAINNYA ---
    {"kata": "特に", "arti": "khususnya"},
    {"kata": "絶対に", "arti": "pasti/mutlak"},
    {"kata": "一生懸命", "arti": "sekuat tenaga"},
    {"kata": "実は", "arti": "sebenarnya"},
    {"kata": "やっと", "arti": "akhirnya (setelah usaha)"},
    {"kata": "まず", "arti": "pertama-tama"},
    {"kata": "随分", "arti": "sangat/lumayan"}
]

active_quiz = {}
quiz_tasks = {}
scores = {}  # Skor disimpan di variabel RAM saja

# =========================
#  SENSEI LLM
# =========================
async def ask_llm(question, user_answer, correct_answer):
    prompt = f"""
    You are a strict JLPT N4 teacher.
    
    CONTEXT:
    Question: {question}
    User input: {user_answer}
    The correct reference answer is: {correct_answer}

    CRITERIA:
    1. If the user input matches the meaning, onyomi, or kunyomi in the reference, it is BENAR.
    2. Tolerate small typos, but the meaning must be clear.
    3. If the user input is completely different, it is SALAH.
    4. In the EXPLANATION:
       - For 'Kosakata' or 'Kotoba': YOU MUST write the Furigana/Reading (Cara Baca) first before explaining.
       - Example: "食べる (taberu) artinya adalah makan..."

    OUTPUT FORMAT (STRICT):
    RESULT: benar/salah
    EXPLANATION: [Brief explanation in casual Indonesian 😎]
    """
    
    loop = asyncio.get_event_loop()
    response = await loop.run_in_executor(None, lambda: client_llm.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0  # Membuat AI lebih konsisten dan tidak "berimajinasi"
    ))
    return response.choices[0].message.content

# =========================
#  LOGIKA QUIZ (TIMER & FLOW)
# =========================
async def start_quiz_flow(channel, user_id, tipe_kuiz):
    embed = discord.Embed()
    
    if tipe_kuiz == "kanji":
        q = random.choice(kanji_n4)
        active_quiz[user_id] = {"data": q, "tipe": "kanji"}
        embed.title = "📝 Kuis Kanji N4"
        embed.description = f"Apa arti/onyomi/kunyomi dari kanji: # **{q['kanji']}** ?"
        embed.color = discord.Color.blue()
    else:
        q = random.choice(kotoba_n4)
        active_quiz[user_id] = {"data": q, "tipe": "kotoba"}
        embed.title = "📖 Kuis Kotoba N4"
        embed.description = f"Apa arti dari kata: # **{q['kata']}** ?"
        embed.color = discord.Color.green()

    embed.set_footer(text="Waktu: 30 Detik | Ketik !stop untuk berhenti")
    await channel.send(embed=embed)

    if user_id in quiz_tasks:
        quiz_tasks[user_id].cancel()

    task = asyncio.create_task(quiz_timer(channel, user_id, tipe_kuiz))
    quiz_tasks[user_id] = task

async def quiz_timer(channel, user_id, tipe_kuiz):
    try:
        await asyncio.sleep(30)
        if user_id in active_quiz:
            q_info = active_quiz[user_id]
            del active_quiz[user_id]
            if user_id in quiz_tasks: del quiz_tasks[user_id]
            
            jawaban = q_info['data']['arti']
            await channel.send(f"⏰ **Waktu habis! gitu doang gak bisa jawab 😒** Jawabannya adalah **{jawaban}**.")
            await asyncio.sleep(2)
            await start_quiz_flow(channel, user_id, tipe_kuiz)
    except asyncio.CancelledError:
        pass

# =========================
#  EVENT HANDLER
# =========================
@bot.event
async def on_ready():
    print(f"✅ Bot Online: {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user: return
    user_id = message.author.id

    # PERINTAH KANJI
    if message.content.lower() == "!kanji4":
        if user_id in active_quiz:
            await message.channel.send("Selesaikan dulu kuis yang lagi jalan nyet 😤")
            return
        await start_quiz_flow(message.channel, user_id, "kanji")

    # PERINTAH KOTOBA
    elif message.content.lower() == "!kotoba4":
        if user_id in active_quiz:
            await message.channel.send("Selesaikan dulu kuis yang lagi jalan nyet 😤")
            return
        await start_quiz_flow(message.channel, user_id, "kotoba")

    # STOP
    elif message.content.lower() == "!stop4":
        if user_id in active_quiz or user_id in quiz_tasks:
            if user_id in quiz_tasks:
                quiz_tasks[user_id].cancel()
                del quiz_tasks[user_id]
            if user_id in active_quiz: del active_quiz[user_id]
            await message.channel.send("🛑 yahahah nyerah 🤣. lemah!")
        else:
            await message.channel.send("Lagi gak ada kuis kok. bodoh apa gimana hah?")

    # CEK SKOR
    elif message.content.lower() == "!score4":
        current_score = scores.get(user_id, 0)
        await message.channel.send(f"🏆 **{message.author.name}**, skor kamu: **{current_score}** poin.")

    # LEADERBOARD
    elif message.content.lower() == "!leaderboard4":
        if not scores:
            await message.channel.send("sepi nih, Belum ada skor 😔")
            return
        top_list = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:10]
        lb = "🏅 **SI PALING JEPANG 🔥**\n"
        for i, (uid, s) in enumerate(top_list, 1):
            try:
                user = await bot.fetch_user(uid)
                name = user.name
            except: name = f"User-{uid}"
            lb += f"{i}. **{name}** — {s} poin\n"
        await message.channel.send(lb)

    # JAWABAN QUIZ
    elif user_id in active_quiz:
        if user_id in quiz_tasks:
            quiz_tasks[user_id].cancel()
            del quiz_tasks[user_id]

        q_info = active_quiz[user_id].copy()
        tipe_sekarang = q_info['tipe']
        q_data = q_info['data']
        user_input = message.content
        
        if user_id in active_quiz:
            del active_quiz[user_id]

        await message.channel.send("🤔 *Sensei sedang memeriksa...*")
        
        if tipe_sekarang == "kanji":
            correct_ans = f"Arti: {q_data.get('arti')}, Onyomi: {q_data.get('onyomi')}, Kunyomi: {q_data.get('kunyomi')}"
            question_text = f"Kanji {q_data.get('kanji')}"
        else:
            correct_ans = f"Arti: {q_data.get('arti')}"
            question_text = f"Kosakata {q_data.get('kata')}"

        reply = await ask_llm(question_text, user_input, correct_ans)
        await message.channel.send(reply)

        if "result: benar" in reply.lower():
            scores[user_id] = scores.get(user_id, 0) + 1
            await message.channel.send("✨ **pinter...+1 Poin!**")
        else:
            await message.channel.send("❌ **Dalem hati (Yahahah, Bodoh! Belajar lagi dek🤪)**")
        
        await asyncio.sleep(2)
        await message.channel.send(f"--- Lanjut {tipe_sekarang} berikutnya... ---")
        await asyncio.sleep(1)
        
        if user_id not in active_quiz:
            await start_quiz_flow(message.channel, user_id, tipe_sekarang)

bot.run(DISCORD_TOKEN)