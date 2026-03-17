from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes
from datetime import datetime
import os
import qrcode
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet

# ===== SOZLAMALAR =====
TOKEN = "8267193669:AAFvQv1XwdNnQ7oXx-FllNtOGFUr652UEXk"
BOT_USERNAME = "@texnikum_davomat_bot"  # masalan: texnikum_davomat_bot
ADMIN_ID = 7994666749
SAVE_DIR = "davomat_pdf"

if not os.path.exists(SAVE_DIR):
    os.makedirs(SAVE_DIR)

# ===== TALABALAR =====
talabalar = {
        "1-25": ["ABDULLAYEVA KOMILA G‘ULOMJON QIZI","BOZORBOYEV OTAMUROD","ENDIRBOYEV AZAMAT ",
         "ERDASHEVA SEVINCH", "FAYZULLAYEV OLLOYOR ","GULMONBETOVA SUNBULA","HAYITBOYEV BUNYODBEK","ISKANDAROV ELDOR","ISMOILOV SHOHZODBEK",
         "JUMABOYEV JAVLONBEK","KENGASHBOYEV SHOHRUH ","KURBONBAYEV ALIJON","MAQSUDOVA MAFTUNA ","MURODBOYEV RAHMATJON ","MURODOV DOSTONBEK ","NURULLAYEV JO‘RABEK ","OCHILOVA LAYLO ",
         "OLLOMBERGANOVA IRODA","OLLOMBERGANOVA SEVINCH ","QODIRBOYEV JAVOHIR ", "QODIRBOYEVA ZARINA ","QOSIMOV JAHONGIR ","QOZOQOVA ZUBAYDA MAXSUD QIZI",
         "RAHIMOV SAMADBEK SODIQ O‘G‘LI","SOBIROV OG‘ABEK ANVAR O‘G‘LI","TILOVBOYEVA SHAHLO SA’DULLA QIZI","TILOVBOYEVA SHIRIN SAʼDULLA QIZI",
         "TOJIBOYEV SHERZOD KENJABOY O‘G‘LI","TURSUNBOYEV ASADBEK MADIYOR O‘G‘LI","YO‘LDOSHOVA DIANA YUSUF QIZI"],

       "2-25": ["AYTBOYEVA JAHONA ANVAR QIZI",
"BAHODIROV KAMOLIDDIN BEHZOD O‘G‘LI",
"BOLTABOYEV SANJAR BOZORBOY O‘G‘LI",
"BOZORBOYEVA MAFTUNA XUDOYOR QIZI",
"BOZORBOYEVA NILUFAR ANVAR QIZI",
"BOZORBOYEVA SHABNAM YODGOR QIZI",
"DAVRONOV SHAHJAHON DAVRON O’G’LI",
"DJULLIBOYEVA OYJAMOL JUMAMUROT QIZI",
"DURDIBOYEVA SEVINCH SALOMAT QIZI",
"HAYBULLAYEV JASUR ERGASHBOY O‘G‘LI",
"HAYITBOYEVA DILNURA ZOKIR QIZI",
"ISKANDAROV FARHODJON KAROMADDIN O‘G‘LI",
"JUMANIYOZOVA OYNURA BAXTIYOR QIZI",
"MUXAMBETJONOVA DIANA DJANKELDI QIZI",
"NARBOYEV BEGZOD ZOKIRJON O`G`LI",
"NIYOZIMBETOV JAVLON HAMID O‘G‘LI",
"NURADDINOVA SUG’DIYONA SHUHRAT QIZI",
"O‘ROZBOYEV SARVAR OTABEK O‘G‘LI",
"O‘ROZBOYEVA MADINABONU ZIYNALBOY QIZI",
"O‘ROZOVA OLTINOY BAHODIR QIZI",
"OZODBOYEV AZIZBEK JAMSHID O‘G‘LI",
"RAHIMBERGANOV BEHRUZ RASUL O‘G‘LI",
"RAHIMBOYEV ABDURAHMON BAHROM O‘G‘LI",
"SAFARBOYEVA FARANGIZ OLLAMBERGAN QIZI",
"SATIBALDIYEVA SEVINCHOY UKTAM QIZI",
"TURSUNBOYEV TOSHQINMALIK TOSHPO‘LAT O‘G‘LI",
"VALIYEVA DINARA JAMOL QIZI",
"XUDOYOROV RASUL OLLOYOR O‘G‘LI",
"YANGIBOYEVA KUMUSHOY OZODBOY QIZI",
"YESHCHONOVA NILUFAR FARXOD QIZI",
"ZARIFBOYEV SHODIBEK O‘KTAM O‘G‘LI"],
"3-25": ["ALDABERGENOV MEYRAMBEK KADIRBAY ULI",
"BAXTIYOROV ILYOS HAMIDULLA O’G’LI",
"BISENBAYEVA GULDANA ALMAT QIZI",
"DAMIROV MIRZABEK MANSURBEK O‘G‘LI",
"ESHBOYEVA NAFISA ALISHER QIZI",
"G‘OYIBBOYEV BEHRUZ JASURBEK O‘G‘LI",
"GULMURZAYEV JAHONGIR IBRAGIM O`G`LI",
"JABBORBERGANOV SHERZOD AMANBOY O‘G‘LI",
"JETKERBAYEVA AYGERIM NURJANAT QIZI",
"JO‘LLIBOYEV DILSHODBEK AZIMJON O‘G‘LI",
"JO‘LLIBOYEV UMIDJON ANVAR O‘G‘LI",
"JOLDASBAYEV NURJAN DANIYAR ULI",
"JUMABAYEVA SHOHISTAXON BEKBERGAN QIZI",
"JUMAMURODOVA KAMOLA OZODBOY QIZI",
"JUMAMURODOVA SEVINCH KOMILJON QIZI",
"KAMOLBOYEVA MAFTUNA MUXTOR QIZI",
"MAQSUDOV RUSTAM BAHROM O‘G‘LI",
"PARAXATOV SERIK MARAT ULI",
"QIDIRBOYEVA MADINA JASUR QIZI",
"QODIRBOYEVA NURHAYOT QAYRAT QIZI",
"QULIMBATOV JURʼAT MANSURBEK O‘G‘LI",
"RAJABOVA SABOHAT MANSUR QIZI",
"SAIDBOYEV JAHONGIR BAHODIR O‘G‘LI",
"SAIDBOYEV JAVOHIR BAHODIR O‘G‘LI",
"SAIDMURADOV ULUG‘BEK FARHOD O‘G‘LI",
"SHOMURODOV SUHROB MUZAFFAR O‘G‘LI",
"TO‘LIBOYEVA CHAROS XURSHID QIZI",
"XAMIDULLAYEVA SVETA BAXADIROVNA",
"XOLBOYEVA SARVINOZ AZIMJON QIZI",
"YO‘LDOSHEVA DILSHODA QODIRBOY QIZI",
"YO’LDOSHEV DILSHODBEK ZAFAR O’G’LI",
"ZARIFBOYEVA DILFUZA AZIZJON QIZI"],


}

# ===== QR TOKEN =====
group_qr_tokens = {
    "1-25": "g1token123",
    "2-25": "g2token456"
}

attendance_data = {}
user_data = {}

# ===== PDF =====
def create_pdf(guruh):
    sana = datetime.now().strftime("%Y-%m-%d")
    file_path = os.path.join(SAVE_DIR, f"{guruh}_{sana}.pdf")

    doc = SimpleDocTemplate(file_path, pagesize=A4)
    elements = []
    styles = getSampleStyleSheet()

    elements.append(Paragraph(f"{guruh} - Davomat ({sana})", styles["Title"]))

    data = [["№", "F.I.O", "Holati"]]

    kelgan = 0
    kelmagan = 0

    for i, student in enumerate(talabalar[guruh], start=1):
        status = attendance_data[guruh].get(student, "Kelmagan")

        if status == "Bor":
            kelgan += 1
        else:
            kelmagan += 1

        data.append([i, student, status])

    data.append(["", "", ""])
    data.append(["", "Kelgan:", kelgan])
    data.append(["", "Kelmagan:", kelmagan])

    table = Table(data)
    table.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 1, colors.black),
        ('BACKGROUND', (0,0), (-1,0), colors.grey),
    ]))

    elements.append(table)
    doc.build(elements)

    return file_path

# ===== QR GENERATOR =====
def generate_qr(guruh):
    token = group_qr_tokens[guruh]
    link = f"https://t.me/{BOT_USERNAME}?start={token}"
    file_path = f"{guruh}_qr.png"

    img = qrcode.make(link)
    img.save(file_path)

    return file_path

# ===== START =====
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    args = context.args

    if args:
        token = args[0]

        for guruh, t in group_qr_tokens.items():
            if token == t:
                user_data[update.message.from_user.id] = {"guruh": guruh}

                if guruh not in attendance_data:
                    attendance_data[guruh] = {}

                keyboard = [[InlineKeyboardButton(s, callback_data=f"student_{i}")]
                            for i, s in enumerate(talabalar[guruh])]

                await update.message.reply_text(
                    f"📚 {guruh} guruh\nIsmingizni tanlang:",
                    reply_markup=InlineKeyboardMarkup(keyboard)
                )
                return

        await update.message.reply_text("❌ Noto‘g‘ri QR kod")
        return

    await update.message.reply_text("QR orqali kiring")

# ===== STUDENT TANLASH =====
async def student_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    index = int(query.data.split("_")[1])
    user_id = query.from_user.id
    guruh = user_data[user_id]["guruh"]

    student = talabalar[guruh][index]

    if student in attendance_data[guruh]:
        await query.message.reply_text("⚠️ Siz allaqachon belgilangansiz")
        return

    attendance_data[guruh][student] = "Bor"

    await query.message.reply_text(f"✅ {student} davomatga qo‘shildi")

# ===== ADMIN QR =====
async def send_qr(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != ADMIN_ID:
        return

    for guruh in group_qr_tokens:
        file_path = generate_qr(guruh)

        with open(file_path, "rb") as f:
            await context.bot.send_photo(
                chat_id=ADMIN_ID,
                photo=f,
                caption=f"{guruh} QR"
            )

# ===== ADMIN SEND PDF =====
async def send_pdf(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != ADMIN_ID:
        return

    for guruh in attendance_data:
        file_path = create_pdf(guruh)

        with open(file_path, "rb") as f:
            await context.bot.send_document(
                chat_id=ADMIN_ID,
                document=f
            )

    await update.message.reply_text("📄 PDF yuborildi")

# ===== RUN =====
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("qr", send_qr))
app.add_handler(CommandHandler("send", send_pdf))
app.add_handler(CallbackQueryHandler(student_handler, pattern="^student_"))

print("Bot ishga tushdi...")
app.run_polling()
