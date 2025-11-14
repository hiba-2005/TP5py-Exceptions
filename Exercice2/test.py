

from exception import  ReservationException , Evenement

try:
    event = Evenement("Concert", 5)
    event.reserver("", 2)
except ReservationException as e:
    print("Erreur:", e)