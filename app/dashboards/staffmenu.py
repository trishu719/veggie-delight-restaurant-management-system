from app.domain.foodmenu import load_menu,display_menu,main
from app.domain.table_controller import bookingtable
from app.domain.placeorder import placeorder
class StaffMenu:
    @staticmethod
    def restaurant_menu():
        while True:
            print("\n========STAFF MENU==========")
            print("1.View Menu")
            print("2. Place Order")
            print("3.Book Table")
            print("4.Exit")
            
            choice=input("Enter choice:")
            
            if choice=="1":
                main()
            elif choice=="2":
                placeorder() 
            elif choice=="3":
                bookingtable()
            elif choice=="4":
                print("Thank you for visiting!")
                break
            else:
                print("Invalid choice")
