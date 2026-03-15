class Projectile:
    def __init__(self,target,position,speed,damage,damageType,health,diameter,detectionRange):
        self.target=target
        self.position=position
        self.speed=speed
        self.damage=damage
        self.damageType=damageType
        self.health=health
        self.lifetime=100
        self.diameter=diameter
        self.detectionRange=detectionRange
        self.assignedProjectiles = []

        def set_position(new_position):
            self.position = new_position
        
        def get_diameter(self):
            return self.diameter
        
        def set_health(new_health):
            self.health = new_health
        
        def cleanUp(self):
            if self.health <= 0 or self.lifetime <= 0:
                del self

class Cram(Projectile):
    def __init__(self,Projectile):
        self.position=Projectile.position
        self.speed=Projectile.speed
        self.damage=Projectile.damage
        self.damageType=Projectile.damageType
        self.health=Projectile.health
        self.lifetime=Projectile.lifetime
        self.diameter=Projectile.diameter
        self.detectionRange=Projectile.detectionRange

class Missile(Projectile):
    def __init__(self,Projectile,size,lifetime,isInterceptor,isFriendly):
        self.isInterceptor=isInterceptor
        self.isFriendly=isFriendly
        self.position=Projectile.position
        self.speed=Projectile.speed
        self.damage=Projectile.damage
        self.damageType=Projectile.damageType
        if isInterceptor:
            self.damage = -1
            self.damageType = "interceptor"

        self.health=Projectile.health
        self.lifetime=Projectile.lifetime
        self.detectionRange=Projectile.detectionRange

        self.size=size
        if self.size == "small":
            self.diameter = 0.25
        elif self.size == "medium":
            self.diameter = 0.5
        elif self.size == "large":
            self.diameter = 1.0
        elif self.size == "huge":
            self.diameter = 2.0



        def set_lifetime(new_lifetime):
            self.lifetime = new_lifetime
        
        def get_interceptor_damage(target):
            mySize = self.size
            targetDiameter = target.get_diameter()
            if mySize == "small" and target.__class__.__name__ == "Missile":
                if targetDiameter == .250:
                    return 350
                elif targetDiameter == 500:
                    return 700
                elif targetDiameter == 1.000:
                    return 1050
                elif targetDiameter == 2.000:
                    return 1400
            elif mySize == "medium" and target.__class__.__name__ == "Missile":
                if targetDiameter == 250:
                    return 2500
                elif targetDiameter == .500:
                    return 5000
                elif targetDiameter == 1.000:
                    return 7500
                elif targetDiameter == 2000:
                    return 10000
            if mySize == "small" and target.__class__.__name__ == "Cram":
                return target.get_diameter()*280
            elif mySize == "medium" and target.__class__.__name__ == "Cram":
                return target.get_diameter(target)*2000

class WeaponSystem:
    def __init__(self,projectile,isFriendly,reload_time,burst_time,burst_size,mode):
        self.projectile = projectile
        self.isFriendly = isFriendly
        self.reload_time = reload_time
        self.burst_time = burst_time
        self.burst_size = burst_size
        self.mode = mode #1 for defensive, 2 for offensive, 0 for both

class Ship:
    def __init__(self,weaponSystems,health,speed,acceleration,position,isFriendly):
        self.weaponSystems = weaponSystems
        self.health = health
        self.speed = speed
        self.acceleration = acceleration
        self.location = position
        self.isFriendly = isFriendly

class Engagement:
    time = 0
    friendlyDamageTaken = 0
    enemyDamageTaken = 0
    def __init__(self,ships,timeStep,timeLimit):
        self.ships = ships
        self.timeStep = timeStep
        self.timeLimit = timeLimit
        self.projectiles = []

    def simulate(self):
        while self.time < self.timeLimit:
            for ship in self.ships:
                for weapon in ship.weaponSystems:
                    #if the weapon is ready to fire, find a target and fire
            for ship in self.ships:
                #move the ship based on its speed and acceleration
            for projectile in self.projectiles:
                #move the projectile based on its speed and check for collisions with ships
            self.time += self.timeStep



