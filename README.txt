# نشر صفحة رسالة الحب على Render

1. فك ضغط الملف.
2. ارفع محتويات المجلد إلى مستودع GitHub جديد.
3. في Render اختر New + ثم Web Service واربط مستودع GitHub.
4. اختر Python كبيئة.
5. اجعل Build Command:
   pip install -r requirements.txt
6. اجعل Start Command:
   gunicorn app:app
7. اضغط Deploy وانتظر اكتمال النشر.
8. انسخ رابط onrender.com الذي يظهر لك؛ سيعمل على Safari وChrome.

للتجربة المحلية:
   pip install -r requirements.txt
   python app.py

رمز الدخول الحالي: 010108
