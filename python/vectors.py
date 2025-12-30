import math
from typing import Iterable, Self

class vec2:
    def __init__(self, x, y):
        self.pos = [x, y]

    @property
    def x(self) -> float:
        return self.pos[0]
    
    @x.setter
    def x(self, value) -> None:
        if self.pos[0] == value:
            return
        self.pos[0] = value

    @property
    def y(self) -> float:
        return self.pos[1]
    
    @y.setter
    def y(self, value) -> None:
        if self.pos[1] == value:
            return
        self.pos[1] = value

    def __str__(self):
        return self.pos.__str__()

    def __iter__(self):
        self.n = -1
        return self
    
    def __next__(self):
        self.n += 1
        if self.n == len(self.pos):
            self.n = 0
            raise StopIteration
        return self.pos[self.n]
    
    def translate(self, delta: Iterable[float]) -> Self:
        return self.__class__(*[a + b for a, b in zip(self.pos, delta)])

class vec3(vec2):
    def __init__(self, x, y, z):
        self.pos = [x, y, z]

    @property
    def z(self) -> float:
        return self.pos[2]
    
    @z.setter
    def z(self, value) -> None:
        if self.pos[2] == value:
            return
        self.pos[2] = value

    def rotateXZ(self, angle: float) -> vec3:
        x, y, z = self.pos
        c = math.cos(angle)
        s = math.sin(angle)

        return vec3(
            x*c-z*s,
            y,
            x*s+z*c
        )
