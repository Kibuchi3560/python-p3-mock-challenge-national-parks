class NationalPark:
    def __init__(self, name: str):
        if isinstance(name, str) and len(name) >= 3:
            self._name = name
        else:
            raise ValueError("Name must be a string with at least 3 characters.")
        self._trips = []          # renamed — no longer shadows the property
        self._visitors = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if hasattr(self, "_name"):
            raise AttributeError("cannot change the name of the national_park")
        self._name = value

    @property
    def trips(self):
        return self._trips

    @property
    def visitors(self):
        return self._visitors

    def add_trips(self, trip):
        if not isinstance(trip, Trip):
            raise TypeError("trip is not from Trip class")
        # Trip -> Park is ONE-TO-MANY: reassigning a trip detaches it from the old park
        if trip.national_park is not None and trip.national_park is not self:
            if trip in trip.national_park.trips:
                trip.national_park.trips.remove(trip)
        if trip not in self._trips:
            self._trips.append(trip)
        if trip.national_park is not self:
            trip.national_park = self

    def add_visitors(self, visitor):
        if not isinstance(visitor, Visitor):
            raise TypeError("Value is not from Visitor class")
        # Visitor <-> Park is MANY-TO-MANY: no detach, just add on both sides
        if self not in visitor.national_parks:
            visitor.national_parks.append(self)
        if visitor not in self._visitors:
            self._visitors.append(visitor)

    def total_visits(self):
        return len(self._visitors)

    def best_visitor(self):
        if not self._visitors:
            return None
        counts = {}
        for trip in self._trips:
            if trip.visitor is not None:
                counts[trip.visitor] = counts.get(trip.visitor, 0) + 1
        if not counts:
            return None
        return max(counts, key=counts.get)


class Trip:
    all = []

    def __init__(self, visitor, national_park, start_date: str, end_date: str):
        # validate types first — before any mutation
        if not isinstance(visitor, Visitor):
            raise TypeError("visitor is not from Visitor class")
        if not isinstance(national_park, NationalPark):
            raise TypeError("national_park is not from NationalPark class")
        if not (isinstance(start_date, str) and self._valid_date(start_date)):
            raise ValueError("Start date must be a string in the format 'Month Date' (e.g., 'January 20th').")
        if not (isinstance(end_date, str) and self._valid_date(end_date)):
            raise ValueError("End date must be a string in the format 'Month Date' (e.g., 'January 20th').")

        # set own attributes
        self.visitor = visitor
        self.national_park = national_park
        self.start_date = start_date
        self.end_date = end_date

        # register on both sides (both are one-to-many: visitor -> many trips, park -> many trips)
        if self not in visitor.trips:
            visitor.trips.append(self)
        if self not in national_park.trips:
            national_park.trips.append(self)

        Trip.all.append(self)

    @staticmethod
    def _valid_date(date_str):
        months = {"january", "february", "march", "april", "may", "june",
                  "july", "august", "september", "october", "november", "december"}
        parts = date_str.strip().lower().split()
        if len(parts) != 2:
            return False
        return parts[0] in months and parts[1].isalnum()


class Visitor:
    def __init__(self, name):
        if isinstance(name, str) and 1 <= len(name) <= 15:
            self._name = name
        else:
            raise ValueError("Name must be a string between 1 and 15 characters long.")
        self._trips = []
        self._national_parks = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if isinstance(value, str) and 1 <= len(value) <= 15:
            self._name = value
        else:
            raise ValueError("Name must be a string between 1 and 15 characters long.")

    @property
    def trips(self):
        return self._trips

    @property
    def national_parks(self):
        return self._national_parks

    def add_trips(self, trip):
        if not isinstance(trip, Trip):
            raise TypeError("trip is not from Trip class")
        # Trip -> Visitor is ONE-TO-MANY: reassign = detach old, attach new
        if trip.visitor is not None and trip.visitor is not self:
            if trip in trip.visitor.trips:
                trip.visitor.trips.remove(trip)
        if trip not in self._trips:
            self._trips.append(trip)
        if trip.visitor is not self:
            trip.visitor = self

    def add_national_parks(self, national_park):
        if not isinstance(national_park, NationalPark):
            raise TypeError("Value is not from NationalPark class")
        if self not in national_park.visitors:
            national_park.visitors.append(self)
        if national_park not in self._national_parks:
            self._national_parks.append(national_park)

    def total_visits_at_park(self, park):
        if not isinstance(park, NationalPark):
            raise TypeError("park is not from NationalPark class")
        return sum(1 for trip in self._trips if trip.national_park is park)