class Role_choice:
    OWNER = 'Owner'
    CUSTOMER = 'Customer'
    CHOICES = [
        (OWNER, 'Owner'),
        (CUSTOMER, 'Customer'),
    ]
class Car_type:
    SEDAN = 'Sedan'
    SUV = 'SUV'
    HATCHBACK = 'Hatchback'
    CONVERTIBLE = 'Convertible'
    CHOICES = [
        (SEDAN, 'Sedan'),
        (SUV, 'SUV'),
        (HATCHBACK, 'Hatchback'),
        (CONVERTIBLE, 'Convertible'),
    ]

class Transmission_type:
    AUTOMATIC = 'Automatic'
    MANUAL = 'Manual' 
    CHOICES = [
        (AUTOMATIC, 'Automatic'),
        (MANUAL, 'Manual'),
    ]