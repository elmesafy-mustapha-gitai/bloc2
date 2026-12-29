x=float(input("Premier nombre :"))
y=float(input("Deuxiéme nombre :"))
if x==0 or y==0 :
    print("produit nul")
elif x>0 and y>0 or x<0 and y<0 :
    print("produit positive")
else :
    print("produit négative")