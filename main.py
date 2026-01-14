class Patient:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Doctor:
    def __init__(self, name, specialty):
        self.name = name
        self.specialty = specialty

class Appointment:
    def __init__(self, date, patient, doctor):
        self.date = date
        self.patient = patient
        self.doctor = doctor

    def show_appointment(self):
        return (f"Sana: {self.date}"
                f"Bemor: {self.patient}"
                f"Doktor: {self.doctor}")

bemor = Patient("anna demenchuk", 23)
bemor2 = Patient("dima demenchuk", 19)

doctor1 = Doctor("vladimir", "kardiolog")
doctor2 = Doctor("dmitriy", "stomatolog")

uchrashuv = Appointment("23.5.2026", "anna demenchuk", "vladimir")
print(uchrashuv. __dict__)