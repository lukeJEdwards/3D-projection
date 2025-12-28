import math

from dataclasses import dataclass, field

@dataclass
class point2D:
    _x: float
    _y: float
    _values: list = field(init=False)

    def __post_init__(self):
        self._values = [self._x, self._y]

    @property
    def pos(self) -> tuple[float, float]:
        return (self._x, self._y)

    @property
    def x(self) -> float:
        return self._x
    
    @x.setter
    def x(self, value):
        self._x = value
        self._values[0] = value

    @property
    def y(self) -> float:
        return self._y
    
    @y.setter
    def y(self, value):
        self._y = value
        self._values[1] = value


    def __iter__(self):
        self.n = -1
        return self
    
    def __next__(self):
        self.n += 1
        if self.n == 2:
            self.n = 0
            raise StopIteration
        return self._values[self.n]

@dataclass
class point3D(point2D):
    _z: float

    def __post_init__(self):
        self._values = [self._x, self._y, self._z]

    @property
    def pos(self) -> tuple[float, float, float]:
        return (self._x, self._y, self._z)

    @property
    def z(self) -> float:
        return self._z
    
    @z.setter
    def z(self, value):
        self._z = value
        self._values[2] = value


    def __next__(self):
        self.n += 1
        if self.n == 3:
            self.n = 0
            raise StopIteration
        return self._values[self.n]


