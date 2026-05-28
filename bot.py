import os
import telebot
from telebot import types

# قراءة التوكن تلقائياً من السيرفر
BOT_TOKEN = os.environ.get('BOT_TOKEN')
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    
    btn1 = types.KeyboardButton("📖 اليونت الأول")
    btn2 = types.KeyboardButton("📖 اليونت الثاني")
    btn3 = types.KeyboardButton("📖 اليونت الثالث")
    btn4 = types.KeyboardButton("📖 اليونت الرابع")
    btn5 = types.KeyboardButton("📖 اليونت الخامس")
    btn6 = types.KeyboardButton("📝 الأسئلة الوزارية")
    btn7 = types.KeyboardButton("ℹ️ معلومات عن البوت")
    
    markup.add(btn1, btn2, btn3, btn4, btn5, btn6, btn7)
    bot.reply_to(message, "مرحباً بك في بوت مراجعة اللغة الإنكليزية! 🎓✨\n\nاختر اليونت الدراسي الذي تريد مراجعته من الأزرار بالأسفل:", reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def handle_messages(message):
    if message.text in ["📖 اليونت الأول", "📖 اليونت الثاني", "📖 اليونت الثالث", "📖 اليونت الرابع"]:
        bot.reply_to(message, "📚 جاري تجهيز ملخصات ومواد هذا اليونت قريباً جداً..")
        
    elif message.text == "📖 اليونت الخامس":
        # لوحة الأزرار الشفافة التفاعلية (ألعاب ومحاضرات فيديو)
        inline_markup = types.InlineKeyboardMarkup(row_width=1)
        
        # --- القسم الأول: الألعاب التفاعلية المرفوعة على Netlify ---
        btn_game1 = types.InlineKeyboardButton(text="🕵️‍♂️ مهمة الجاسوس الإملائي - Unit 5", url="https://68953114d794b15091ff--glistening-daffodil-cc78d2.netlify.app/online_viewer_net%20(7).htm")
        btn_game2 = types.InlineKeyboardButton(text="🏝️ مغامرة جزر قرقنة - Kerkennah Quest", url="https://68953114d794b15091ff--glistening-daffodil-cc78d2.netlify.app/online_viewer_net%20(8).htm")
        btn_game3 = types.InlineKeyboardButton(text="🛠️ ورشة تصليح الجمل الوزارية", url="https://68953114d794b15091ff--glistening-daffodil-cc78d2.netlify.app/اختبار%202.htm")
        btn_game4 = types.InlineKeyboardButton(text="🔄 تحدي الذهب والعودة (Been vs Gone)", url="https://68953114d794b15091ff--glistening-daffodil-cc78d2.netlifyapp/اختبار.htm")
        btn_game5 = types.InlineKeyboardButton(text="🔗 لعبة توصيل الأسماء المركبة", url="https://68953114d794b15091ff--glistening-daffodil-cc78d2.netlifyapp/اختبار3.htm")
        btn_game6 = types.InlineKeyboardButton(text="🔠 تحدي ترتيب حروف الأسماء المركبة", url="https://68953114d794b15091ff--glistening-daffodil-cc78d2.netlifyapp/online_viewer_net%20(5).htm")
        btn_game7 = types.InlineKeyboardButton(text="🧪 مختبر القواعد والأزمنة: How long", url="https://68953114d794b15091ff--glistening-daffodil-cc78d2.netlifyapp/online_viewer_net%20(6).htm")
        
        # --- القسم الثاني: قسم الفيديوهات والشروحات من Google Drive ---
        btn_video1 = types.InlineKeyboardButton(text="🎥 شرح اليونت الخامس - الجزء الأول", url="https://drive.google.com/file/d/1_AQdI-UjJZBEUSy9_-zTEgYZ7lz0uOzE/view?usp=sharing")
        btn_video2 = types.InlineKeyboardButton(text="🎥 شرح اليونت الخامس - الجزء الثاني", url="https://drive.google.com/file/d/1mr_xsR7ly9No6cGpFnx_9jeGOQhqrpZd/view?usp=sharing")
        btn_video3 = types.InlineKeyboardButton(text="🎥 شرح اليونت الخامس - الجزء الثالث", url="https://drive.google.com/file/d/1M_rxCIKPMggIOdRB8jY461atmwD7X_UH/view?usp=sharing")
        
        # إضافة جميع الأزرار إلى القائمة التفاعلية
        inline_markup.add(btn_game1, btn_game2, btn_game3, btn_game4, btn_game5, btn_game6, btn_game7, btn_video1, btn_video2, btn_video3)
        
        welcome_msg = (
            "📚 **محتويات ومراجعة اليونت الخامس الكاملة** 🎓\n\n"
            "مرحباً بك يا بطل! تم تجهيز كافة مصادر المراجعة الخاصة باليونت الخامس:\n\n"
            "🕵️‍♂️ **القسم الأول:** الألعاب والتحديات التفاعلية الذكية المبنية بصيغة HTML.\n"
            "🎥 **القسم الثاني:** الشروحات المرئية والمحاضرات المرفوعة على Google Drive.\n\n"
            "اضغط على أي زر بالأسفل لفتح المادة مباشرة وبدء الدراسة 👇:"
        )
        bot.send_message(message.chat.id, welcome_msg, reply_markup=inline_markup, parse_mode="Markdown")
        
    elif message.text == "📝 الأسئلة الوزارية":
        bot.reply_to(message, "🔍 إليك بنك الأسئلة الوزارية الشاملة لليونت الخامس وبقية المنهج..")
    elif message.text == "ℹ️ معلومات عن البوت":
        bot.reply_to(message, "🤖 بوت تعليمي مخصص لمساعدة الطلاب في مراجعة المنهج الدراسي بكل سهولة ومتعة عبر ألعاب HTML وشروحات مرئية تفاعلية.")
    else:
        bot.reply_to(message, "من فضلك اختر قسماً من الأزرار الموضحة في الأسفل 👇")

if __name__ == "__main__":
    print("البوت يعمل بنجاح الآن...")
    bot.infinity_polling()
