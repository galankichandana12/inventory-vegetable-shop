#vegetables shop billing system
items=['brinjal','onion','tomato','potato','chilles','carrot','Drumsticks',
       'Banana','cucumber','Radish']
quantitys=[20,25,15,25,30,15,15,20,18,25]
prices=[65,20,25,45,35,48,50,20,35,60]
cost_price=[60,18,22,40,30,42,44,16,25,50]
#owner login
owner_username='admin'
owner_password='1234'

cart_item=[]
cart_qty=[]
cart_amount=[]
while True:
    print('------- Login --------')
    print('1.owner login')
    print('2.customer')
    print('3.Exit')
    ch=int(input('Choose one option:'))
    if ch ==1:
        username=input('Enter username:')
        password=input('Enter a password:')
        if username==owner_username and password== owner_password:
            print('Login successful! Welcome owner')
            while True:
                print('-------- Owner menu -------')
                print('1.Add item')
                print('2.view items')
                print('3.Modify items')
                print('4.remove items')
                print('5.Reports')
                print('6.Logout')
        
                ch=int(input('Enter choice:'))
                #add item
                if ch==1:
                    while True:
                        name=input('Enter adding item name:')
                        price=int(input('Enter item price:'))
                        qty=float(input('Enter Quantity:'))
                        items.append(name)
                        prices.append(price)
                        quantitys.append(qty)
                        print('Item is added successfully')
                        ch=input('Do you want to add another item(yes/no):')
                        if ch=='no':
                            break
                #view item list        
                elif ch==2:
                    print('items list:')
                    for i in range(1,len(items)):
                        print(items[i],'     ',prices[i],'     ',quantitys[i])
                # Modification of items        
                elif ch==3:
                    while True:
                        name=input('Enter  Modify item name:')
                        if name in items:
                            idx=items.index(name)
                            prices[idx]=int(input('Enter new price:'))
                            quantitys[idx]=float(input('Enter new quantity:'))
                            print('item modified successfully')
                        else:
                            print('Item not found')
                        ch=input('Do you want to modify another item(yes/no):')
                        if ch=='no':
                            break
                     
                      
                #deleting a item
                elif ch == 4:
                    while True:
                       name=input('Enter deleting item name:')
                       if name in items:
                          idx=items.index(name)
                          items.pop(idx)
                          prices.pop(idx)
                          quantitys.pop(idx)
                          print('item is removed successfully')
                       else:
                         print('item is not found')
                       ch=input('Do you want to delete another item(yes/no):')
                       if ch=='no':
                         break
                #Reports
                elif ch == 5:
                    while True:
                        print('-------Report Menu ------')
                        print('1.Total sales report')
                        print('2.Total profit report')
                        print('3.Item-wise profit/loss report')
                        print('4.Remaining stock report')
                        print('5.Exit')
                        ch=int(input('choose one option:'))
                        #Total sales report
                        if ch ==1:
                            total_sales=0
                            for i in range(1,len(cart_item)):
                                total_sales=total_sales+cart_amount[i]
                            print('Total sales:',total_sales)
                         #Total profit report   
                        elif ch ==2:
                            total_profit=0
                            for i in range(len(cart_item)):
                                item_name=cart_item[i]
                                qty=cart_qty[i]
                                idx=items.index(item_name)
                                profit=(prices[idx]-cost_prices[idx])*qty
                                total_profit=total_profit+profit
                            print('Total profit:',total_profit)
                        #Item-Wise Profit/loss    
                        elif ch==3:
                            print('-------Item-wise profit/loss-----')
                            print('item '       ' profit/loss')
                            for i in range(len(items)):
                                sold=0
                                for j in range(len(cart_item)):
                                    if items[i]==cart_items[j]:
                                        sold=sold+cart_qty[j]
                                profit= (prices[i]-cost_price[i])*sold
                                print(items[i],'        ',profit)
                        #Remaining stock        
                        elif ch == 4:
                           print('---- Remaining stock---')
                           print('item,'    ',left qty')
                           for i in range(len(items)):
                               print(items[i],'      ',quantitys[i])
                        #Exit       
                        elif ch==5:
                           break
                        else:
                            print('choose correct option')
                #Logout           
                elif ch==6:

                    print('...logout...')
                    break
                else:
                    print('choose correct option:')



        else:
           print('wrong username and password')
    elif ch==2:
      print('----- Welcome customer')
      while True:
          print('-------Customer menu---------')
          print('1.View items:')
          print('2.Add items:')
          print('3.Generate bill')
          print('4.Exit')
          ch=int(input('choose one option:'))
          #View items
          if ch==1:
              print('----- Available items-----')
              for i in range(len(items)):
                  print(items[i],'    ',prices[i])
          #Add items        
          elif ch==2:
              while True:
                  item=input('What do you want:')
                  if item == '  ' or item ==  'done':
                      break
                  if item in items:
                      qty=float(input('How many kgs do you want:'))
                      idx=items.index(item)
                      if qty<=quantitys[idx]:
                          amt=qty*prices[idx]
                          cart_item.append(item)
                          cart_qty.append(qty)
                          cart_amount.append(amt)
                          quantitys[idx]=quantitys[idx]-qty
                      else:
                          print('out of stock')
                          
                  else:
                      print(item,'is not available')
          # Generate bill           
          elif ch==3:
               print('*'*18,'vcube bill','*'*18)
               total=0
               for item in zip(cart_item,cart_qty,cart_amount):
                   print(f'{item[0]:<15}{item[1]:<15}{item[2]:<15}')
                   total=total+item[2]
               print('-'*40)
               print(' '*28,'total bill:',total)
          #Exit     
          elif ch==4:
               print('Thank you ! Visit Again....')
               break
          else:
               print('choose correct option')
    elif ch==3:
       ch=input('Do you want to close the shop(yes/no):')
       if ch=='yes':
           print('closing the shop')
       print('Exiting...')
       break
    else:
       print('choose correct option:')
    


                        









                        
 



                        
                    
                                















                
