import os
from groq import Groq

api_key = os.getenv("GROQ_API_KEY") 
client = Groq(api_key=api_key)
def improve_resume_text(text: str) -> str:
    try:
        if not text.strip():
            return "Ma'lumot kiritilmagan."
            
        prompt = f"""
        Sen professional IT recruiter va CV yozuvchisan. 
        Quyidagi 'Experience' bo'limini backend developer uchun ATS-friendly va professional qilib qayta yozib ber. 
        Natija faqat matn ko'rinishida bo'lsin: {text}
        """
        
        completion = client.chat.completions.create(
            # Model nomini yangiladik:
            model="llama-3.3-70b-versatile", 
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
        )
        
        content = completion.choices[0].message.content
        return content if content is not None else text

    except Exception as e:
        # Xatolikni terminalda ko'rish uchun:
        print(f"AI Error: {e}")
        return text