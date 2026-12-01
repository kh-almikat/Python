class Shop:
    def __init__(self, CustomerName):
        # Initialize the shopping cart and the customer's name
        self.Curt_List = []  # Empty list to store cart items
        self.CustomerName = CustomerName  # Customer's name
    
    def add_to_cart(self, item):
        # Method to add an item to the customer's cart
        self.Curt_List.append(item)  # Append item to the cart list


# Create an instance of Shop for xyz
xyz = Shop("xyz")

# Add items to xyz's cart
xyz.add_to_cart("Phone")
xyz.add_to_cart("Laptop")
xyz.add_to_cart("Headphone")

# Print xyz's cart list
print('xyz\'s Curt List:', xyz.Curt_List)


# Create another instance of Shop for abc
abc = Shop('abc')

# Add items to abc's cart
abc.add_to_cart('Sharee')
abc.add_to_cart('Hijab')
abc.add_to_cart('Makeup')

# Print abc's cart list
print('abc\'s Curt List:', abc.Curt_List)


"""
xyz's Curt List: ['Phone', 'Laptop', 'Headphone']
abc's Curt List: ['Sharee', 'Hijab', 'Makeup']
"""