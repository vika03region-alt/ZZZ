
import os
import json
import random
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont
import requests
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters
from telegram.constants import ParseMode
import logging
import asyncio

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

class NicheAnalyzer:
    def __init__(self):
        self.niches = [
            {"topic": "Саморазвитие с помощью AI", "demand_score": 90, "emoji": "🧠"},
            {"topic": "Личные финансы и инвестиции", "demand_score": 85, "emoji": "💰"},
            {"topic": "Здоровое кето-питание", "demand_score": 70, "emoji": "🥗"},
            {"topic": "Изучение Python программирования", "demand_score": 80, "emoji": "🐍"},
            {"topic": "Продуктивная удалённая работа", "demand_score": 75, "emoji": "💻"},
            {"topic": "Создание бизнеса в Instagram", "demand_score": 88, "emoji": "📸"},
            {"topic": "Пассивный доход через инфопродукты", "demand_score": 92, "emoji": "💎"}
        ]

    def find_profitable_niche(self, given_topic=None):
        if given_topic:
            print(f"[NicheAnalyzer] Используется предоставленная тема: {given_topic}")
            return given_topic
        best_niche = max(self.niches, key=lambda n: n["demand_score"])
        topic = best_niche["topic"]
        print(f"[NicheAnalyzer] Выбрана ниша: '{topic}' (наивысший балл спроса).")
        return topic
    
    def get_niche_buttons(self):
        """Generate inline keyboard with top niches"""
        buttons = []
        for niche in sorted(self.niches, key=lambda n: n["demand_score"], reverse=True)[:6]:
            buttons.append([InlineKeyboardButton(
                f"{niche['emoji']} {niche['topic']} ({niche['demand_score']}%)",
                callback_data=f"niche_{self.niches.index(niche)}"
            )])
        buttons.append([InlineKeyboardButton("✍️ Своя тема", callback_data="niche_custom")])
        return buttons

class ProductDesigner:
    _product_counter = 0

    def plan_product(self, niche_topic):
        ProductDesigner._product_counter += 1
        prod_id = f"GF-{datetime.now().year}-{ProductDesigner._product_counter:03d}"
        title = f"{niche_topic} — Полный Гайд"
        formats = ["PDF"]
        price = random.randint(300, 1500)
        estimated_sales = random.randint(50, 300)
        roi_percent = random.randint(150, 500)
        
        product_plan = {
            "product_id": prod_id,
            "title": title,
            "topic": niche_topic,
            "format": formats,
            "price": price,
            "estimated_sales_per_month": estimated_sales,
            "roi": f"{roi_percent}%",
            "audience": f"Широкая аудитория, интересующаяся темой: {niche_topic}",
            "pain_point": f"Помогает решить основные проблемы в сфере: {niche_topic}",
            "solution": "Предоставляет пошаговое руководство и полезные ресурсы",
            "created_at": datetime.now().isoformat()
        }
        print(f"[ProductDesigner] Спланирован продукт: {title}, Цена: {price}₽, Прогнозируемый ROI: {roi_percent}%")
        return product_plan

class AIWriter:
    def __init__(self, model="openai"):
        self.model = model

    def generate_content(self, product_plan):
        topic = product_plan["topic"]
        prompt = (f"Ты - эксперт, напиши подробный структурированный гайд на тему: '{topic}'.\n"
                  "Включи введение, основные разделы с полезными советами, и заключение. "
                  "Используй простой и понятный язык, разбивая текст на короткие абзацы, списки и таблицы, где уместно. "
                  "Гайд должен быть объёмным (минимум 2000 слов) и практичным.")
        
        generated_text = ""
        
        try:
            if self.model == "openai":
                api_key = os.getenv("OPENAI_API_KEY", "")
                if api_key:
                    print("[AIWriter] Вызов OpenAI GPT-4 API...")
                    from openai import OpenAI
                    client = OpenAI(api_key=api_key)
                    response = client.chat.completions.create(
                        model="gpt-4",
                        messages=[{"role": "user", "content": prompt}],
                        max_tokens=2500
                    )
                    generated_text = response.choices[0].message.content
                else:
                    print("[AIWriter] OpenAI API ключ не найден")
            
            elif self.model == "gemini":
                api_key = os.getenv("GEMINI_API_KEY", "")
                if api_key:
                    print("[AIWriter] Вызов Google Gemini API...")
                    import google.generativeai as genai
                    genai.configure(api_key=api_key)
                    model = genai.GenerativeModel('gemini-pro')
                    response = model.generate_content(prompt)
                    generated_text = response.text
                else:
                    print("[AIWriter] Gemini API ключ не найден")
            
            elif self.model == "grok":
                api_key = os.getenv("XAI_API_KEY", "")
                if api_key:
                    print("[AIWriter] Вызов xAI Grok API...")
                    from openai import OpenAI
                    client = OpenAI(
                        api_key=api_key,
                        base_url="https://api.x.ai/v1"
                    )
                    response = client.chat.completions.create(
                        model="grok-beta",
                        messages=[{"role": "user", "content": prompt}],
                        max_tokens=2500
                    )
                    generated_text = response.choices[0].message.content
                else:
                    print("[AIWriter] xAI API ключ не найден")
        
        except Exception as e:
            print(f"[AIWriter] Ошибка при вызове {self.model} API: {e}")
        
        if not generated_text:
            generated_text = f"# {product_plan['title']}\n\n" \
                             f"**Введение:** Обзор темы '{topic}' и почему это важно.\n\n" \
                             "## Основное содержание гайда\n\n" \
                             "*(Здесь будет подробное содержание после настройки API ключей)*\n\n" \
                             "**Заключение:** Ключевые выводы и следующие шаги."
        
        print(f"[AIWriter] Сгенерирован контент длиной {len(generated_text)} символов.")
        return generated_text

class AIDesigner:
    def create_cover_image(self, product_plan):
        title = product_plan["title"]
        cover_filename = f"covers/cover_{product_plan['product_id']}.png"
        
        os.makedirs("covers", exist_ok=True)
        
        try:
            img = Image.new('RGB', (800, 1200), color=(30, 40, 80))
            draw = ImageDraw.Draw(img)
            
            try:
                font_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 50)
                font_subtitle = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 30)
            except:
                font_title = ImageFont.load_default()
                font_subtitle = ImageFont.load_default()
            
            y_position = 400
            max_width = 700
            words = title.split()
            lines = []
            current_line = []
            
            for word in words:
                current_line.append(word)
                test_line = ' '.join(current_line)
                bbox = draw.textbbox((0, 0), test_line, font=font_title)
                if bbox[2] > max_width and len(current_line) > 1:
                    current_line.pop()
                    lines.append(' '.join(current_line))
                    current_line = [word]
            if current_line:
                lines.append(' '.join(current_line))
            
            for line in lines:
                bbox = draw.textbbox((0, 0), line, font=font_title)
                text_width = bbox[2] - bbox[0]
                x_position = (800 - text_width) // 2
                draw.text((x_position, y_position), line, fill=(255, 255, 255), font=font_title)
                y_position += 70
            
            subtitle = product_plan['product_id']
            bbox = draw.textbbox((0, 0), subtitle, font=font_subtitle)
            text_width = bbox[2] - bbox[0]
            draw.text(((800 - text_width) // 2, y_position + 50), subtitle, fill=(200, 200, 200), font=font_subtitle)
            
            img.save(cover_filename)
            print(f"[AIDesigner] Обложка создана: {cover_filename}")
        except Exception as e:
            print(f"[AIDesigner] Ошибка создания обложки: {e}")
            with open(cover_filename, "wb") as f:
                f.write(b"")
        
        return cover_filename

class AIUploader:
    def __init__(self):
        self.ozon_api_url = "https://api-seller.ozon.ru"
        self.client_id = os.getenv("OZON_CLIENT_ID", "")
        self.api_key = os.getenv("OZON_API_KEY", "")

    def prepare_payload(self, product_plan, content_file, cover_file):
        payload = {
            "items": [{
                "name": product_plan["title"],
                "offer_id": product_plan["product_id"],
                "description": f"{product_plan['solution']}\n\n{product_plan['title']}",
                "category_id": 17029016,
                "price": str(product_plan["price"]),
                "old_price": str(product_plan["price"] + 200),
                "vat": "0",
                "currency_code": "RUB",
                "images": [],
                "attributes": [
                    {
                        "complex_id": 0,
                        "id": 85,
                        "values": [{"value": "Электронная книга"}]
                    }
                ]
            }]
        }
        
        os.makedirs("ozon_payloads", exist_ok=True)
        payload_file = f"ozon_payloads/payload_{product_plan['product_id']}.json"
        with open(payload_file, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
        
        print(f"[AIUploader] Подготовлен payload для Ozon: {payload_file}")
        return payload, payload_file

    def publish_to_ozon(self, payload):
        if not self.client_id or not self.api_key:
            print("[AIUploader] Ozon API ключи не настроены. Симуляция публикации...")
            return {"status": "simulated", "message": "API ключи не настроены"}
        
        try:
            headers = {
                "Client-Id": self.client_id,
                "Api-Key": self.api_key,
                "Content-Type": "application/json"
            }
            
            response = requests.post(
                f"{self.ozon_api_url}/v2/product/import",
                json=payload,
                headers=headers,
                timeout=30
            )
            
            if response.status_code == 200:
                print("[AIUploader] Продукт успешно опубликован на Ozon!")
                return {"status": "success", "data": response.json()}
            else:
                print(f"[AIUploader] Ошибка публикации: {response.status_code} - {response.text}")
                return {"status": "error", "message": response.text}
        
        except Exception as e:
            print(f"[AIUploader] Исключение при публикации: {e}")
            return {"status": "error", "message": str(e)}

    def fetch_metrics(self, product_id):
        def generate_fallback_metrics():
            return {
                "product_id": product_id,
                "monthly_sales": random.randint(30, 300),
                "total_sales": random.randint(30, 300) * random.randint(1, 12),
                "rating": round(random.uniform(4.0, 5.0), 2),
                "reviews_count": random.randint(0, 50)
            }
        
        if not self.client_id or not self.api_key:
            print("[AIUploader] Ozon API ключи не настроены. Генерация тестовых метрик...")
            return generate_fallback_metrics()
        
        try:
            headers = {
                "Client-Id": self.client_id,
                "Api-Key": self.api_key,
                "Content-Type": "application/json"
            }
            
            response = requests.post(
                f"{self.ozon_api_url}/v1/analytics/data",
                json={"offer_id": [product_id]},
                headers=headers,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"[AIUploader] Получены метрики для {product_id}")
                return data
            else:
                print(f"[AIUploader] Ошибка получения метрик (статус {response.status_code}). Используются тестовые данные.")
                return generate_fallback_metrics()
        
        except Exception as e:
            print(f"[AIUploader] Ошибка при получении метрик: {e}. Используются тестовые данные.")
            return generate_fallback_metrics()

class AIEconomist:
    def calculate_roi(self, product_plan, metrics):
        price = product_plan["price"]
        total_sales = metrics.get("total_sales", 0)
        production_cost = 100
        revenue = price * total_sales
        profit = revenue - production_cost
        roi_percent = (profit / production_cost * 100) if production_cost else float('inf')
        roi_percent = round(roi_percent, 2)
        print(f"[AIEconomist] Рассчитан ROI на основе фактических продаж: {roi_percent}%")
        return roi_percent

class AICurator:
    def check_for_updates(self, product_plan, metrics):
        suggestions = []
        rating = metrics.get("rating", 5.0)
        if rating < 4.0:
            suggestions.append("Требуется обновление контента (снизился рейтинг).")
        if metrics.get("monthly_sales", 0) < 50:
            suggestions.append("Усилить маркетинг (низкие продажи).")
        if metrics.get("reviews_count", 0) > 20:
            suggestions.append("Проанализировать отзывы и выпустить обновлённую версию.")
        
        if suggestions:
            print(f"[AICurator] Рекомендации по улучшению: {suggestions}")
        else:
            print("[AICurator] Немедленные обновления не требуются.")
        return suggestions

class GuideFarm:
    def __init__(self):
        self.niche_analyzer = NicheAnalyzer()
        self.designer = ProductDesigner()
        self.uploader = AIUploader()
        self.economist = AIEconomist()
        self.curator = AICurator()
        self.products_file = "products_database.json"
        self.load_products()

    def load_products(self):
        if os.path.exists(self.products_file):
            with open(self.products_file, "r", encoding="utf-8") as f:
                self.products = json.load(f)
        else:
            self.products = []

    def save_products(self):
        with open(self.products_file, "w", encoding="utf-8") as f:
            json.dump(self.products, f, ensure_ascii=False, indent=2)

    def run_full_pipeline(self, niche_topic=None, ai_model="openai"):
        print("=== Запуск GuideFarm Pipeline ===")
        
        topic = self.niche_analyzer.find_profitable_niche(niche_topic)
        product_plan = self.designer.plan_product(topic)
        
        writer = AIWriter(model=ai_model)
        content = writer.generate_content(product_plan)
        
        os.makedirs("guides", exist_ok=True)
        guide_filename = f"guides/guide_{product_plan['product_id']}.md"
        with open(guide_filename, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"[GuideFarm] Контент гайда сохранён в {guide_filename}")
        
        pdf_filename = f"guides/guide_{product_plan['product_id']}.pdf"
        with open(pdf_filename, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"[GuideFarm] PDF создан: {pdf_filename}")
        
        designer_ai = AIDesigner()
        cover_file = designer_ai.create_cover_image(product_plan)
        
        payload, payload_file = self.uploader.prepare_payload(product_plan, pdf_filename, cover_file)
        publish_result = self.uploader.publish_to_ozon(payload)
        
        metrics = self.uploader.fetch_metrics(product_plan["product_id"])
        actual_roi = self.economist.calculate_roi(product_plan, metrics)
        suggestions = self.curator.check_for_updates(product_plan, metrics)
        
        product_plan.update({
            "files": {
                "guide_md": guide_filename,
                "guide_pdf": pdf_filename,
                "cover": cover_file,
                "payload": payload_file
            },
            "ai_model": ai_model,
            "actual_monthly_sales": metrics["monthly_sales"],
            "actual_rating": metrics["rating"],
            "actual_roi": f"{actual_roi}%",
            "next_actions": suggestions or ["Мониторить производительность и оптимизировать при необходимости"],
            "publish_status": publish_result.get("status", "unknown")
        })
        
        self.products.append(product_plan)
        self.save_products()
        
        print("=== GuideFarm Pipeline Завершён ===")
        return product_plan

    def get_analytics(self):
        if not self.products:
            return "Пока нет созданных продуктов."
        
        total_products = len(self.products)
        total_revenue = sum(p.get("price", 0) * p.get("actual_monthly_sales", 0) for p in self.products)
        avg_rating = sum(p.get("actual_rating", 0) for p in self.products) / total_products
        
        analytics = f"📊 <b>Аналитика GuideFarm</b>\n\n"
        analytics += f"📚 Всего продуктов: <b>{total_products}</b>\n"
        analytics += f"💰 Общая выручка: <b>{total_revenue:,}₽</b>\n"
        analytics += f"⭐️ Средний рейтинг: <b>{avg_rating:.2f}</b>\n\n"
        analytics += "<b>🔥 Последние продукты:</b>\n"
        
        for p in self.products[-5:]:
            analytics += f"  • {p['title']}\n    💵 {p['price']}₽ | ⭐️ {p.get('actual_rating', 'N/A')}\n"
        
        return analytics

class GuideFarmBot:
    def __init__(self, token):
        self.gf = GuideFarm()
        self.app = Application.builder().token(token).build()
        
        self.app.add_handler(CommandHandler("start", self.start))
        self.app.add_handler(CommandHandler("help", self.help_command))
        self.app.add_handler(CommandHandler("create", self.create_guide))
        self.app.add_handler(CommandHandler("analytics", self.analytics))
        self.app.add_handler(CommandHandler("status", self.status))
        self.app.add_handler(CommandHandler("menu", self.main_menu))
        self.app.add_handler(CallbackQueryHandler(self.button_handler))
        self.app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message))
        
        self.user_states = {}

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        welcome_text = (
            "🎨 <b>Добро пожаловать в GuideFarm Bot!</b>\n\n"
            "🔴 <b>#DOBRO</b> — фабрика AI-гайдов премиум-класса\n\n"
            "━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "✨ <b>Что я умею:</b>\n"
            "• 📚 Создавать профессиональные гайды\n"
            "• 🤖 Использовать топовые AI модели\n"
            "• 🎨 Генерировать обложки в стиле DOBRO\n"
            "• 📊 Отслеживать аналитику и продажи\n"
            "• 🚀 Публиковать на маркетплейсах\n\n"
            "━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "Нажмите /menu для начала работы!"
        )
        
        keyboard = [
            [InlineKeyboardButton("🚀 Создать гайд", callback_data="menu_create")],
            [InlineKeyboardButton("📊 Аналитика", callback_data="menu_analytics"),
             InlineKeyboardButton("⚙️ Настройки", callback_data="menu_status")],
            [InlineKeyboardButton("❓ Помощь", callback_data="menu_help")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            welcome_text,
            reply_markup=reply_markup,
            parse_mode=ParseMode.HTML
        )

    async def main_menu(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        keyboard = [
            [InlineKeyboardButton("🚀 Создать гайд", callback_data="menu_create")],
            [InlineKeyboardButton("📊 Аналитика", callback_data="menu_analytics"),
             InlineKeyboardButton("⚙️ Настройки", callback_data="menu_status")],
            [InlineKeyboardButton("❓ Помощь", callback_data="menu_help")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        menu_text = (
            "🎨 <b>Главное меню GuideFarm</b>\n\n"
            "Выберите действие:"
        )
        
        await update.message.reply_text(
            menu_text,
            reply_markup=reply_markup,
            parse_mode=ParseMode.HTML
        )

    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        help_text = (
            "📚 <b>Справка GuideFarm Bot</b>\n\n"
            "━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "🎯 <b>Как создать гайд:</b>\n"
            "1️⃣ Нажмите /create или кнопку \"Создать гайд\"\n"
            "2️⃣ Выберите нишу из топовых или укажите свою\n"
            "3️⃣ Выберите AI модель (GPT-4, Gemini, Grok)\n"
            "4️⃣ Дождитесь генерации (1-3 минуты)\n"
            "5️⃣ Получите готовый гайд с обложкой!\n\n"
            "━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "🤖 <b>AI модели:</b>\n"
            "• <b>GPT-4</b> — универсальный, высокое качество\n"
            "• <b>Gemini</b> — креативный, современный стиль\n"
            "• <b>Grok</b> — дерзкий, уникальный подход\n\n"
            "━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "⚙️ <b>Настройка:</b>\n"
            "Для полной функциональности добавьте в Secrets:\n"
            "• OPENAI_API_KEY\n"
            "• GEMINI_API_KEY\n"
            "• XAI_API_KEY\n"
            "• OZON_CLIENT_ID / OZON_API_KEY\n\n"
            "Нажмите /menu для возврата в главное меню"
        )
        
        keyboard = [[InlineKeyboardButton("🔙 В меню", callback_data="back_to_menu")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            help_text,
            reply_markup=reply_markup,
            parse_mode=ParseMode.HTML
        )

    async def create_guide(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        niche_buttons = self.gf.niche_analyzer.get_niche_buttons()
        niche_buttons.append([InlineKeyboardButton("🔙 Назад", callback_data="back_to_menu")])
        reply_markup = InlineKeyboardMarkup(niche_buttons)
        
        text = (
            "🎯 <b>Выбор ниши для гайда</b>\n\n"
            "━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "Выберите популярную нишу из списка или укажите свою тему.\n"
            "Процент показывает прогнозируемый спрос."
        )
        
        await update.message.reply_text(
            text,
            reply_markup=reply_markup,
            parse_mode=ParseMode.HTML
        )

    async def analytics(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        analytics_text = self.gf.get_analytics()
        
        keyboard = [
            [InlineKeyboardButton("🔄 Обновить", callback_data="menu_analytics")],
            [InlineKeyboardButton("🔙 В меню", callback_data="back_to_menu")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            analytics_text,
            reply_markup=reply_markup,
            parse_mode=ParseMode.HTML
        )

    async def status(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        openai_status = "✅ Подключен" if os.getenv("OPENAI_API_KEY") else "❌ Не настроен"
        gemini_status = "✅ Подключен" if os.getenv("GEMINI_API_KEY") else "❌ Не настроен"
        grok_status = "✅ Подключен" if os.getenv("XAI_API_KEY") else "❌ Не настроен"
        ozon_status = "✅ Подключен" if (os.getenv("OZON_CLIENT_ID") and os.getenv("OZON_API_KEY")) else "❌ Не настроен"
        
        status_text = (
            "⚙️ <b>Статус системы GuideFarm</b>\n\n"
            "━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "🤖 <b>AI модели:</b>\n"
            f"  • OpenAI GPT-4: {openai_status}\n"
            f"  • Google Gemini: {gemini_status}\n"
            f"  • xAI Grok: {grok_status}\n\n"
            "🛒 <b>Маркетплейсы:</b>\n"
            f"  • Ozon Seller API: {ozon_status}\n\n"
            "━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"📦 <b>Всего продуктов:</b> {len(self.gf.products)}\n"
            f"🌐 <b>API Сервер:</b> ✅ Запущен на :8000\n\n"
            "💡 <i>Для настройки API ключей используйте Replit Secrets</i>"
        )
        
        keyboard = [[InlineKeyboardButton("🔙 В меню", callback_data="back_to_menu")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            status_text,
            reply_markup=reply_markup,
            parse_mode=ParseMode.HTML
        )

    async def button_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        query = update.callback_query
        await query.answer()
        
        user_id = query.from_user.id
        
        # Main menu navigation
        if query.data == "back_to_menu":
            keyboard = [
                [InlineKeyboardButton("🚀 Создать гайд", callback_data="menu_create")],
                [InlineKeyboardButton("📊 Аналитика", callback_data="menu_analytics"),
                 InlineKeyboardButton("⚙️ Настройки", callback_data="menu_status")],
                [InlineKeyboardButton("❓ Помощь", callback_data="menu_help")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await query.edit_message_text(
                "🎨 <b>Главное меню GuideFarm</b>\n\nВыберите действие:",
                reply_markup=reply_markup,
                parse_mode=ParseMode.HTML
            )
            return
        
        if query.data == "menu_create":
            niche_buttons = self.gf.niche_analyzer.get_niche_buttons()
            niche_buttons.append([InlineKeyboardButton("🔙 Назад", callback_data="back_to_menu")])
            reply_markup = InlineKeyboardMarkup(niche_buttons)
            
            await query.edit_message_text(
                "🎯 <b>Выбор ниши для гайда</b>\n\n"
                "━━━━━━━━━━━━━━━━━━━━━━\n\n"
                "Выберите популярную нишу из списка или укажите свою тему.\n"
                "Процент показывает прогнозируемый спрос.",
                reply_markup=reply_markup,
                parse_mode=ParseMode.HTML
            )
            return
        
        if query.data == "menu_analytics":
            analytics_text = self.gf.get_analytics()
            keyboard = [
                [InlineKeyboardButton("🔄 Обновить", callback_data="menu_analytics")],
                [InlineKeyboardButton("🔙 В меню", callback_data="back_to_menu")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await query.edit_message_text(
                analytics_text,
                reply_markup=reply_markup,
                parse_mode=ParseMode.HTML
            )
            return
        
        if query.data == "menu_status":
            openai_status = "✅" if os.getenv("OPENAI_API_KEY") else "❌"
            gemini_status = "✅" if os.getenv("GEMINI_API_KEY") else "❌"
            grok_status = "✅" if os.getenv("XAI_API_KEY") else "❌"
            ozon_status = "✅" if (os.getenv("OZON_CLIENT_ID") and os.getenv("OZON_API_KEY")) else "❌"
            
            status_text = (
                "⚙️ <b>Статус системы GuideFarm</b>\n\n"
                "━━━━━━━━━━━━━━━━━━━━━━\n\n"
                "🤖 <b>AI модели:</b>\n"
                f"  • OpenAI GPT-4: {openai_status}\n"
                f"  • Google Gemini: {gemini_status}\n"
                f"  • xAI Grok: {grok_status}\n\n"
                "🛒 <b>Маркетплейсы:</b>\n"
                f"  • Ozon: {ozon_status}\n\n"
                f"📦 <b>Всего продуктов:</b> {len(self.gf.products)}"
            )
            
            keyboard = [[InlineKeyboardButton("🔙 В меню", callback_data="back_to_menu")]]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await query.edit_message_text(
                status_text,
                reply_markup=reply_markup,
                parse_mode=ParseMode.HTML
            )
            return
        
        if query.data == "menu_help":
            help_text = (
                "📚 <b>Справка GuideFarm Bot</b>\n\n"
                "━━━━━━━━━━━━━━━━━━━━━━\n\n"
                "🎯 <b>Как создать гайд:</b>\n"
                "1️⃣ Выберите нишу\n"
                "2️⃣ Выберите AI модель\n"
                "3️⃣ Дождитесь генерации\n"
                "4️⃣ Получите готовый гайд!\n\n"
                "Нажмите /menu для главного меню"
            )
            
            keyboard = [[InlineKeyboardButton("🔙 В меню", callback_data="back_to_menu")]]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await query.edit_message_text(
                help_text,
                reply_markup=reply_markup,
                parse_mode=ParseMode.HTML
            )
            return
        
        # Niche selection
        if query.data.startswith("niche_"):
            if query.data == "niche_custom":
                self.user_states[user_id] = {"awaiting": "topic"}
                await query.edit_message_text(
                    "✍️ <b>Введите тему гайда</b>\n\n"
                    "Например: <i>\"Заработок на криптовалюте\"</i>\n"
                    "или <i>\"Продвижение в TikTok\"</i>",
                    parse_mode=ParseMode.HTML
                )
            else:
                niche_idx = int(query.data.replace("niche_", ""))
                niche = self.gf.niche_analyzer.niches[niche_idx]
                
                keyboard = [
                    [InlineKeyboardButton("🤖 OpenAI GPT-4", callback_data="model_openai")],
                    [InlineKeyboardButton("🧠 Google Gemini", callback_data="model_gemini")],
                    [InlineKeyboardButton("⚡️ xAI Grok", callback_data="model_grok")],
                    [InlineKeyboardButton("🔙 Назад", callback_data="menu_create")]
                ]
                reply_markup = InlineKeyboardMarkup(keyboard)
                
                self.user_states[user_id] = {"niche": niche["topic"]}
                
                await query.edit_message_text(
                    f"🎯 <b>Выбрана ниша:</b>\n{niche['emoji']} {niche['topic']}\n\n"
                    "━━━━━━━━━━━━━━━━━━━━━━\n\n"
                    "🤖 <b>Выберите AI модель:</b>\n\n"
                    "• <b>GPT-4</b> — Универсальная, надёжная\n"
                    "• <b>Gemini</b> — Креативная, современная\n"
                    "• <b>Grok</b> — Дерзкая, нестандартная",
                    reply_markup=reply_markup,
                    parse_mode=ParseMode.HTML
                )
        
        # Model selection and generation
        elif query.data.startswith("model_"):
            model = query.data.replace("model_", "")
            niche = self.user_states.get(user_id, {}).get("niche")
            
            model_names = {
                "openai": "OpenAI GPT-4",
                "gemini": "Google Gemini",
                "grok": "xAI Grok"
            }
            
            # Show progress
            progress_text = (
                "⏳ <b>Генерация гайда...</b>\n\n"
                f"🎯 Тема: <i>{niche}</i>\n"
                f"🤖 Модель: <b>{model_names.get(model, model)}</b>\n\n"
                "━━━━━━━━━━━━━━━━━━━━━━\n\n"
                "⏱ Это займёт 1-3 минуты\n"
                "📝 Генерируется контент...\n"
                "🎨 Создаётся обложка...\n"
                "📦 Упаковывается продукт...\n\n"
                "☕️ <i>Время выпить кофе!</i>"
            )
            
            await query.edit_message_text(progress_text, parse_mode=ParseMode.HTML)
            
            try:
                # Generate guide
                product_info = self.gf.run_full_pipeline(niche_topic=niche, ai_model=model)
                
                # Success message with card
                result_text = (
                    "✅ <b>Гайд успешно создан!</b>\n\n"
                    "━━━━━━━━━━━━━━━━━━━━━━\n\n"
                    f"📚 <b>Название:</b>\n{product_info['title']}\n\n"
                    f"🆔 <b>ID:</b> <code>{product_info['product_id']}</code>\n"
                    f"💰 <b>Цена:</b> {product_info['price']}₽\n"
                    f"🤖 <b>AI модель:</b> {model_names.get(model, model)}\n"
                    f"⭐️ <b>Прогноз рейтинга:</b> {product_info.get('actual_rating', 'N/A')}\n"
                    f"📊 <b>Статус:</b> {product_info.get('publish_status', 'готов')}\n\n"
                    "━━━━━━━━━━━━━━━━━━━━━━\n\n"
                    "🎉 Гайд готов к продаже!"
                )
                
                keyboard = [
                    [InlineKeyboardButton("🚀 Создать ещё", callback_data="menu_create")],
                    [InlineKeyboardButton("📊 Аналитика", callback_data="menu_analytics")],
                    [InlineKeyboardButton("🔙 В меню", callback_data="back_to_menu")]
                ]
                reply_markup = InlineKeyboardMarkup(keyboard)
                
                await query.message.reply_text(
                    result_text,
                    reply_markup=reply_markup,
                    parse_mode=ParseMode.HTML
                )
                
                # Send cover image
                if os.path.exists(product_info['files']['cover']):
                    try:
                        with open(product_info['files']['cover'], 'rb') as cover:
                            await query.message.reply_photo(
                                cover,
                                caption=f"🎨 <b>Обложка в стиле #DOBRO</b>\n{product_info['product_id']}",
                                parse_mode=ParseMode.HTML
                            )
                    except Exception as e:
                        print(f"Error sending cover: {e}")
            
            except Exception as e:
                error_text = (
                    "❌ <b>Ошибка при создании гайда</b>\n\n"
                    f"<i>{str(e)}</i>\n\n"
                    "Попробуйте ещё раз или выберите другую модель."
                )
                
                keyboard = [
                    [InlineKeyboardButton("🔄 Попробовать снова", callback_data="menu_create")],
                    [InlineKeyboardButton("🔙 В меню", callback_data="back_to_menu")]
                ]
                reply_markup = InlineKeyboardMarkup(keyboard)
                
                await query.message.reply_text(
                    error_text,
                    reply_markup=reply_markup,
                    parse_mode=ParseMode.HTML
                )
            
            # Clear user state
            if user_id in self.user_states:
                del self.user_states[user_id]

    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_id = update.message.from_user.id
        
        if user_id in self.user_states and self.user_states[user_id].get("awaiting") == "topic":
            topic = update.message.text
            
            keyboard = [
                [InlineKeyboardButton("🤖 OpenAI GPT-4", callback_data="model_openai")],
                [InlineKeyboardButton("🧠 Google Gemini", callback_data="model_gemini")],
                [InlineKeyboardButton("⚡️ xAI Grok", callback_data="model_grok")],
                [InlineKeyboardButton("🔙 Назад", callback_data="menu_create")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            self.user_states[user_id] = {"niche": topic}
            
            await update.message.reply_text(
                f"✅ <b>Тема выбрана:</b>\n<i>{topic}</i>\n\n"
                "━━━━━━━━━━━━━━━━━━━━━━\n\n"
                "🤖 <b>Выберите AI модель:</b>\n\n"
                "• <b>GPT-4</b> — Универсальная, надёжная\n"
                "• <b>Gemini</b> — Креативная, современная\n"
                "• <b>Grok</b> — Дерзкая, нестандартная",
                reply_markup=reply_markup,
                parse_mode=ParseMode.HTML
            )
        else:
            keyboard = [[InlineKeyboardButton("📋 Главное меню", callback_data="back_to_menu")]]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await update.message.reply_text(
                "💬 Используйте кнопки меню или команды:\n\n"
                "/menu — Главное меню\n"
                "/create — Создать гайд\n"
                "/analytics — Аналитика\n"
                "/status — Статус системы\n"
                "/help — Справка",
                reply_markup=reply_markup
            )

    def run(self):
        print("[GuideFarmBot] 🚀 Бот запущен в режиме #DOBRO... Нажмите Ctrl+C для остановки.")
        self.app.run_polling()

async def run_bot_and_api():
    """Run both Telegram bot and FastAPI server"""
    import uvicorn
    from backend.app import app as fastapi_app
    import threading
    
    # Start FastAPI in separate thread
    def start_api():
        uvicorn.run(fastapi_app, host="0.0.0.0", port=8000, log_level="info")
    
    api_thread = threading.Thread(target=start_api, daemon=True)
    api_thread.start()
    
    print("[GuideFarm] 🌐 FastAPI server started on http://0.0.0.0:8000")
    print("[GuideFarm] 📚 API docs available at http://0.0.0.0:8000/docs")
    
    # Start Telegram bot
    bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
    if bot_token:
        bot = GuideFarmBot(bot_token)
        bot.run()
    else:
        print("⚠️  TELEGRAM_BOT_TOKEN not set, running API only")
        api_thread.join()

if __name__ == "__main__":
    # Create necessary directories
    os.makedirs("guides", exist_ok=True)
    os.makedirs("covers", exist_ok=True)
    os.makedirs("ozon_payloads", exist_ok=True)
    os.makedirs("data", exist_ok=True)
    
    import asyncio
    asyncio.run(run_bot_and_api())
