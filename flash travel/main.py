from datetime import datetime


class User:
    def __init__(self,  name, email,password):
        
        self.name = name
        self.email = email
        self.password=password
        
    def modifier_profil(self, new_name):
        self.nom = new_name
        # print(f"Le profil de {self.nom} a été mis à jour.")
    
    def delete_profil(self,new_name):
        self.name=new_name
        # print("modifier avec succes")
        
use_1=User(1,"julien","ivan@.com")

# print(use_1.email)

class Journey:
    def __init__(self, to_going, destination, price):
        self.to_going = to_going
        self.destination = destination
        self.price = price

    def afficher_details(self):
        return f"Voyage {self.id_journey}: de {self.to_going} vers {self.destination}"
    
    def add(self):
        print("journet ajoute avec succes")

class Reservation:
    def __init__(self,  journey, passager_name):
        self.journey = journey
        self.passager_name = passager_name
        self.confirme = False

    def confirmer_paiement(self):
        self.confirme = True
        # print(f"Réservation {self.id_reservation} confirmée pour {self.passager_nom} !")
        
    def modify(self):
         self.confirme=True
        #  print("modifier avec success")
         



class Client(User):
    def __init__(self, name, email,password, your_fidelity=0):
        
        super().__init__(name, email,password)
        self.your_fidelity = your_fidelity
        self.password=password

    def reserver_voyage(self, journey):
        print(f"Le client {self.name} a réservé un voyage vers {journey.destination}.")
        
client1=Client('julien','julien@.com',"client",3)
# print(client1.name)


class Employe(User):
    def __init__(self,name, email,password,poste):
        super().__init__(name, email,password)
        self.poste = poste

    def boarding_valided(self, tiket):
        
        tiket.statut = "Used"
        print(f" the employe {self.nom} ({self.poste}) tiket valided {tiket.ref_billet}.")
        
        
Employe1=Employe("ivan",
               'admin.com',  
                      12345,
              'maintenacien')


class Trip:
    def __init__(self, departure_city, destination_city, departure_time, arrival_time):
        self.departure_city = departure_city
        self.destination_city = destination_city
        self.dep_t = datetime.strptime(departure_time, "%H:%M")
        self.arr_t = datetime.strptime(arrival_time, "%H:%M")

    def calculate_duration(self):
        duration = self.arr_t - self.dep_t
        hours, remainder = divmod(duration.seconds, 3600)
        minutes = remainder // 60
        return f"{hours}h {minutes} min"

    def get_itinerary(self):
        return f"Route: {self.departure_city} -> {self.destination_city} (Dep: {self.dep_t.strftime('%H:%M')})"
    

                           # --- PHASE 2:
class BusTrip(Trip):
    def __init__(self, departure, destination, dep_t, arr_t, fixed_fare):
        super().__init__(departure, destination, dep_t, arr_t)
        self.fixed_fare = fixed_fare
        self.vehicle_type = "Intercity Bus"

    def boarding_procedure(self):
        return "Manual Check: SMS confirmation and ID."

class FlightTrip(Trip):
    def __init__(self, departure, destination, dep_t, arr_t, eco_price, business_price):
        super().__init__(departure, destination, dep_t, arr_t)
        self.fares = {"Eco": eco_price, "Business": business_price}
        self.vehicle_type = "Charter Flight"

    def boarding_procedure(self):
        return "Strict Check: Passport scan and QR code boarding pass."

                                         # --- (ENCAPSULATION) ---
class Ticket:
    def __init__(self, trip, passenger_name, travel_class="Eco"):
        self.trip = trip
        self.passenger = passenger_name
                                           
        self.issued_at = datetime.now()
        
                                             
        self.__seat_number = None
        self.__is_validated = False
        
      
        if isinstance(trip, FlightTrip):
            self.__sealed_price = trip.fares[travel_class]
        else:
            self.__sealed_price = trip.fixed_fare

    @property
    def final_price(self):
        
        """Read-only access to the price. It cannot be modified from outside."""
        return self.__sealed_price

    def confirm_payment(self, seat_id):

        if self.__is_validated:
            return "Error: Ticket already validated."
        
        self.__seat_number = seat_id
        self.__is_validated = True
        return f"Payment Success! Seat {self.__seat_number} locked for {self.passenger}."

                                        

                                        # (Kinshasa to Goma)
                                        
goma_flight = FlightTrip("Kinshasa", "Goma", "08:00", "10:45", 250, 600)

# bus_bukavu = BusTrip("Goma", "Bukavu", 20)
# print(bus_bukavu.departure_city)

                                # 2. Create a Ticket for Nyamugabo
my_ticket = Ticket(goma_flight, "Nyamugabo Kayenga Julien", "Eco")


                                        # 3. Running the Test Output
print(f"--- FLASH TRAVEL SYSTEM ---")
print(my_ticket.trip.get_itinerary())
print(f"Duration: {my_ticket.trip.calculate_duration()}")
print(f"Issued on: {my_ticket.issued_at.strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Sealed Price: {my_ticket.final_price} $")

# 4. Final Validation
print(my_ticket.confirm_payment("12A"))

class bateau(Trip):
    def __init__(self, departure_city, destination_city, departure_time, arrival_time):
        super().__init__(departure_city, destination_city, departure_time, arrival_time)










# class Expedition:
#     def __init__(self, contenu, poids):
#         self.contenu = contenu          
#         self.poids = poids              

#     def calculer_frais_douane(self, tarif_par_kg):
#         return self.poids * tarif_par_kg

# class Transport:
#     def __init__(self, immatriculation, mode, capacite_totale):
#         self.immatriculation = immatriculation
#         self.mode = mode  
#         self.capacite_totale = capacite_totale
#         self.places_reservees = 0

#     def calculer_capacite_restante(self):
#         disponible = self.capacite_totale - self.places_reservees
#         return disponible
    
# class Billet:
#     def __init__(self, billet_id, voyage, passager):
#         self.billet_id = billet_id
#         self.voyage = voyage
#         self.passager = passager
#         self.code_qr = f"QR-{billet_id}"

#     def generer_recapitulatif(self):
#         info = f"Billet n°{self.billet_id} - Passager: {self.passager.nom}"
#         details = f"Trajet: {self.voyage.depart} vers {self.voyage.destination}"
#         return f"{info} | {details}"