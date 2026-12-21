class NationalPark:
    national_parks = []

    def __init__(self, name : str):
        if isinstance(name, str) and len(name) >= 3:
            self._name = name
            NationalPark.national_parks.append(self)
        else:
            raise ValueError("Name must be a string with at least 3 characters.")
        self.trips = []
        self.visitors = []

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if hasattr(self, '_name'):
            raise AttributeError("cannot change the name of the national_park")
        self._name = value
            
    def add_trips(self, trip):
        if isinstance(trip, Trip):
            if trip in self.trips:
                if trip.national_park is not None and trip.national_park is not self:
                    self.trips.remove(trip)

            if trip not in self.trips:
                self.trips.append(trip)
            if trip.national_park is not self and trip.national_park is None:
                trip.national_park = self
        else:
            raise TypeError("trip is not from Trip class")


    def trips(self):
        return self.trips

    def visitors(self):
        pass
    
    def total_visits(self):
        pass
    
    def best_visitor(self):
        pass


class Trip:
    all=[]
    
    def __init__(self, visitor, national_park, start_date: str, end_date: str):
        if isinstance (visitor, Visitor):
            self.visitor = visitor
        else:
            raise TypeError ("visitor is not from Visitor class")
        if isinstance (national_park, NationalPark):
            self.national_park = national_park
        else:
            raise TypeError ("national_park is not from NationalPark class") 
        if isinstance(start_date, str) and len(start_date) >= 7 and self.date_validation_format_checker():
            self.start_date = start_date
        else:
            raise ValueError("Start date must be a string in the format 'Month Date' (e.g., 'January 20th').")
        if isinstance(end_date, str) and len(end_date) >= 7 and self.date_validation_format_checker():
            self.end_date = end_date
        else:
            raise ValueError("End date must be a string in the format 'Month Date' (e.g., 'January 20th').")

    def date_validation_format_checker(self):
        stripped_start_date = self.start_date.strip().lower()
        stripped_end_date = self.end_date.strip().lower()
        months = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
        if stripped_start_date.split()[0] in months and stripped_end_date.split()[0] in months:
            if len(stripped_start_date.split()) == 2 and len(stripped_end_date.split()) == 2:
                if stripped_start_date.split()[1].isalnum() and stripped_end_date.split()[1].isalnum():
                    return True
                else:
                    return False
            else:
                return False
        else:
            return False   

    

class Visitor:

    def __init__(self, name):
        if isinstance(name, str) and 1 <= len(name) <= 15:
            self._name = name
        else:
            raise ValueError("Name must be a string between 1 and 15 characters long.")
        
        self.parks = []

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if isinstance(value, str) and  1 <= len(value) <= 15:
            self._name = value
        else:
            raise ValueError("Name must be a string between 1 and 15 characters long.")

    def add_national_parks(self, national_park):
        if isinstance(national_park, NationalPark):
            if national_park in self.parks:
                if not self in park.visitors and 
                if 
        else:
            raise TypeError ("Value is not from NationalPark class")

    def trips(self):
        pass
    
    def national_parks(self):
        pass
    
    def total_visits_at_park(self, park):
        pass