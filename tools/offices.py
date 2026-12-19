"""Regional mailing addresses and public contact links for ludver.com."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Office:
    code: str
    country: str
    city: str
    street: str
    region: str
    postal_code: str
    email: str
    district: str = ''

    @property
    def anchor(self):
        return 'office-' + self.code.lower()

    @property
    def mailing_lines(self):
        locality = f'{self.city}, {self.region} {self.postal_code}'
        if self.district:
            return (self.street, f'{self.district}, {self.city} City',
                    f'{self.region} {self.postal_code}', self.country)
        return (self.street, locality, self.country)


OFFICES = (
    Office('US', 'USA', 'San Francisco', '301 Mission St.', 'CA', '94105', 'USA@ludver.com'),
    Office('CA', 'Canada', 'Surrey', '12179 86 Ave.', 'BC', 'V3W 3H8', 'Canada@ludver.com'),
    Office('CN', 'China', 'Linyi', 'Warehouse 2, Expressway Industrial Park',
           'Shandong Province', '276000', 'China@ludver.com', 'Lanshan District'),
)
