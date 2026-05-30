from math import ceil                # zaokrouhlení na celé číslo
from abc import ABC, abstractmethod  # abstraktní třídy
from enum import Enum                # výčtové třídy

# I. bonusová třída: enum pro typy pozemků

class EstateType(Enum):
    # definice konstant
    LAND = 0.85
    BUILDING_SITE = 9.0
    FORREST = 0.35
    GARDEN = 2.0

    @property
    def cz_name(self):
        # pomocná metoda pro české názvy typů pozemků
        names = {
            EstateType.LAND: "Zemědělský pozemek",
            EstateType.BUILDING_SITE: "Stavební pozemek",
            EstateType.FORREST: "Les",
            EstateType.GARDEN: "Zahrada"
        }
        return names[self]

#=========================================================================================

# 1. třída: Locality = lokalita, kde se nemovitost nachází
# atributy: name (název katastru/obce) a locality_coefficient (tzv. místní koeficient, který se používá k výpočtu daně)

class Locality:
    def __init__(self, name, locality_coefficient):
        self.name = name
        self.locality_coefficient = locality_coefficient

#=========================================================================================

# 2. třída: Property = konkrétní nemovitost
# atribut: locality (lokalita, kde se pozemek nachází, bude to objekt třídy Locality)

class Property(ABC):  # definice třídy jako abstraktní
    def __init__(self, locality):
        self.locality = locality

    @abstractmethod  # nutí potomky implementovat tuto metodu
    def calculate_tax(self):
        pass

#=========================================================================================

# 3. třída: Estate = pozemek; je potomkem třídy Property
# atributy: locality, estate_type (typ pozemku), area (plocha pozemku v metrech čtverečních)
# metoda: calculate_tax() -> spočítá výši daně pro pozemek a vrátí hodnotu jak celé číslo (pro zaokrouhlení použij funkci ceil() z modulu math)
# vzorec pro daň: plocha pozemku * koeficient dle typu pozemku (atribut estate_type) * místní koeficient
# hodnoty a koeficienty atributu estate_type:
# - land (zemědělský pozemek) -> koeficient 0.85
# - building site (stavební pozemek) -> koeficient 9
# - forrest (les) -> koeficient 0.35
# - garden (zahrada) -> koeficient 2

class Estate(Property):
    def __init__(self, locality, estate_type, area):
        super().__init__(locality)
        
        # striktní ověření typu
        if not isinstance(estate_type, EstateType):
            raise TypeError("Parametr 'estate_type' musí být členem třídy EstateType!")
        
        self.estate_type = estate_type
        self.area = area

    def calculate_tax(self):
        type_coefficient = self.estate_type.value
        tax = self.area * type_coefficient * self.locality.locality_coefficient
        return ceil(tax)

    def __str__(self):
        text = (f"{self.estate_type.cz_name}, lokalita {self.locality.name} "
                f"(koeficient {self.locality.locality_coefficient}), "
                f"{self.area:_} m², daň {self.calculate_tax():_} Kč.")
        
        return text.replace("_", " ")

#_________________________________________________________________________________________

# příklad: lesní pozemek o ploše 500 metrů čtverečních v lokalitě s místním koeficientem 2
# daň: 500 * 0.35 * 2 = 350

# obec = Locality("_obec1", 2.0)
# priklad1 = Estate(obec, EstateType.FORREST, 500)
# print(priklad1)

#_________________________________________________________________________________________

# 4. třída: Residence = byt, dům či jiná stavba; je potomkem třídy Property
# atributy: locality, area (podlahová plocha bytu nebo domu) a commercial (pravdivostní hodnota, která určuje, zda se jedná o nemovitost používanou k podnikání)
# metoda: calculate_tax() -> spočítá výši daně pro byt a vrátí hodnotu jako číslo
# vzorec pro daň: podlahová plocha * koeficient lokality * 15
# if hodnota parametru commercial True => vynásobit celou daň číslem 2

class Residence(Property):
    def __init__(self, locality, area, commercial):
        super().__init__(locality)
        
        self.area = area
        self.commercial = commercial

    def calculate_tax(self):
        tax = self.area * self.locality.locality_coefficient * 15
        if self.commercial:
            tax *= 2
        return ceil(tax)

    def __str__(self):
        building_type = "Komerční objekt" if self.commercial else "Rezidenční dům/byt"
        text = (f"{building_type}, lokalita {self.locality.name} "
                f"(koeficient {self.locality.locality_coefficient}), "
                f"{self.area:_} m², daň {self.calculate_tax():_} Kč.")
        return text.replace("_", " ")

#_________________________________________________________________________________________

# příklad: byt (určený k bydlení) o ploše 60 metrů čtverečních v lokalitě s koeficientem 3
# daň: 60 * 3 * 15 = 2700
# pokud by stejný byt byl používán k podnikání, daň by byla 60 * 3 * 15 * 2 = 5400

# obec = Locality("_obec2", 3.0)
# priklad2 = Residence(obec, 60, False)
# print(priklad2)

#_________________________________________________________________________________________

# II. bonusová třída: TaxReport = daňové přiznání
# atributy: name (jméno osoby, která přiznání podává) a property_list, což je seznam nemovitostí, které jsou v přiznání uvedeny
# metody:
# - add_property(), která bude mít jako parametr objekt (nemovitost, která je součástí přiznání) a vloží ji do seznamu property_list
# - calculate_tax(), která vypočte daň ze všech nemovitostí v seznamu property_list

class TaxReport:
    def __init__(self, name):
        self.name = name
        self.property_list = []

    def add_property(self, spec_property):
        self.property_list.append(spec_property)

    def calculate_tax(self):
        total_tax = 0
        for prop in self.property_list:
            total_tax += prop.calculate_tax()
        return total_tax

#=========================================================================================
#=========================================================================================

# zkušební nemovitosti:
# - Zemědělský pozemek o ploše 900 metrů čtverečních v lokalitě Manětín s koeficientem 0.8.
#   Daň z této nemovitosti je 900 * 0.85 * 0.8 = 612.
# - Dům s podlahovou plochou 120 metrů čtverečních v lokalitě Manětín s koeficientem 0.8.
#   Daň z této nemovitosti je 120 * 0.8 * 15 = 1440.
# - Kancelář (tj. komerční nemovitost) s podlahovou plochou 90 metrů čtverečních v lokalitě Brno s koeficientem 3.
#   Daň z této nemovitosti je 90 * 3 * 15 * 2 = 8100.

manetin = Locality("Manětín", 0.8)
brno = Locality("Brno", 3.0)

pozemek = Estate(manetin, EstateType.LAND, 900)
dum = Residence(manetin, 120, False)
kancelar = Residence(brno, 90, True)

print(pozemek)
print(dum)
print(kancelar)
print("-" * 80)

priznani_komplexni = TaxReport("Hana Novotná")
priznani_komplexni.add_property(pozemek)
priznani_komplexni.add_property(dum)
priznani_komplexni.add_property(kancelar)

print(f"Celková daň z přiznání: {priznani_komplexni.calculate_tax():_} Kč.".replace("_", " "))