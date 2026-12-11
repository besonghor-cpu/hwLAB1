Exchange_rate = 4100 

amount_usd =float(input("Enter the amound it usd:"))
amount_riel = amount_usd * Exchange_rate

print(f"Total amound : {amount_riel: ,.2f} KHR")