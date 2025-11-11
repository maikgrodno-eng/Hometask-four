class Pizza:

    def __init__(self):

        self.size = None
        self.cheese = False
        self.pepperoni = False
        self.mushrooms = False
        self.onions = False
        self.bacon = False

    def __str__(self):

        ingredients = []

        if self.cheese:
            ingredients.append("сыр")

        if self.pepperoni:
            ingredients.append("пепперони")

        if self.mushrooms:
            ingredients.append("грибы")

        if self.onions:
            ingredients.append("лук")

        if self.bacon:
            ingredients.append("бекон")

        return f"\nРазмер пиццы - {self.size} см. \nсостав: {', '.join(ingredients)}."


class PizzaBuilder:

    def __init__(self):
        self.reset()

    def reset(self):
        self.pizza = Pizza()
        return self

    def set_size(self, size):
        self.pizza.size = size
        return self

    def add_cheese(self):
        self.pizza.cheese = True
        return self

    def add_pepperoni(self):
        self.pizza.pepperoni = True
        return self

    def add_mushrooms(self):
        self.pizza.mushrooms = True
        return self

    def add_onions(self):
        self.pizza.onions = True
        return self

    def add_bacon(self):
        self.pizza.bacon = True
        return self

    def get_pizza(self):
        return self.pizza


class PizzaDirector:

    def __init__(self, some_builder):

        self.builder = some_builder

    def make_pizza(self, size, cheese=False, pepperoni=False, mushrooms=False, onions=False, bacon=False):

        self.builder.set_size(size)

        self.builder.reset()

        self.builder.set_size(size)

        if cheese:
            self.builder.add_cheese()

        if pepperoni:
            self.builder.add_pepperoni()

        if mushrooms:
            self.builder.add_mushrooms()

        if onions:
            self.builder.add_onions()

        if bacon:
            self.builder.add_bacon()

        return self.builder.get_pizza()


some_builder = PizzaBuilder()

director = PizzaDirector(some_builder)

user_pizza_one = director.make_pizza("большая 32", True, pepperoni=True, onions=True)

print(user_pizza_one)

user_pizza_two = director.make_pizza("средняя 27", False, mushrooms=True, bacon=True, onions=True)

print(user_pizza_two)

user_pizza_three = director.make_pizza("маленькая 22", True, mushrooms=True, pepperoni=True, onions=False)

print(user_pizza_three)
