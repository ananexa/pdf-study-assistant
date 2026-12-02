# 📚 PDF Study Assistant (RAG Chatbot)

یک دستیار هوشمند مطالعه اسناد بر پایه معماری RAG (Retrieval-Augmented Generation) که به کاربران اجازه می‌دهد فایل‌های PDF (جزوه‌های درسی، مقالات یا مستندات) را آپلود کرده و به زبان فارسی یا انگلیسی از محتوای آن‌ها سوال بپرسند.

## 📸 پیش‌نمایش برنامه

![تصویر محیط برنامه](demo.png)

## ✨ ویژگی‌ها
- پرسش‌وپاسخ دقیق بر اساس متن: پاسخ‌دهی صرفاً مبتنی بر محتوای فایل آپلودشده برای جلوگیری از توهم مدل (Hallucination).
- پشتیبانی از زبان فارسی و انگلیسی: استفاده از مدل Embedding چندزبانه برای درک عمیق متون فارسی.
- رابط کاربری ساده و تعاملی: پیاده‌سازی شده با Streamlit برای آپلود سریع فایل و چت لحظه‌ای.

## 🛠️ تکنولوژی‌ها و ابزارهای استفاده‌شده
- Python
- LangChain (LCEL): مدیریت زنجیره پردازش و بازیابی اطلاعات
- مدل زبانی (LLM) و بردارساز: استفاده از Groq API با مدل openai/gpt-oss-20b و مدل بردارساز چندزبانه Hugging Face (paraphrase-multilingual-MiniLM-L12-v2)
- پایگاه داده برداری (Vector Store): استفاده از FAISS برای جستجوی معنایی سریع و سبک روی اسناد
- Streamlit: رابط کاربری تحت وب

## 🚀 راهنمای نصب و اجرا

1. کلون کردن مخزن:
   `bash
   git clone https://github.com/ananexa/pdf-study-assistant.git


   python -m venv venv
# ویندوز:
venv\Scripts\activate
# مک و لینوکس:
source venv/bin/activate

pip install -r requirements.txt

GROQ_API_KEY="your_groq_api_key_here"

streamlit run app.py