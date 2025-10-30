import telebot

TOKEN = "8289641027:AAEL93jYwgaO4w5Oh39RLJN1pYFou6pEO2g"
bot = telebot.TeleBot(TOKEN)

daily_profit = 0
total_in = 0
total_out = 0
history = []  # سجل كامل للعمليات

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message,
    "✅ البوت شغال\n"
    "ابعت رقم موجب يحسب عمولتك 1%\n"
    "ابعت رقم سالب يسجله بدون تأثير على العمولة\n\n"
    "/report → تقرير اليوم\n"
    "/reset → تصفير\n"
    "/history → سجل العمليات كامل"
    )

@bot.message_handler(commands=['reset'])
def reset(message):
    global daily_profit, total_in, total_out, history
    daily_profit = 0
    total_in = 0
    total_out = 0
    history = []
    bot.reply_to(message, "🔄 تم تصفير الأرباح والحركات والسجل ✅")

@bot.message_handler(commands=['report'])
def report(message):
    current_balance = total_in + total_out
    bot.reply_to(message,
    f"📊 تقرير اليوم:\n"
    f"💵 إجمالي الداخل = {total_in:.2f} جنيه\n"
    f"📤 إجمالي الخارج = {abs(total_out):.2f} جنيه\n"
    f"💳 الرصيد الحالي = {current_balance:.2f} جنيه\n"
    f"💰 أرباحك = {daily_profit:.2f} جنيه"
    )

@bot.message_handler(commands=['history'])
def show_history(message):
    if not history:
        bot.reply_to(message, "📭 لا يوجد عمليات حتى الآن")
        return

    text = "📋 سجل العمليات:\n\n" + "\n".join(history)
    bot.reply_to(message, text)

@bot.message_handler(func=lambda m: True)
def calc(message):
    global daily_profit, total_in, total_out, history

    try:
        amount = float(message.text)

        # مبلغ موجب (استلام)
        if amount > 0:
            profit = amount * 0.01
            daily_profit += profit
            total_in += amount
            current_balance = total_in + total_out

            history.append(f"✅ +{amount} → عمولة {profit:.2f}")

            bot.reply_to(message,
            f"💰 العملية: +{amount}\n"
            f"✅ عمولتك = {profit:.2f} جنيه\n"
            f"📈 إجمالي اليوم = {daily_profit:.2f} جنيه\n\n"
            f"💵 إجمالي الداخل = {total_in:.2f} جنيه\n"
            f"📤 إجمالي الخارج = {abs(total_out):.2f} جنيه\n"
            f"💳 رصيدك الحالي = {current_balance:.2f} جنيه"
            )

        # مبلغ سالب (تحويل لشغل تاني)
        elif amount < 0:
            total_out += amount
            current_balance = total_in + total_out

            history.append(f"📤 {amount} (خروج)")

            bot.reply_to(message,
            f"📤 العملية: {amount}\n"
            f"❗ تم تحويل مبلغ لشغل تاني بدون تأثير على العمولة\n\n"
            f"💵 إجمالي الداخل = {total_in:.2f} جنيه\n"
            f"📤 إجمالي الخارج = {abs(total_out):.2f} جنيه\n"
            f"💳 رصيدك الحالي = {current_balance:.2f} جنيه"
            )

        else:
            bot.reply_to(message, "❌ الرقم لازم يكون غير صفر")

    except:
        bot.reply_to(message, "❌ ابعت رقم بس")

print("✅ Bot Running...")
bot.infinity_polling()
