from restaurant_mod import Restaurant, IceCreamStand
r1 = Restaurant('monal', 'mughalai')
r1.descibes_restuarant()
r1.set_number_served(34)
r1.increment_number_served(16)
r1.show_number_served()


r2 = IceCreamStand('Hico', 'chocolate')
r2.descibes_restuarant()
r2.show_flavors()