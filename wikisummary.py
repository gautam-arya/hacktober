import wikipedia

def get_summary(topic, sentences=2):
    try:
        summary = wikipedia.summary(topic, sentences=sentences)
        print(f"🔍 {topic}:\n{summary}")
    except wikipedia.exceptions.DisambiguationError as e:
        print("Too many matches. Try one of:", e.options[:5])
    except Exception as e:
        print("Error:", e)

# get_summary("Homi Bhabha")
