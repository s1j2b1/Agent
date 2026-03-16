# ملف التشغيل غرفة العمليات التي تجمع الجميع لتبدأ العمل


""" ملف الادارة
"هو "مقر الإدارة crew.py هي قائمة المهام، فإن tasks.py الموظفون و agents.py إذا اعتبرنا 

(The Assembly) لتجميع 
tasks.py والمهام التي كتبتُها في import عمل
بدونه العميل والمهام مجرد أكواد معزولة لا تعرف بعضها

(The Process) تحديد سير العمل 
الأول ينهي عمله ثم يسلمه للثاني؟ (Sequential) هل سيعملون بالترتيب 
(Hierarchical) أم سيعملون بطريقة إدارية 
process=Process.sequential :غالباً ستجد كوداً يشبه 

(The Kickoff) أمر البداية 
بمجرد تشغيل هذا الملف، يبدأ الذكاء الاصطناعي في تنفيذ المهام فعلياً

"""

from crewai import Crew, Process
from agents import researcher, news_writer
from tasks import research_task, write_task

""" (Hierarchical Process) و العمل الهرمي (Sequential Process) العمل المتسلسل 
(Sequential Process)
يبدأ الأول المهمة وعندما ينتهي يرسل مخرجاته للعميل الثاني ليبدأ المهمة الثانية، وهكذا
نستخدمه لما كل مهمة تعتمد على التي قبلها لا يمكن للكاتب أن يكتب قبل انهاء الباحث عمله

(Hierarchical Process)
بتعيين مدير فأنت لا تعطي المهام للموظفين مباشرة بل تعطيها للمدير CrewAI يقوم نظام 
المدير هو من يقرر: مَن مِن الموظفين أنسب لهذه المهمة؟
وهل النتيجة التي قدمها الموظف جيدة أم يطلب منه إعادتها؟

نستخدمه في المشاريع المعقدة التي تتطلب اتخاذ قرارات بشأن من يفعل ماذا 
أو عندما تريد جودة عالية جداً لأن المدير يراجع خلف الموظفين
إذا كانت المهام غير واضحة الترتيب وتحتاج لذكاء لتقدير من يبدأ أولاً
إذا كنت تريد الحصول على أعلى جودة ممكنة (لأن هناك عملية "مراجعة" داخلية)

## crew1.py (Hierarchical Process) لعمل 
"""
crew=Crew(
    agents= [researcher,news_writer],  # الموظفون
    tasks= [research_task,write_task], # المهام
    process= Process.sequential        # طريقة العمل: تسلسلية (البحث أولاً ثم الكتابة)
)

# أمر العمل
## start the task execution process with enhanced feedback 
""" {topic} نحن هنا نخبر البرنامج: يا أيها الفريق، أينما وجدت كلمة 
AI in healthcare استبدلها بكلمة Tasksأو الـ Agentsداخل ملفات الـ 
الي هي مهمة البحث هذا يجعل الكود يغيير الموضوع من مكان واحد فقط (ملف التشغيل) 
"""
result= crew.kickoff(inputs= {'topic':'AI in healthcare'})  # بدأ العمل و مهمة البحث
print(result)  # طباعة النتيجة النهائية

