'''Solution for day 7 of Advent of Code 2026.'''

from dataclasses import dataclass
from typing import Optional
import re
from solver import DaySolution


@dataclass
class Location:
    '''Class to represent a location in the input data.'''
    name: str
    known: bool
    coordinates: Optional[tuple[int, int]]
    from_location: Optional[list[str]]


PATERN = re.compile(
    r"^(?P<name>\w+)\s+is\s+(?:"
    r"at\s+(?P<at_x>-?\d+),(?P<at_y>-?\d+)|"
    r"(?P<off_x>[+-]?\d+),(?P<off_y>[+-]?\d+)\s+from\s+(?P<from_target>\w+)|"
    r"between\s+(?P<btw_1>\w+)\s+and\s+(?P<btw_2>\w+)"
    r")$"
)


class Solution(DaySolution):
    '''Solution for day 7 of Advent of Code 2026.'''
    def __init__(self, example: bool = False) -> None:
        '''Initialize the solution with the input data.'''
        super().__init__(example=example)
        self.data = self.parse_data()

    def part1(self) -> str:
        '''Solve part 1 of day 7.'''
        coords = self.get_location_coords("SHOVEL")
        return coords

    def part2(self) -> str:
        '''Solve part 2 of day 7.'''
        coords = self.get_location_coords("X")
        return coords

    def parse_data(self) -> list[Location]:
        '''Parse the input data into a list of Location objects.'''
        data = self.read_input_as_str_list()
        locations = []
        for line in data:
            match = PATERN.match(line)
            if not match:
                raise ValueError(f"Neznámý formát řádku: {line}")
            groups = match.groupdict()
            name = groups["name"]
            known = False

            if groups["at_x"] is not None:
                known = True
                source = None
                coords = (int(groups["at_x"]), int(groups["at_y"]))
            elif groups["from_target"] is not None:
                source = [groups["from_target"]]
                coords = (int(groups["off_x"]), int(groups["off_y"]))
            else:
                source = [groups["btw_1"], groups["btw_2"]]
                coords = None
            location = Location(
                name=name,
                known=known,
                coordinates=coords,
                from_location=source
            )
            locations.append(location)
        return locations

    def get_location_coords(self, name: str) -> tuple[int, int]:
        '''Get the coordinates of a location by name.'''
        location = next((loc for loc in self.data if loc.name == name), None)
        print(location, name)
        if location is None:
            locations = set()
            for loc in self.data:
                if loc.from_location:
                    for source in loc.from_location:
                        if source not in locations:
                            locations.add(source)
            
            print(f"{locations}")
        if location.known:
            return location.coordinates
        elif len(location.from_location) == 1:
            source_cords = self.get_location_coords(location.from_location[0])
            x = source_cords[0] + location.coordinates[0]
            y = source_cords[1] + location.coordinates[1]
            self.data[self.data.index(location)].coordinates = (
                x,
                y
            )
            return (x, y)
        elif len(location.from_location) == 2:
            source1_cords = self.get_location_coords(location.from_location[0])
            source2_cords = self.get_location_coords(location.from_location[1])
            x = (source1_cords[0] + source2_cords[0]) // 2
            y = (source1_cords[1] + source2_cords[1]) // 2
            self.data[self.data.index(location)].coordinates = (x, y)
            return (x, y)
        else:
            print(location)
            raise ValueError(
                f"Coordinates for location {name} can not be determined."
            )
