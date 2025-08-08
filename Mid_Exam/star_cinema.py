class Star_Cinema:
    _hall_list=[]
    def entry_hall(self):
        Star_Cinema._hall_list.append(self)
class Hall(Star_Cinema):
    def __init__(self,rows,cols,hall_no) -> None:
        self._seats={}
        self._show_list=[]
        self._rows=rows
        self._cols=cols
        self._hall_no=hall_no
        self.entry_hall()
    def entry_show(self,id,movie_name,time):
        show=(f"SHOW ID : {id}, MOVIE NAME : {movie_name}, SHOW TIME : {time}")
        self._show_list.append(show)
        self._seats[id] = [[0] * self._cols for _ in range(self._rows)]
    def book_seats(self,id,seats_list):
        if id not in self._seats:
            print("Invalid ID")
            return    
        for row,col in seats_list:
            if row>=self._rows or col>=self._cols:
                print('INVALID SEAT ID')
                return
            if self._seats[id][row][col]==1:
                print(f"SEAT [{row} {col}] ALREADY BOOKED.")
            else:
                self._seats[id][row][col]=1
                print(f"SEAT[{row} {col}] BOOKED FOR YOU.")
    def show_list(self):
        print(self._show_list)
    def view_available_seats(self,id):
            for seats_id in self._seats:
                if id==seats_id:
                  print(self._seats)
                else:
                    print("INVALID ID")

chinama=Hall(4,4,1)
chinama.entry_show(1,"BARBIE",'1:00')


while True:
    print('\n')
    print('1.VIEW ALL SHOW.')
    print('2.VIEW AVAILABLE SEATS')
    print('3.BOOK TICKET')
    print('4.EXIT')
    option=int(input('ENTER OPTION : '))
    print("\n")
    if option==1:
     print('*** SHOW INFO ***')
     chinama.show_list()
    elif option==2:
     print('*** SEAT INFO ***')
     id=int(input('SHOW ID : '))
     chinama.view_available_seats(id)
    elif option==3:
        print("*** TICKET BOOKING ***")
        id=int(input("ENTER SHOW ID : "))
        row=int(input("ENTER ROW : "))
        col=int(input("ENTER COLUMN : "))
        chinama.book_seats(id,[(row,col)])
    elif option==4:
        print("*** THANK YOU ***")
        print('\n')
        break

        
             
         



        

    
        
        