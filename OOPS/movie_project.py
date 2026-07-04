class Movie:
    def __init__(self, movie_name:str, total_seat:int, ticket_price:int, booked_seat:int):
        self.movie_name = movie_name
        self.total_seat = total_seat
        self.ticket_price = ticket_price
        self.booked_seat = booked_seat
    
    def book_ticket(self, num_ticket) -> None:
        if(self.booked_seat + num_ticket <= self.total_seat):
            self.booked_seat += num_ticket
            print(f"{num_ticket} ticket booked successfully")
        else:
            print(f"Soory! not enough seats available. Available seats: {self.total_seat - self.booked_seat}")
        

    def show_status(self) -> None:
        print(f"Movie Name: {self.movie_name}")
        print(f"Total seats: {self.total_seat}")
        print(f"Booked seats: {self.booked_seat}")
        print(f"Ticket price: {self.ticket_price}")

m1 = Movie("Inception", 100, 50, 0)
m1.show_status()
m1.book_ticket(90)
m1.show_status()
m1.book_ticket(11)