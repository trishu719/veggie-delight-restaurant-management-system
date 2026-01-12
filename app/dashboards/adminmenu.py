from app.domain.foodmenu import load_menu,display_menu,main
from app.domain.addfood import additem
from app.domain.deleteitem import deleteitem
from app.domain.placeorder import placeorder
class AdminMenu:
    @staticmethod
    def restaurant_menu():
        while True:
            print("\n=========ADMIN MENU==========")
            print("1.View Menu")
            print("2.Add Food")
            print("3. Place Order")
            print("4. Delete Item")
            print("5.Sales Report")
            print("6.Book Table")
            print("7.Exit")
            
            choice=input("Enter choice:")
            
            if choice=="1":
                main()
            elif choice=="2":
                additem()
            elif choice=="3":
                placeorder()
            elif choice=="4":
                deleteitem()    
            elif choice == "5":
                from app.report.sales import load_orders, generate_revenue_report, print_report
                orders = load_orders()
                report = generate_revenue_report(orders)
                print_report(report)
            elif choice=="6":
                from app.domain.table_controller import bookingtable
                bookingtable()
            elif choice=="7":
                print("Thank you for visiting! ")
                break
            else:
                print("Invalid choice")