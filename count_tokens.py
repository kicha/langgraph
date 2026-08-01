from groq import Groq
from dotenv import load_dotenv
from transformers import AutoTokenizer
tokenizer = AutoTokenizer.from_pretrained("meta-llama/Llama-3.3-70B-Instruct")
load_dotenv()
CONTEXT_WINDOW = 131072  # llama-3.3-70b-versatile
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Summarize this document: ..."},
    {"role": "assistant", "content": "Sure, here's the summary..."},
    {"role": "user", "content": "Now translate it to French."},
]

txt = "**The Rise of AI in India: A New Era of Growth and Development**\n\n**Introduction**\n\nArtificial Intelligence (AI) has emerged as a transformative technology, revolutionizing the way we live, work, and interact with each other. With its growing importance globally, AI is poised to play a significant role in India's economic growth and development. As the country strives to become a major player in the global economy, the adoption of AI is expected to drive innovation, improve efficiency, and enhance decision-making. In this blog, we will explore the rise of AI in India, driven by government initiatives, technological advancements, and increasing demand for AI-powered solutions.\n\n**Current State of AI in India**\n\nIndia's AI landscape is rapidly evolving, with key players, startups, and research institutions making significant contributions to the development and adoption of AI. Currently, AI is being applied in various sectors, including:\n\n* **Chatbots and virtual assistants**: Many Indian companies are using chatbots to provide customer support and enhance user experience.\n* **Image and speech recognition**: AI-powered image and speech recognition technologies are being used in applications such as facial recognition, voice assistants, and language translation.\n* **Predictive analytics and machine learning**: Indian companies are leveraging predictive analytics and machine learning to analyze data, identify patterns, and make informed decisions.\n* **Robotics and automation**: AI-powered robotics and automation are being used in industries such as manufacturing, healthcare, and logistics.\n\nThe growth of AI in India is evident from the increasing investment in AI startups, job market demand for AI professionals, and adoption of AI in various industries. According to a report, the Indian AI market is expected to reach $7.8 billion by 2025, growing at a CAGR of 33.8%. The demand for AI professionals is also on the rise, with the job market expected to create over 100,000 new jobs in the next few years.\n\n**Government Initiatives and Policies**\n\nThe Indian government has recognized the potential of AI and has launched several initiatives to promote its adoption. Some of the key initiatives include:\n\n* **National AI Strategy**: The government has launched a National AI Strategy, which aims to make India a leader in AI by 2025.\n* **AI Task Force**: The government has set up an AI Task Force to provide recommendations on the development and adoption of AI.\n* **Funding for AI research and development**: The government has allocated significant funds for AI research and development, including the establishment of AI research centers and institutes.\n\nThe government has also introduced several policies and regulations to support the growth of AI in India. These include:\n\n* **Data protection and privacy laws**: The government has introduced data protection and privacy laws to ensure the secure use of data in AI applications.\n* **Intellectual property rights for AI innovations**: The government has introduced intellectual property rights for AI innovations to encourage innovation and entrepreneurship.\n* **Tax incentives for AI startups**: The government has introduced tax incentives for AI startups to encourage investment and growth.\n\n**Technological Advancements and Innovation**\n\nTechnological advancements are driving the adoption of AI in India, with several innovations and developments taking place in the country. Some of the key technological advancements include:\n\n* **Cloud computing and data storage**: Cloud computing and data storage are enabling the development and deployment of AI applications.\n* **Internet of Things (IoT) and edge computing**: IoT and edge computing are enabling the development of AI-powered applications in industries such as manufacturing, healthcare, and logistics.\n* **Natural Language Processing (NLP) and computer vision**: NLP and computer vision are enabling the development of AI-powered applications in areas such as language translation, image recognition, and speech recognition.\n\nThe innovation ecosystem in India is also thriving, with several startups, incubators, and research institutions working on AI-related projects. Some of the key innovations include:\n\n* **AI-powered agriculture and farming**: AI-powered agriculture and farming are being used to improve crop yields, reduce waste, and enhance farmer incomes.\n* **AI-driven financial inclusion and banking**: AI-driven financial inclusion and banking are being used to provide financial services to underserved populations.\n* **AI-based education and skill development**: AI-based education and skill development are being used to improve learning outcomes, enhance student engagement, and develop skills in areas such as AI, data science, and cybersecurity.\n\n**Industry Applications and Adoption**\n\nAI is being adopted in various industries in India, including:\n\n* **Healthcare**: AI-powered diagnosis, patient engagement, and personalized medicine are being used to improve healthcare outcomes.\n* **Finance**: AI-driven risk management, fraud detection, and customer service are being used to enhance financial services.\n* **Education**: AI-based learning platforms, adaptive assessments, and student engagement are being used to improve learning outcomes.\n* **Manufacturing**: AI-powered predictive maintenance, quality control, and supply chain optimization are being used to enhance manufacturing efficiency.\n\nSeveral companies and organizations have successfully adopted AI in India, including:\n\n* **Tata Consultancy Services (TCS)**: TCS has developed several AI-powered applications, including chatbots, virtual assistants, and predictive analytics platforms.\n* **Infosys**: Infosys has developed AI-powered applications in areas such as healthcare, finance, and manufacturing.\n* **HDFC Bank**: HDFC Bank has developed AI-powered applications in areas such as customer service, risk management, and fraud detection.\n* **Apollo Hospitals**: Apollo Hospitals has developed AI-powered applications in areas such as diagnosis, patient engagement, and personalized medicine.\n\n**Challenges and Limitations**\n\nDespite the growth of AI in India, there are several challenges and limitations that need to be addressed. Some of the key challenges include:\n\n* **Data quality and availability**: The quality and availability of data are critical for the development and deployment of AI applications.\n* **Talent and skill gap**: There is a significant talent and skill gap in India, with a shortage of professionals with expertise in AI, data science, and machine learning.\n* **Infrastructure and computational resources**: The infrastructure and computational resources required for AI development and deployment are significant, and India needs to invest in these areas to support the growth of AI.\n* **Regulatory and ethical concerns**: There are several regulatory and ethical concerns related to AI, including data protection, privacy, and bias, that need to be addressed.\n\nTo address these challenges, several initiatives and solutions are being developed, including:\n\n* **Data annotation and labeling platforms**: Data annotation and labeling platforms are being developed to improve the quality and availability of data.\n* **AI training and certification programs**: AI training and certification programs are being developed to address the talent and skill gap.\n* **Cloud-based AI infrastructure and services**: Cloud-based AI infrastructure and services are being developed to provide access to computational resources and infrastructure.\n* **Ethics and governance frameworks for AI development and deployment**: Ethics and governance frameworks for AI development and deployment are being developed to address regulatory and ethical concerns.\n\n**Conclusion**\n\nThe rise of AI in India is a significant trend that is expected to drive growth, innovation, and development in the country. With the government's initiatives and policies, technological advancements, and increasing demand for AI-powered solutions, India is poised to become a major player in the global AI market. However, there are several challenges and limitations that need to be addressed, including data quality and availability, talent and skill gap, infrastructure and computational resources, and regulatory and ethical concerns.\n\nAs we look to the future, it is clear that AI will play a significant role in shaping India's economy, society, and future growth. With the emergence of new trends and applications, such as explainable AI, edge AI, and AI-powered robotics, the potential for AI in India is vast. To harness this potential, it is essential for stakeholders, including government, industry, and individuals, to work together to address the challenges and limitations and create a supportive ecosystem for AI development and deployment.\n\nIn conclusion, the rise of AI in India is a significant trend that is expected to drive growth, innovation, and development in the country. With the right initiatives, policies, and investments, India can become a leader in AI and reap the benefits of this transformative technology. As we move forward, it is essential to prioritize AI education, research, and development, and to create a supportive ecosystem for AI innovation and entrepreneurship. With the potential for AI to transform industries, improve lives, and drive economic growth, the future of AI in India is bright, and it is essential for us to work together to harness this potential and create a better future for all." 
    

def count_tokens_local(text: str) -> int:
    """Option 1: Count tokens locally using the Hugging Face tokenizer.
    Requires: pip install transformers
    Requires: HF account + accepted license for meta-llama/Llama-3.3-70B-Instruct
              + `huggingface-cli login` or HF_TOKEN env var set.
    """
    
    tokens = tokenizer.encode(text)
    return len(tokens)


def count_tokens_groq(text: str, api_key: str) -> dict:
    """Option 2: Get token counts from a real Groq API call's usage stats.
    Requires: pip install groq
    Note: this actually sends a completion request (small cost/latency),
    it does not just "count" tokens for free.
    """

    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": text}],
        max_tokens=8000,  # minimize completion cost since we only want prompt_tokens
    )
    return {
        "prompt_tokens": response.usage.prompt_tokens,
        "completion_tokens": response.usage.completion_tokens,
        "total_tokens": response.usage.total_tokens,
    }


def analyze_context_usage(messages: list, tokenizer, max_completion_tokens: int = 1024):
    """
    Breaks down what's occupying the context window and what's free.
    messages: list of {"role": ..., "content": ...} dicts (system, user, assistant, tool, etc.)
    """
    breakdown = []
    total_input_tokens = 0

    for i, msg in enumerate(messages):
        content = msg["content"] if isinstance(msg["content"], str) else str(msg["content"])
        n_tokens = len(tokenizer.encode(content))
        total_input_tokens += n_tokens
        breakdown.append({
            "index": i,
            "role": msg["role"],
            "tokens": n_tokens,
            "preview": content[:60].replace("\n", " ") + ("..." if len(content) > 60 else "")
        })

    reserved_for_output = max_completion_tokens
    used = total_input_tokens + reserved_for_output
    free = CONTEXT_WINDOW - used

    print(f"{'Role':<12}{'Tokens':<10}Preview")
    print("-" * 70)
    for b in breakdown:
        print(f"{b['role']:<12}{b['tokens']:<10}{b['preview']}")

    print("-" * 70)
    print(f"Total input tokens:          {total_input_tokens}")
    print(f"Reserved for output:         {reserved_for_output}")
    print(f"Total used (input + output): {used}")
    print(f"Free / remaining:            {free}")
    print(f"Context window:              {CONTEXT_WINDOW}")
    print(f"Utilization:                 {used / CONTEXT_WINDOW * 100:.1f}%")

    return {"total_input": total_input_tokens, "free": free, "used": used, "breakdown": breakdown}

if __name__ == "__main__":
    sample_text = txt 
    print(f"Sample text length: {len(sample_text.split())} words")
    # --- Option 1: Local tokenizer ---
    try:
        local_count = count_tokens_local(sample_text)
        print(f"\n[Local tokenizer] Token count: {local_count}")
    except Exception as e:
        print(f"\n[Local tokenizer] Failed: {e}")
        print("\n  -> Make sure you've run `huggingface-cli login` and accepted")
        print("\n     the model license at https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct")

    # --- Option 2: Groq API ---
    import os
    groq_key = os.environ.get("GROQ_API_KEY")
    if groq_key:
        try:
            usage = count_tokens_groq(sample_text, groq_key)
            print(f"[Groq API] Usage: {usage}")
        except Exception as e:
            print(f"\n[Groq API] Failed: {e}")
    else:
        print("\n[Groq API] Skipped — set GROQ_API_KEY env var to enable this check.")
        
        
    analyze_context_usage(messages, tokenizer, max_completion_tokens=2048)