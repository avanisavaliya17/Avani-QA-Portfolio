import udf

while True:
    print("**************************************")
    print("1. Oddeven")
    print("2. Max of Two")
    print("3. Max of Three")
    print("4. Fibonacci")
    print("5. Exit")
    print("*************************************")

    choice=int(input("Enter your choice : "))

    print("************************************")

    if choice==1:
        a=int(input("Enter Value : "))
        udf.oddeven(a)

    elif choice==2:
        a=int(input("Enter Value : "))
        b=int(input("Enter Value : "))
        udf.maxoftwo(a,b)

    elif choice==3:
        a=int(input("Enter Value : "))
        b=int(input("Enter Value : "))
        c=int(input("Enter Value : "))
        udf.maxofthree(a,b,c)

    elif choice==4:
        a=int(input("Enter Value : "))
        udf.fibonacci(a)

    elif choice==5:
        print("Thankyou for using our Services")
        print("****************************************")
        break
    else:
        print("Invalid choice. Please try Again")
        print("****************************************")
