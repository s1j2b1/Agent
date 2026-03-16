""" (الموظفون) ملف
:كل عميل له (Agents) هنا تقوم بتعريف العملاء 
(Role)      الدور مثل كاتب محتوى أو باحث تقني  
(Goal)      الهدف ماذا نريد منه أن يحقق         
(Backstory) القصة الخلفية شخصية ليتقن الدور 

"""

from crewai import Agent        # القالب الأساسي لصناعة الموظفين

# لتقرأ منه مفاتيحك السرية .env وظيفتها الأمان تذهب لملف مخفي اسمه 
# دون أن تضطر لكتابتها داخل الكود مباشرة
from dotenv import load_dotenv
load_dotenv()
import os

# (LangChain عبر مكتبة) Gemini الطريقة القديمة لربط موديل 
from langchain_google_genai import ChatGoogleGenerativeAI

# CrewAIالخاصة بـ LLM هذه واجهة 
# وغيرها بطريقة موحّدة Gemini \ OpenAI \ Groq :تسمح لك تستخدم
from crewai import LLM  # CrewAI الطريقة الحديثة والمباشرة من 

# الإيجنت يستخدمها أثناء التفكير Google search, API الأداة غالبًا بحث قراءة ملف
from tools import tool  # tools.py هنا نستورد "أداة البحث" التي عرفناها في ملف 

# Gemini نقوم بتعريف مفتاح جوجل "لبيئة النظام" ليتمكن البرنامج من الاتصال بسيرفرات 
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

# الطريقة القديمة
# Call the model 
llm = ChatGoogleGenerativeAI(
    model= "gemini/gemini-2.5-flash",
    verbose= True,
    temperature= 0.5  # مقياس الإبداع
)

# الطريقة الحديثة
# (Gemini) تعريف "العقل" الذي سيفكر به الإيجنت 
llm = LLM(
    model="gemini/gemini-2.5-flash",  # نحدد اسم النموذج
    # إذا كان 0: سيكون الموديل حرفياً جداً ومملاً
    # إذا كان 1: سيكون مبدعاً جداً وقد يبدأ بالتأليف من رأسه
    temperature=0.5   # درجة الإبداع (0.5 تعني متوازن بين الدقة والابتكار)
)


""" مهمة جداً؟ وما هي هذه العملية؟ verbose=True لماذا
verbose=False: تخيل أنك طلبت من موظف عندك اكتب لي بحثاً إذا كان
الموظف سيختفي لساعة ثم يعطيك الورقة النهائية لن تعرف ماذا فعل في تلك الساعة
الموظف سيتحدث بصوت عالٍ وهو يعمل verbose=True: إذا كان 
الآن سأفتح جوجل.. وجدت معلومة عن كذا.. سأقوم بصياغتها.. الآن سأراجع الكاتب
(Thought Processمرحلة الـ ) لماذا هي مهمة للتعلم؟ لأنك ستشاهد تفكير الذكاء الاصطناعي 
(مرحلة الـ Thought Process). ستراه وهو يقرر استخدام الأداة،
Agentsوستراه إذا أخطأ كيف يصحح لنفسه. في عالم الـ
(Reasoning + Acting) ReAct هذه تسمى حلقة  
"""
""" وظيفته بمجرد الكتابة له؟ Agentكيف يعرف الـ
System Prompt تأخذ التعليمات التي كتبتها وتضعها في قالب ضخم يسمى CrewAI مكتبة 
وتقول له Gemini ترسل هذا القالب للنموذج
تجاهل شخصيتك الأصلية، أنت الآن موظف بصفتك كذا، وهدفك كذا """
# (The Researcher) الموظف الأول 
researcher=Agent(
    role="Senior Researcher",  # مسمى الوظيفة
    # crew.py الأقواس {} هي التي ستستقبل الموضوع من ملف 
    goal=f"Uncover ground breaking technologies in {topic}",  # الهدف
    # "تجعله "يتحدث" أثناء تفكيره سترى كلاماً مثل "أنا الآن أبحث في جوجل.." "أنا وجدت كذا
    verbose=True,  # الشفافية
    # تجعله يتذكر المعلومات التي مر عليها أثناء المهمة لكي لا يكرر البحث
    memory=True,   
    # القصة الخلفية هذه هي "شخصية" العميل قصة قوية = أداء أفضل
    backstory=(
        "Driven by curiosity , you 're at the forefront of"
        "innovation , eager to explore and share knowledge that could change"
        "the world."
    ),
    tools= [tool],         # "tools.py" نعطيه أداة البحث التي عرفناها في 
    llm=llm,               # Gemini نربطه بعقل 
    allow_delegation=True  # يسمح له بطلب المساعدة أو تفويض مهام لغيره

)

""" لماذا أعطينا أداة البحث للكاتب
(Fact Checking في عام.. ويشعر بالشك :(التحقق من الحقائق X أحياناً قد يواجه الكاتب جملة مثل: تأسست شركة 
بالداة يمكنه التأكد من المعلومة بسرعة دون الحاجة للرجوع للباحث
(Filling Gaps مثلا إذا نسي الباحث ذكر اسم المدير التنفيذي الجديد :(سد الثغرات
يستطيع الكاتب تكملة النقص لكي لا يتعطل سير العمل
(Flexibility إعطاء الأداة للكاتب لا يجبره على استخدامها، بل يتركها له كـ"خيار" :(المرونة

هل هذا ضروري؟
لا. في كثير من المشاريع نمنع الأدوات عن الكاتب لنجبره على استخدام معلومات الباحث فقط
(لأن كل بحث يستهلك من رصيدك) APIولتوفير تكلفة الـ 
"""
# (The Writer) الموظف الثاني 
news_writer=Agent(
    role='Writer',
    goal='Narrate compelling tech stories about {topic}',
    verbose=True,
    memory=True,
    # "قصته أنه "خبير في تبسيط المواضيع المعقدة
    backstory=(
        "With a flair for simplifying complex topics , you craft"
        "engaging narratives that captivate and educate , brining new"
        "discoveries to light in an accessible manner."
    ),
    tools=[tool],
    llm=llm,
    allow_delegation= False  # الكاتب لا يفوض أحداً، هو من ينهي العمل
)

