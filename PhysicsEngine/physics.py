import math
import objects

class World:
    def __init__(self,dimensions:tuple, gravity=0):

        self.dimensions = dimensions

        self.border_width = 25

        self.border_dimensions = tuple(x - y for x, y in zip(self.dimensions, (self.border_width, self.border_width)))

        self.gravity = gravity
        self.objects = []

        self.cell_dim = (30, 30)

    def place_obj_in_grid(self, object, grid):
        """Creates a spatial hash grid and inserts the object inside it"""
        keys = []
        radius = int(object.radius)
        for i in range(-radius, radius+1, radius):
            cell = int((object.position[0] + i) // self.cell_dim[0]) , int((object.position[1]) // self.cell_dim[1])
            if cell not in keys:
                keys.append(cell)
        
        for j in range(-radius, radius+1, radius):
            cell = int((object.position[0]) // self.cell_dim[0]) , int((object.position[1] + j) // self.cell_dim[1])
            if cell not in keys:
                keys.append(cell)

        for key in keys:
            if key in grid:
                grid[key].append(object)
            else:
                grid[key] = [object]
        return grid

    

    def update_velocity_collisions(self, obj1, obj2):

        dx = obj1.position[0] - obj2.position[0]
        dy = obj1.position[1] - obj2.position[1]
        d = math.sqrt(dx * dx + dy * dy)

        if d == 0.0: d = 0.0001

        dist = obj1.radius + obj2.radius
        overlap = dist - d
        
        normal = tuple((p1 - p2)/dist for p1, p2 in zip(obj1.position, obj2.position))

        sum_inv_mass = (1/obj1.mass) + (1/obj2.mass)

        if overlap > 0:

            # Separation inversely proportional to mass
            separation_1 = ((1 / obj1.mass) / sum_inv_mass) * overlap
            separation_2 = ((1 / obj2.mass) / sum_inv_mass) * overlap

            obj1.position = (obj1.position[0] + normal[0] * separation_1,
                             obj1.position[1] + normal[1] * separation_1)

            
            obj2.position = (obj2.position[0] - normal[0] * separation_2, 
                             obj2.position[1] - normal[1] * separation_2)

        restitution = min(obj1.restitution, obj2.restitution)

        impulse_vector = tuple((1+restitution)*(u2 - u1)*(1/sum_inv_mass) for u1, u2 in zip(obj1.velocity, obj2.velocity))
        impulse = impulse_vector[0] * normal[0] + impulse_vector[1] * normal[1]

        delta_v1 = tuple(n * impulse/obj1.mass for n in normal)
        delta_v2 = tuple(-n * impulse/obj2.mass for n in normal)

        obj1.velocity = tuple(deltav + u for deltav, u in zip(delta_v1, obj1.velocity))
        obj2.velocity = tuple(deltav + u for deltav, u in zip(delta_v2, obj2.velocity))

        obj1.position = tuple(x + (1/60)*y for x, y in zip(obj1.position, obj1.velocity))
        obj2.position = tuple(x + (1/60)*y for x, y in zip(obj2.position, obj2.velocity))


    def Run(self):

        iterations = 10

        for i in range(iterations):

            grid = {}

            for object in self.objects:

                object.colliding = False

                object.position = tuple(x + (1/(60*iterations))*y for x, y in zip(object.position, object.velocity)) # Update Position
                object.velocity = (object.velocity[0], object.velocity[1] + self.gravity) # Update Velocity due to Gravity

                grid = self.place_obj_in_grid(object, grid) #Spatial Hash Grid

                #Check Boundaries

                if isinstance(object, objects.Circle):

                    if object.position[0] <= self.border_width + object.radius and object.velocity[0] < 0: 
                        offset = self.border_width + object.radius - object.position[0]
                        object.position = (object.position[0] + offset, object.position[1])
                        object.velocity = (-object.velocity[0] * object.restitution, object.velocity[1])
                    if object.position[0] >= self.border_dimensions[0] - object.radius  and object.velocity[0] > 0: 
                        offset = self.border_dimensions[0] - object.radius - object.position[0]
                        object.position = (object.position[0] + offset, object.position[1])
                        object.velocity = (-object.velocity[0] * object.restitution, object.velocity[1])
                    if object.position[1] <= self.border_width + object.radius and object.velocity[1] < 0: 
                        offset = self.border_width + object.radius - object.position[1]
                        object.position = (object.position[0], object.position[1] + offset)
                        object.velocity = (object.velocity[0], -object.velocity[1] * object.restitution)
                    if object.position[1] >= self.border_dimensions[1] - object.radius and object.velocity[1] > 0: 
                        offset = self.border_dimensions[1] - object.radius - object.position[1]
                        object.position = (object.position[0], object.position[1] + offset)
                        object.velocity = (object.velocity[0], -object.velocity[1] * object.restitution)

            #Detect Collisions

            collisionCheck = 0

            for coord in grid:
                objects_checked = []
                for obj1 in grid[coord]:
                    for obj2 in grid[coord]:
                        if ((obj1, obj2) or (obj2, obj1) not in objects_checked) and obj1 != obj2:
                            objects_checked.append((obj1, obj2))

                            dist_squared = (obj1.position[0]-obj2.position[0])**2 + (obj1.position[1]-obj2.position[1])**2
                            collisionCheck += 1
                            if dist_squared <= (obj1.radius + obj2.radius)**2:
                                obj1.colliding = True
                                obj2.colliding = True

                                self.update_velocity_collisions(obj1, obj2)

        print(f"\rNum of collisions being checked: {collisionCheck}", end="")





