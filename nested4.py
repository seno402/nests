num=input("enter a 4 digit number")
if len(num)==4:
    mid=len(num)//2
    midOne=int(num[mid-1])
    midTwo=int(num[mid])
    
    print(f"\nProduct of mid digits ({midOne}) * {midTwo}) = {midOne * midTwo}")

else:
  print("\nIt's not a 4 digit number! so try again")