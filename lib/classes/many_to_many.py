class NationalPark:
    def __init__(self, name: str):
        if isinstance(name, str) and len(name) >= 3:
            self._name = name
        else:
            raise ValueError("Name must be a string with at least 3 characters.")
        self._trips = []          # renamed — no shadowing
        self._visitors = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        # Silent ignore — name cannot be changed after init
        if hasattr(self, "_name"):
            return
        self._name = value

    def trips(self):
        return self._trips

    def visitors(self):
        return self._visitors

    def add_trips(self, trip):
        if not isinstance(trip, Trip):
            raise TypeError("trip is not from Trip class")
        if trip not in self._trips:
            self._trips.append(trip)
        if trip.national_park is not self:
            trip._national_park = self        # bypass property (setter not defined)

    def add_visitors(self, visitor):
        if not isinstance(visitor, Visitor):
            raise TypeError("Value is not from Visitor class")
        if visitor not in self._visitors:
            self._visitors.append(visitor)

    def total_visits(self):
        return len(self._trips)

    def best_visitor(self):
        if not self._trips:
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
        # --- Validate types FIRST (before any mutation) ---
        if not isinstance(visitor, Visitor):
            raise TypeError("visitor is not from Visitor class")
        if not isinstance(national_park, NationalPark):
            raise TypeError("national_park is not from NationalPark class")
        if not (isinstance(start_date, str) and self._is_valid_date(start_date)):
            raise ValueError("Start date must be a string in the format 'Month Date' (e.g., 'January 20th').")
        if not (isinstance(end_date, str) and self._is_valid_date(end_date)):
            raise ValueError("End date must be a string in the format 'Month Date' (e.g., 'January 20th').")

        # --- Set own attributes ---
        self._visitor = visitor
        self._national_park = national_park
        self._start_date = start_date
        self._end_date = end_date

        # --- One-to-many: trip belongs to visitor and park ---
        if self not in visitor.trips():
            visitor.trips().append(self)
        if self not in national_park.trips():
            national_park.trips().append(self)

        # --- Many-to-many: visitor ↔ park (deduplicated) ---
        if visitor not in national_park.visitors():
            national_park.visitors().append(visitor)
        if national_park not in visitor.national_parks():
            visitor.national_parks().append(national_park)

        Trip.all.append(self)

    @staticmethod
    def _is_valid_date(date_str):
        if not isinstance(date_str, str):
            return False
        months = {"january", "february", "march", "april", "may", "june",
                  "july", "august", "september", "october", "november", "december"}
        parts = date_str.strip().lower().split()
        if len(parts) != 2:
            return False
        return parts[0] in months and parts[1].isalnum()

    @property
    def visitor(self):
        return self._visitor

    @property
    def national_park(self):
        return self._national_park

    @property
    def start_date(self):
        return self._start_date

    @start_date.setter
    def start_date(self, value):
        # Silent ignore on invalid input
        if self._is_valid_date(value):
            self._start_date = value

    @property
    def end_date(self):
        return self._end_date

    @end_date.setter
    def end_date(self, value):
        if self._is_valid_date(value):
            self._end_date = value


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
        # Silent ignore on invalid input
        if isinstance(value, str) and 1 <= len(value) <= 15:
            self._name = value

    def trips(self):
        return self._trips

    def national_parks(self):
        return self._national_parks

    def add_trips(self, trip):
        if not isinstance(trip, Trip):
            raise TypeError("trip is not from Trip class")
        if trip not in self._trips:
            self._trips.append(trip)

    def add_national_parks(self, national_park):
        if not isinstance(national_park, NationalPark):
            raise TypeError("Value is not from NationalPark class")
        if national_park not in self._national_parks:
            self._national_parks.append(national_park)

    def total_visits_at_park(self, park):
        if not isinstance(park, NationalPark):
            raise TypeError("park is not from NationalPark class")
        return sum(1 for trip in self._trips if trip.national_park is park)