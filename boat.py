class Boat:

    def __init__(self):

        self.x = 0
        self.y = 0
        self.direction = ""
        self.started = False


    def depart(self, x, y, direction):

        if x >= 0 and x <= 4 and y >= 0 and y <= 4:

            self.x = x
            self.y = y
            self.direction = direction

            self.started = True


    def sail(self):

        if self.started == False:
            return

        if self.direction == "NORTH":

            if self.y > 0:
                self.y = self.y - 1

        elif self.direction == "SOUTH":

            if self.y < 4:
                self.y = self.y + 1

        elif self.direction == "EAST":

            if self.x < 4:
                self.x = self.x + 1

        elif self.direction == "WEST":

            if self.x > 0:
                self.x = self.x - 1


    def port(self):

        if self.started == False:
            return

        if self.direction == "NORTH":
            self.direction = "WEST"

        elif self.direction == "WEST":
            self.direction = "SOUTH"

        elif self.direction == "SOUTH":
            self.direction = "EAST"

        elif self.direction == "EAST":
            self.direction = "NORTH"


    def starboard(self):

        if self.started == False:
            return

        if self.direction == "NORTH":
            self.direction = "EAST"

        elif self.direction == "EAST":
            self.direction = "SOUTH"

        elif self.direction == "SOUTH":
            self.direction = "WEST"

        elif self.direction == "WEST":
            self.direction = "NORTH"


    def status(self):

        if self.started == True:
            print(self.x, self.y, self.direction)



boat1 = Boat()
boat1.depart(0, 0, "SOUTH")

boat1.sail()

boat1.status()

boat1 = Boat()
boat1.depart(0, 0, "NORTH")
boat1.port()

boat1.status()

boat1.depart(1, 2, "EAST")
boat1.sail()
boat1.sail()
boat1.port()
boat1.sail()
boat1.status()