# ABSTRACTION-Automation-System

## Task
This project is a case study for UMaT's EL 162/234 (OOP) course. It models a
Building Automation System for UMaT's new auditorium.

## Requirements Covered
- An abstract class `BuildingSystem` with abstract methods `start()`, `stop()`, and `status()`.
- Child classes `AirConditioningSystem`, `LightingSystem`, and `SecuritySystem`, each implementing all three abstract methods.
- All system objects stored in a list, with polymorphic behaviour demonstrated by calling each method through the same loop.
- A new class `FireAlarmSystem` was added afterward without changing the existing processing loop, showing how the design supports extension.

