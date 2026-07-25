from abc import ABC, abstractmethod


class BuildingSystem(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

    @abstractmethod
    def status(self):
        pass


class AirConditioningSystem(BuildingSystem):
    def start(self):
        print(self.name + " is now cooling the auditorium.")

    def stop(self):
        print(self.name + " has stopped cooling.")

    def status(self):
        print(self.name + " status: running temperature control.")


class LightingSystem(BuildingSystem):
    def start(self):
        print(self.name + " lights are now on.")

    def stop(self):
        print(self.name + " lights are now off.")

    def status(self):
        print(self.name + " status: lights are being monitored.")


class SecuritySystem(BuildingSystem):
    def start(self):
        print(self.name + " is now armed and monitoring the building.")

    def stop(self):
        print(self.name + " has been disarmed.")

    def status(self):
        print(self.name + " status: cameras and sensors active.")


# new class added later, processing loop below did not need to change
class FireAlarmSystem(BuildingSystem):
    def start(self):
        print(self.name + " is now monitoring for smoke and heat.")

    def stop(self):
        print(self.name + " has been switched off.")

    def status(self):
        print(self.name + " status: sensors checked, no alarm triggered.")


systems = [
    AirConditioningSystem("AC Unit 1"),
    LightingSystem("Auditorium Lights"),
    SecuritySystem("Main Security"),
    FireAlarmSystem("Fire Alarm 1"),
]

for system in systems:
    system.start()
    system.status()
    system.stop()
    print()