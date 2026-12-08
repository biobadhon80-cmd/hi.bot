import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = '8554957913:AAEdxHXg1SGwaJm3RE-AbXo75MjTjSEPALI'
ADMIN_USERNAME = 'babyBadhon' 

bot = telebot.TeleBot(BOT_TOKEN)

# ==========================================
# ১. মেইন মেনু (Start Command)
# ==========================================
@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = (
        "👋 Hello!\n\n"
        "〔 BADHON PANEL SHOP 〕\n"
        "🛡️ 100% Trusted & Secure\n"
        "⚡ Instant Auto Delivery\n"
        "💎 Premium Quality Keys\n"
        "🎧 24/7 Support Available\n\n"
        "👤 Account: " + str(message.from_user.id) + "\n"
        "💵 Balance: ৳0.00\n\n"
        "🚀 Tap the buttons below to explore!"
    )
    
    markup = InlineKeyboardMarkup()
    markup.row(InlineKeyboardButton("💎 BUY KEY / SHOP", callback_data="shop"))
    markup.row(InlineKeyboardButton("👑 Profile", callback_data="profile"), InlineKeyboardButton("📥 Updates", callback_data="updates"))
    markup.row(InlineKeyboardButton("💬 SUPPORT CENTER", url=f"https://t.me/{ADMIN_USERNAME}"))
    
    bot.send_message(message.chat.id, welcome_text, reply_markup=markup)

# ==========================================
# ২. বাটনে ক্লিক করলে যা হবে (Callbacks)
# ==========================================
@bot.callback_query_handler(func=lambda call: True)
def handle_query(call):
    
    # --- ক্যাটাগরি মেনু ---
    if call.data == "shop":
        shop_text = (
            "✨ SELECT YOUR PANEL TYPE ✨\n\n"
            "💎 Premium Keys & Services\n"
            "⚡ Instant Auto Delivery\n"
            "🔒 100% Secure Payment\n\n"
            "👇 Choose a category below:"
        )
        shop_markup = InlineKeyboardMarkup()
        shop_markup.row(InlineKeyboardButton("📁 NON ROOT PANEL ⚜️", callback_data="cat_nonroot"))
        shop_markup.row(InlineKeyboardButton("📁 ROOT PANEL ♻️", callback_data="cat_root"))
        shop_markup.row(InlineKeyboardButton("📁 Pc Panel 💻", callback_data="cat_pc"))
        shop_markup.row(InlineKeyboardButton("« Back to Menu", callback_data="back_menu"))
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text=shop_text, reply_markup=shop_markup)

    # --- ROOT PANEL লিস্ট ---
    elif call.data == "cat_root":
        root_text = "♻️ **ROOT PANEL LIST** ♻️\n\nনিচের যেকোনো প্যানেলে ক্লিক করুন:"
        root_markup = InlineKeyboardMarkup()
        root_markup.row(InlineKeyboardButton("🐬 Dolphin Pluse", callback_data="p_dolphin"), InlineKeyboardButton("😡 Angry Mod", callback_data="p_angry"))
        root_markup.row(InlineKeyboardButton("💥 BR Mods", callback_data="p_brmods"), InlineKeyboardButton("🔨 Crack Master", callback_data="p_crack"))
        root_markup.row(InlineKeyboardButton("⚡ Rapid Core", callback_data="p_rapid"), InlineKeyboardButton("⚔️ Hex Blade", callback_data="p_hex"))
        root_markup.row(InlineKeyboardButton("👻 Unseen Mods", callback_data="p_unseen"), InlineKeyboardButton("🤖 Zytron Pro", callback_data="p_zytron"))
        root_markup.row(InlineKeyboardButton("🥷 Silent cheats", callback_data="p_maintenance"), InlineKeyboardButton("👾 Pato Team", callback_data="p_maintenance"))
        root_markup.row(InlineKeyboardButton("💻 HaxxCker", callback_data="p_maintenance"), InlineKeyboardButton("☠️ Reaper X Pro", callback_data="p_maintenance"))
        root_markup.row(InlineKeyboardButton("« Back to Shop", callback_data="shop"))
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text=root_text, reply_markup=root_markup, parse_mode="Markdown")

    # --- NON ROOT PANEL লিস্ট ---
    elif call.data == "cat_nonroot":
        nonroot_text = "⚜️ **NON ROOT PANEL LIST** ⚜️\n\nনিচের যেকোনো প্যানেলে ক্লিক করুন:"
        nonroot_markup = InlineKeyboardMarkup()
        nonroot_markup.row(InlineKeyboardButton("💧 Drip Client", callback_data="p_dripclient"), InlineKeyboardButton("🕸️ Drip Wire", callback_data="p_dripwire"))
        nonroot_markup.row(InlineKeyboardButton("👻 PhanTom", callback_data="p_phantom"), InlineKeyboardButton("⚡ Rezzy Mod", callback_data="p_rezzy"))
        nonroot_markup.row(InlineKeyboardButton("🎮 HG Cheats", callback_data="p_hgcheats"), InlineKeyboardButton("👑 Prime Mod", callback_data="p_primemod"))
        nonroot_markup.row(InlineKeyboardButton("👾 Pato Team", callback_data="p_maintenance"), InlineKeyboardButton("❌ XReg", callback_data="p_maintenance"))
        nonroot_markup.row(InlineKeyboardButton("🔠 ABCD", callback_data="p_maintenance"), InlineKeyboardButton("🚀 Hg Prime", callback_data="p_maintenance"))
        nonroot_markup.row(InlineKeyboardButton("« Back to Shop", callback_data="shop"))
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text=nonroot_text, reply_markup=nonroot_markup, parse_mode="Markdown")

    # --- PC PANEL লিস্ট ---
    elif call.data == "cat_pc":
        pc_text = "💻 **PC PANEL LIST** 💻\n\nনিচের যেকোনো প্যানেলে ক্লিক করুন:"
        pc_markup = InlineKeyboardMarkup()
        pc_markup.row(InlineKeyboardButton("💥 BR Mods", callback_data="p_pcbrmods"), InlineKeyboardButton("🎯 Dustu Aimkill", callback_data="p_dustu"))
        pc_markup.row(InlineKeyboardButton("🔥 Badhon Mods", callback_data="p_badhon"))
        pc_markup.row(InlineKeyboardButton("« Back to Shop", callback_data="shop"))
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text=pc_text, reply_markup=pc_markup, parse_mode="Markdown")

    # ==========================================
    # ৩. প্রতিটি প্যানেলের প্রাইস লিস্ট
    # ==========================================
    elif call.data == "p_dolphin":
        show_price(call, "DOLPHIN PLUSE", "7 Days - 500 Tk\n15 Days - 900 Tk\n31 Days - 1500 Tk", "cat_root")
    elif call.data == "p_angry":
        show_price(call, "ANGRY MOD", "1 Day - 70 Tk\n7 Days - 300 Tk\n15 Days - 500 Tk\n30 Days - 800 Tk", "cat_root")
    elif call.data == "p_brmods":
        show_price(call, "BR MODS", "1 Day - 50 Tk\n10 Days - 380 Tk\n30 Days - 760 Tk", "cat_root")
    elif call.data == "p_crack":
        show_price(call, "CRACK MASTER", "1 Day - 50 Tk\n3 Days - 100 Tk\n7 Days - 190 Tk\n15 Days - 320 Tk\n30 Days - 450 Tk", "cat_root")
    elif call.data == "p_rapid":
        show_price(call, "RAPID CORE", "1 Day - 40 Tk\n7 Days - 190 Tk\n14 Days - 280 Tk\n30 Days - 460 Tk", "cat_root")
    elif call.data == "p_hex":
        show_price(call, "HEX BLADE", "1 Day - 100 Tk\n7 Days - 240 Tk\n10 Days - 290 Tk\n15 Days - 430 Tk\n30 Days - 580 Tk", "cat_root")
    elif call.data == "p_unseen":
        show_price(call, "UNSEEN MODS", "1 Day - 65 Tk\n3 Days - 150 Tk\n7 Days - 380 Tk\n21 Days - 1000 Tk", "cat_root")
    elif call.data == "p_zytron":
        show_price(call, "ZYTRON PRO", "1 Day - 70 Tk\n7 Days - 300 Tk\n15 Days - 501 Tk\n31 Days - 800 Tk", "cat_root")

    elif call.data == "p_dripclient":
        show_price(call, "DRIP CLIENT", "1 Day - 30 Tk\n3 Days - 70 Tk\n7 Days - 140 Tk\n15 Days - 400 Tk\n30 Days - 430 Tk", "cat_nonroot")
    elif call.data == "p_dripwire":
        show_price(call, "DRIP WIRE", "6 Hours - 30 Tk\n12 Hours - 52 Tk\n24 Hours - 90 Tk\n7 Days - 340 Tk\n30 Days - 850 Tk", "cat_nonroot")
    elif call.data == "p_phantom":
        show_price(call, "PHANTOM", "3 Hours - 45 Tk\n6 Hours - 71 Tk\n12 Hours - 95 Tk\n1 Day - 111 Tk", "cat_nonroot")
    elif call.data == "p_rezzy":
        show_price(call, "REZZY MOD", "1 Hour - 10 Tk\n2 Hours - 25 Tk\n6 Hours - 45 Tk\n12 Hours - 120 Tk\n1 Day - 155 Tk\n3 Days - 430 Tk\n7 Days - 590 Tk", "cat_nonroot")
    elif call.data == "p_hgcheats":
        show_price(call, "HG CHEATS", "1 Day - 68 Tk\n7 Days - 170 Tk\n10 Days - 255 Tk\n30 Days - 383 Tk", "cat_nonroot")
    elif call.data == "p_primemod":
        show_price(call, "PRIME MOD", "1 Day - 43 Tk\n3 Days - 130 Tk\n7 Days - 255 Tk\n10 Days - (Coming Soon)", "cat_nonroot")

    elif call.data == "p_pcbrmods":
        show_price(call, "PC BR MODS", "7 Days - 500 Tk\n30 Days - 1200 Tk", "cat_pc")
    elif call.data == "p_dustu":
        show_price(call, "DUSTU AIMKILL", "7 Days - 500 Tk\n30 Days - 1200 Tk", "cat_pc")
    elif call.data == "p_badhon":
        show_price(call, "BADHON MODS", "7 Days - 400 Tk\n30 Days - 1000 Tk", "cat_pc")

    # --- Maintenance ---
    elif call.data == "p_maintenance":
        bot.answer_callback_query(call.id, "🚧 This panel is currently under maintenance!", show_alert=True)

    # --- BACK TO MENU ---
    elif call.data == "back_menu":
        welcome_text = "👋 Hello!\n\n〔 BADHON PANEL SHOP 〕\n🛡️ 100% Trusted & Secure\n⚡ Instant Auto Delivery\n💎 Premium Quality Keys\n🎧 24/7 Support Available\n\n👤 Account: " + str(call.from_user.id) + "\n💵 Balance: ৳0.00\n\n🚀 Tap the buttons below to explore!"
        markup = InlineKeyboardMarkup()
        markup.row(InlineKeyboardButton("💎 BUY KEY / SHOP", callback_data="shop"))
        markup.row(InlineKeyboardButton("👑 Profile", callback_data="profile"), InlineKeyboardButton("📥 Updates", callback_data="updates"))
        markup.row(InlineKeyboardButton("💬 SUPPORT CENTER", url=f"https://t.me/{ADMIN_USERNAME}"))
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text=welcome_text, reply_markup=markup)

    else:
        bot.answer_callback_query(call.id, "এই অপশনটি এখনো তৈরি করা হচ্ছে!")

# ==========================================
# হেল্পার ফাংশন: প্রাইস লিস্ট দেখানোর জন্য
# ==========================================
def show_price(call, panel_name, price_list, back_category):
    text = f"💎 **{panel_name}** 💎\n\n**Price List:**\n{price_list}\n\nকিনতে চাইলে নিচের বাটনে ক্লিক করুন:"
    markup = InlineKeyboardMarkup()
    markup.row(InlineKeyboardButton("🛒 Contact Admin to Buy", url=f"https://t.me/{ADMIN_USERNAME}"))
    markup.row(InlineKeyboardButton("« Back", callback_data=back_category))
    bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text=text, reply_markup=markup, parse_mode="Markdown")

# বট চালু রাখার জন্য
print("Bot is running...")
bot.infinity_polling()