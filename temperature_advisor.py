Temperature=int(input("Enter current temperature: "))
if Temperature<15:
    Ai_advise="It's cold- Wear a jacket."
elif Temperature<25:
    Ai_advise="The weather is pleasant-Enjoy your day."
elif Temperature<35:
    Ai_advise="It's warm-Stay hydrated."
else:
    Ai_advise="It's hot- Avoid outdoor activities."
print("Temperature: ",Temperature )
print("AI Advise: ",Ai_advise)