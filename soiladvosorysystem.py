soil_ph=float(input("Enter the soil ph(between 0 and 14)"))
if soil_ph <=5.5:
    soil_type='Acidic'
    AI_advice='Add agricultural lime; suitable for crops like potatoes and pinapples'
elif 5.6>= soil_ph <=7.5:
    soil_type='Neutral'
    AI_advice='Ideal for most crops such as maize,beans,and vegetables'
elif 7.5>  soil_ph <14:
    soil_type='Alkaline'
    AI_advice='Add organic matter or suffer suitable for barley and cabbage'
else:
    print("The soil ph is invalid")

print("The soil ph :",soil_ph)
print("The soil type: ",soil_type)
print("The AI advice :",AI_advice)