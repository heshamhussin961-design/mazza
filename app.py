import os
from flask import Flask, render_template, request

app = Flask(__name__)

# --- 1. قاعدة بيانات السِرب (تم توسيعها لتغطي مجالات أكثر) ---
people_db = [
    {"name": "أحمد", "skills": ["برمجة", "تطوير ويب"], "interest": "تقني", "status": "متاح"},
    {"name": "سارة", "skills": ["تصميم", "UI/UX", "هوية بصرية"], "interest": "فني", "status": "متاح"},
    {"name": "خالد", "skills": ["تسويق", "إدارة", "تخطيط"], "interest": "تجارة", "status": "متاح"},
    {"name": "منى", "skills": ["كتابة محتوى", "ترجمة"], "interest": "تعليمي", "status": "متاح"},
    {"name": "نور", "skills": ["تطوير أعمال", "مالية", "دراسة جدوى"], "interest": "تجارة", "status": "متاح"},
    {"name": "عمر", "skills": ["مبيعات", "علاقات عامة"], "interest": "تجارة", "status": "متاح"},
    {"name": "ليلى", "skills": ["سوشيال ميديا", "إدارة حملات"], "interest": "تسويق", "status": "متاح"},
    {"name": "حسام", "skills": ["تشغيل", "لوجستيات", "إدارة موارد"], "interest": "عام", "status": "متاح"},
]

# --- 2. دوال المنطق (تم تحسين الذكاء) ---
def analyze_idea(title, description):
    text = (title + " " + description).lower()
    
    # قيم افتراضية
    category = "مشروع عام"
    needed_skills = ["إدارة", "مالية"] # أي مشروع يحتاج إدارة ومالية

    # 1. تحليل المشاريع التقنية
    if any(x in text for x in ["تطبيق", "موقع", "برنامج", "منصة", "ويب"]):
        category = "تقني (Tech)"
        needed_skills.extend(["برمجة", "تطوير ويب", "تصميم"])

    # 2. تحليل المشاريع التجارية/التسويقية (مثل شركة تسويق)
    elif any(x in text for x in ["تسويق", "إعلان", "ميديا", "ترويج", "agency"]):
        category = "خدمات تسويقية (Agency)"
        needed_skills.extend(["تسويق", "سوشيال ميديا", "كتابة محتوى", "تصميم", "مبيعات"])

    # 3. تحليل المشاريع التشغيلية (مثل مطعم، كافيه، محل)
    elif any(x in text for x in ["مطعم", "كافيه", "محل", "متجر", "بييع", "أكل", "قهوة"]):
        category = "مشروع تجاري/تشغيلي (Retail)"
        needed_skills.extend(["تشغيل", "تسويق", "تطوير أعمال", "تصميم"]) # تصميم للمنيو والديكور

    # 4. تحليل التعليم
    elif any(x in text for x in ["دورة", "كتاب", "تدريب", "كورس"]):
        category = "تعليمي (Education)"
        needed_skills.extend(["كتابة محتوى", "تعليم", "تصميم"])

    # 5. تحليل الفن
    elif any(x in text for x in ["فيلم", "رسم", "شعار", "فيديو"]):
        category = "فني (Creative)"
        needed_skills.extend(["تصميم", "هوية بصرية", "سوشيال ميديا"])
        
    return category, needed_skills

def find_team(needed_skills, category):
    team = []
    # نبحث عن أشخاص يمتلكون المهارات المطلوبة
    for person in people_db:
        if person["status"] == "متاح":
            # هل الشخص يمتلك أي مهارة من المهارات المطلوبة؟
            matches = [skill for skill in person["skills"] if skill in needed_skills]
            if matches:
                # نضيف المهارة التي طابقت لغرض العرض لاحقاً
                person["matched_role"] = matches[0]
                team.append(person)
    
    # تحسين الاختيار: نأكد عدم تكرار الأدوار بشكل مبالغ فيه ونحاول تنويع الفريق
    # (في هذا النموذج البسيط سنكتفي بإرجاع أول 6 مناسبين)
    return team[:6]

def generate_plan(category, team):
    # خطط مخصصة حسب النوع
    if "تقني" in category:
        steps = ["تحليل المتطلبات ورسم الواجهات", "برمجة النسخة الأولية (MVP)", "ربط قواعد البيانات", "تجربة المستخدم واختبار الأخطاء", "الإطلاق الرسمي"]
        duration = "4-6 أسابيع"
    elif "تسويق" in category:
        steps = ["دراسة السوق والمنافسين", "تحديد الجمهور المستهدف", "بناء استراتيجية المحتوى", "تصميم الهوية والحملات", "إطلاق الحملات الإعلانية", "تحليل النتائج"]
        duration = "3 أسابيع"
    elif "تجاري" in category or "مطعم" in category: # للمطاعم والمحلات
        steps = ["دراسة الجدوى واختيار الموقع", "استخراج التراخيص والتجهيز", "تصميم المنيو/الهوية", "تجهيز فريق التشغيل والمعدات", "الافتتاح التجريبي", "الافتتاح الرسمي"]
        duration = "2-3 أشهر"
    elif "تعليمي" in category:
        steps = ["هيكلة المنهج", "إعداد المحتوى النصي والمرئي", "المراجعة والتدقيق", "رفع المواد على المنصة", "التسويق والنشر"]
        duration = "شهر واحد"
    else:
        steps = ["دراسة الفكرة", "تحديد الموارد المطلوبة", "توزيع المهام", "التنفيذ", "المتابعة والتقييم"]
        duration = "غير محدد"
    
    # توزيع الأدوار بناءً على المهارة التي طابقت
    roles = {}
    for member in team:
        # نستخدم المهارة التي وجدناها متطابقة سابقاً
        role_name = member.get("matched_role", member['skills'][0])
        roles[member['name']] = role_name

    return steps, duration, roles

# --- 3. نقطة الربط مع HTML (لم تتغير) ---
@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        title = request.form.get('idea_title')
        desc = request.form.get('idea_desc')
        
        category, skills = analyze_idea(title, desc)
        team = find_team(skills, category)
        steps, duration, roles = generate_plan(category, team)
        
        return render_template('index.html', 
                             result=True,
                             title=title,
                             category=category,
                             team=team,
                             steps=steps,
                             duration=duration,
                             roles=roles)
    
    return render_template('index.html', result=False)

if __name__ == '__main__':
    # هنا التغيير الوحيد: نأخذ البورت من النظام والهوست يكون 0.0.0.0
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=False)