
def customerinfo():
    name = input("enter your name: ")
    movietitle = input("enter movie title: ")
    return name, movietitle

def numberoftickets():
    numoftickets = int(input("how many tickets do you want to buy"))
    while numoftickets <= 0:
        print("you cannot enter 0 or less number of tickets")
        numoftickets = int(input("how many tickets do you want to buy"))
    totalbeforediscountsandhst = 0
    i = 0
    while i < numoftickets:
        age = int(input("enter age: "))
        if age < 13:
            totalbeforediscountsandhst = totalbeforediscountsandhst + 9.50
        elif age <= 64:
            totalbeforediscountsandhst = totalbeforediscountsandhst + 16.50
        else:
            totalbeforediscountsandhst = totalbeforediscountsandhst + 11.00
        i = i + 1
    return numoftickets, totalbeforediscountsandhst

def calculationsfortotal(totalbeforediscountsandhst, numoftickets, loyaltymembership=False):
    movieexperience = input("choose standard, 3d or vip: ")
    while movieexperience != "standard" and movieexperience != "3d" and movieexperience != "vip":
        print("not valid movie experience. please enter standard, 3d or vip.")
        movieexperience = input("choose standard, 3d or vip: ")
    if movieexperience == "standard":
        extrapayment = 0
    elif movieexperience == "3d":
        extrapayment = 4.50
    else:
        extrapayment = 10.00
    totalbeforediscountsandhst = totalbeforediscountsandhst + (numoftickets * extrapayment)
    discount = 0
    if numoftickets >= 5:
        discount = totalbeforediscountsandhst * 0.10
    if loyaltymembership:
        discount = discount + (totalbeforediscountsandhst - discount) * 0.05
    newdiscount = totalbeforediscountsandhst - discount
    hst = newdiscount * 0.13
    total = newdiscount + hst
    return movieexperience, totalbeforediscountsandhst, discount, hst, total

def display_receipt(name, movietitle, movieexperience, numoftickets,totalbeforediscountsandhst, discount, hst, total):
        print("receipt and information below:")
        print("customer name:", name)
        print("movie title:", movietitle)
        print("movie experience:", movieexperience)
        print("number of tickets:", numoftickets)
        print("total before discounts and HST: $", totalbeforediscountsandhst)
        print("total Discount: $", discount)
        print("hst: $", hst)
        print("final amount: $", total)

def main():
    anothercustomer = "yes"
    while anothercustomer == "yes":
        print("movie ticket booking system")
        name, movietitle = customerinfo()
        numoftickets, totalbeforediscountsandhst = numberoftickets()
        loyaltyanswer = input("are you a loyalty member say yes or no: ")
        while loyaltyanswer != "yes" and loyaltyanswer != "no":
            print("enter yes or no.")
            loyaltyanswer = input("are you a loyalty member say yes or no: ")
        loyalty = loyaltyanswer == "yes"
        movieexperience, totalbeforediscountsandhst, discount, hst, total = calculationsfortotal(totalbeforediscountsandhst, numoftickets, loyaltymembership=loyalty)
        display_receipt(name, movietitle, movieexperience, numoftickets,totalbeforediscountsandhst, discount, hst, total)
        anotherone = input("will another customer book after this entry say yes or no: ")
        while anotherone != "yes" and anotherone != "no":
            print("enter yes or no.")
            anotherone = input("will another customer book after this entry say yes or no: ")
        anothercustomer = anotherone
    print("booking system closing")
main()
