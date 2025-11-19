import sys
if len(sys.argv) == 5:
    script_name = sys.argv[0]
    name= sys.argv[1]
    price_per_unit= float(sys.argv[2])
    quantity= int(sys.argv[3])
    discount= float(sys.argv[4])
    print("user provided input")
else:
    script_name=sys.argv[0]
    name="laptop"
    price_per_unit= 45666.2
    quantity= 2
    discount= 30.0
total= price_per_unit * quantity
discount_amount= (discount / 100) * total
final_amount= total - discount_amount
print("script name:",script_name)
print("name:",name)
print("quantity:",quantity)
print("price per unit:",price_per_unit)
print("discount provided:",discount,"%")
print("total amount:",total)
print("final amount after discount:",final_amount)
