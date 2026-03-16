""" ملف قائمة المهام
:هنا تحدد ماذا سيفعل هؤلاء الموظفون
(Agent)يتم ربطها بـ (Task) كل مهمة 
(Expected Output) تحدد فيه المخرجات المتوقعة 

"""

from crewai import Task  # القالب" المخصص لإنشاء المهام"
# agents.py نقوم باستدعاء (العملاء) الذين صنعناهم في الملف
from agents import researcher, news_writer
from tools import tool   # استدعاء الأدوات التي قد تحتاجها المهمة

## Research task
research_task=Task(
    # أو التعليمات المفصلة (Prompt)هذا هو الـ
    description= (
        "Identify the next big trend in {topic}."
        "Focus on identifying pros and cons and the overall narrative."
        "Your final report should clearly articulate the key points,"
        "its market opportunities , and potential risks."
    ),
    # هذا السطر بالغ الأهمية! يخبر العميل كيف يجب أن يكون شكل النتيجة النهائية
    # تقرير شامل من 3 فقرات (حددنا مقدار الكتابة)
    expected_output= "A comprehensive 3 paragraphs long report on the latest AI trends.",
    # نحن نحدد "صندوق الأدوات"، والعميل يختار "الأداة المناسبة" ومتى يستخدمها
    tools= [tool],     # الادوات الي ممكن يحتاجها
    agent= researcher  # المسؤول عن المهمة
)

## writing task with language model configuration 
write_task= Task(
    description= (
        "Compose an insightful article on {topic}."
        "Focus on the latest trends and how it's impacting the industry."
        "This article should be easy to understand , engaging , and positive."
    ),
    # (لكي يظهر العناوين والخط العريض بشكل جميل) Markdown مقالاً من 4 فقرات وبصيغة 
    expected_output= 'A 4 paragraph article on {topic} advancments formatted as markdown.',
    tools= [tool],
    agent= news_writer,
    # تعني أن المهمة يمكن أن تبدأ في الخلفية (لكن هنا الكاتب يعتمد على الباحث) :True
    # تعني أن الكاتب يجب أن ينتظر حتى ينتهي الباحث تماماً ويستلم منه المعلومات :False
    async_execution= False,
    # بإنشاء ملف وحفظ المقال بداخله CrewAI بدل من طبع النتيجة في شاشة الكود فقط؛ يقوم 
    output_file= 'new-blog-post.md'
)

