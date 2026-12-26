class Circle:
    def __init__(self, position:tuple, mass:float, radius:float, restitution=1, initial_velocity=(0, 0)):
        self.position = position
        self.mass = mass
        self.radius = radius
        self.velocity = initial_velocity
        self.restitution = restitution
        self.colliding = False

        