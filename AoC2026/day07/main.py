'''Solution for day 7 of Advent of Code 2026.'''

from dataclasses import dataclass
from fractions import Fraction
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

    def part1(self) -> tuple[int, int]:
        '''Solve part 1 of day 7.'''
        coords = self.get_location_coords("SHOVEL")
        return coords

    def part2(self) -> tuple[int, int]:
        '''Solve part 2 of day 7.'''
        coords = self.get_location_coords_2("X")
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
        if location is None:
            return self.get_location_coords_2(name)
        if location.known:
            if location.coordinates is None:
                raise ValueError(f"Known location {name} has no coordinates.")
            return location.coordinates
        if location.from_location is None:
            raise ValueError(
                f"Coordinates for location {name} can not be determined."
            )
        if len(location.from_location) == 1:
            if location.coordinates is None:
                raise ValueError(f"Offset for location {name} is missing.")
            source_coords = self.get_location_coords(location.from_location[0])
            return (
                source_coords[0] + location.coordinates[0],
                source_coords[1] + location.coordinates[1]
            )
        if len(location.from_location) == 2:
            source1_coords = self.get_location_coords(location.from_location[0])
            source2_coords = self.get_location_coords(location.from_location[1])
            return (
                (source1_coords[0] + source2_coords[0]) // 2,
                (source1_coords[1] + source2_coords[1]) // 2
            )
        raise ValueError(
            f"Coordinates for location {name} can not be determined."
        )

    def get_location_coords_2(self, name: str) -> tuple[int, int]:
        '''Solve the location equations for a uniquely determined coordinate.'''
        neighbors: dict[str, set[str]] = {}
        for location in self.data:
            related = [location.name, *(location.from_location or [])]
            for related_name in related:
                neighbors.setdefault(related_name, set()).update(related)

        component: set[str] = set()
        pending = [name]
        while pending:
            current = pending.pop()
            if current in component:
                continue
            component.add(current)
            pending.extend(neighbors.get(current, set()) - component)

        names = sorted(component)
        indexes = {location_name: index for index, location_name in enumerate(names)}
        equations: list[
            tuple[dict[int, Fraction], list[Fraction]]
        ] = []
        for location in self.data:
            if location.name not in component:
                continue
            sources = location.from_location
            if location.known:
                if location.coordinates is None:
                    raise ValueError(
                        f"Known location {location.name} has no coordinates."
                    )
                terms = [(location.name, 1)]
                right_hand_side = location.coordinates
            elif sources is not None and len(sources) == 1:
                if location.coordinates is None:
                    raise ValueError(f"Offset for {location.name} is missing.")
                terms = [(location.name, 1), (sources[0], -1)]
                right_hand_side = location.coordinates
            elif sources is not None and len(sources) == 2:
                terms = [
                    (location.name, 2),
                    (sources[0], -1),
                    (sources[1], -1)
                ]
                right_hand_side = (0, 0)
            else:
                raise ValueError(
                    f"Coordinates for location {location.name} can not be determined."
                )

            coefficients: dict[int, Fraction] = {}
            for location_name, coefficient in terms:
                column = indexes[location_name]
                coefficients[column] = (
                    coefficients.get(column, Fraction(0))
                    + Fraction(coefficient)
                )
            coefficients = {
                column: coefficient
                for column, coefficient in coefficients.items()
                if coefficient
            }
            equations.append((
                coefficients,
                [Fraction(value) for value in right_hand_side]
            ))

        pivot_columns: list[int] = []
        pivot_row = 0
        for column in range(len(names)):
            found = next(
                (
                    row
                    for row in range(pivot_row, len(equations))
                    if equations[row][0].get(column, Fraction(0))
                ),
                None
            )
            if found is None:
                continue
            equations[pivot_row], equations[found] = (
                equations[found],
                equations[pivot_row]
            )
            coefficients, right_hand_side = equations[pivot_row]
            factor = coefficients[column]
            equations[pivot_row] = (
                {
                    pivot_column: coefficient / factor
                    for pivot_column, coefficient in coefficients.items()
                },
                [value / factor for value in right_hand_side]
            )
            coefficients, right_hand_side = equations[pivot_row]

            for row in range(len(equations)):
                if row == pivot_row:
                    continue
                other_coefficients, other_right_hand_side = equations[row]
                multiple = other_coefficients.get(column, Fraction(0))
                if not multiple:
                    continue
                updated_coefficients = other_coefficients.copy()
                for pivot_column, coefficient in coefficients.items():
                    value = (
                        updated_coefficients.get(pivot_column, Fraction(0))
                        - multiple * coefficient
                    )
                    if value:
                        updated_coefficients[pivot_column] = value
                    else:
                        updated_coefficients.pop(pivot_column, None)
                equations[row] = (
                    updated_coefficients,
                    [
                        other_right_hand_side[index]
                        - multiple * right_hand_side[index]
                        for index in range(2)
                    ]
                )

            pivot_columns.append(column)
            pivot_row += 1
            if pivot_row == len(equations):
                break

        if any(
            not coefficients and any(right_hand_side)
            for coefficients, right_hand_side in equations
        ):
            raise ValueError("Location instructions are inconsistent.")

        target_column = indexes[name]
        if target_column not in pivot_columns:
            raise ValueError(f"Coordinates for location {name} are underdetermined.")
        target_coefficients, coordinates = equations[
            pivot_columns.index(target_column)
        ]
        pivot_set = set(pivot_columns)
        if any(column not in pivot_set for column in target_coefficients):
            raise ValueError(f"Coordinates for location {name} are underdetermined.")
        if any(coordinate.denominator != 1 for coordinate in coordinates):
            raise ValueError(
                f"Coordinates for location {name} are not whole numbers."
            )
        return int(coordinates[0]), int(coordinates[1])
