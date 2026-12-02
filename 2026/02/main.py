"""Advent of Code 2026 - Day 2"""

from itertools import cycle

# pylint: disable-next=C0301
instructions = list("rgoogrovyrvrrgyorvrrgroryorvyvrrovyroggoogogoygrovyyogyoovogrvrorogyrogggygooyvvvgygvvygoogoorvoroyovorryorrryryvyygrvrvgrrgoyrgooyovvgggvyrrgoyrrgyvvryrgvyovryogrryrrovyrvoyroovrvgorygyyrgggooggyrryyyygovvoyoyrroryvoorygvgvrryyggrrrvggoovrovyyvgrrygvvygoyyygooyyrroyoyoogggyggyvryvyoggyryvrgoygrogyovvrryyrogrgyvyvoggyryyggyyyryvrgoyvyoygryygorgogygooyrrvggryyyvrrryogvyrgvyggyvyorggoygorrovyyryyyyrogryygvyyvggyvygyogyryoyvggrryorovyyvroyygvgvgryrygggyyyyvggogvgovrovoggvrgyogyvorvroroorrrrrrvryyyyoyvgrgoooggggogryyygrororyvygoorvvyoygyygoyvyygryryvvoooyorrgyovroyorygrrrgrooyooryvyyoogovyyvgrgyyryoroyrgryggvrvyygvggroggyyyrgyovooogyoogvgrroroogyvyryrrgrvoggoryygvvrooorvgyryyvrrrorvgvrygyoogvygyoooryoooyrogoyyovgvrryrgrgyggoygryyoyrggrvgrvyyyggvvrgrvvorvyoyrrooyooooyyoygryrrrgogoggorroovyggyvyygggyggoygovyyyogryyoyvrgyygyoooryyorygrvyvgyyoygyyyyyyovygoyrvygyyvvvvrgyorgyrvrgyryyyoovogggovvyvorrgrogrgorgvgyvygvgggogyrgrrvvyyrvgorgyvorgyryggvgoyvooygrvyrrvrrrvyvyovvyyvoyygyrryrororgrgorvyryoyryryrgyyrgyyyyryovygrrogyovrygyovggygrrvryrovyygrgvyrvgyrorrggvrgovyyoyvogryvg")

# Part A
waypoints = cycle("roygbv")
distance_travelled, location = 0, next(waypoints)
for instruction in instructions:
    if location == instruction:
        location = next(waypoints)
        distance_travelled += 1
    while location != instruction:
        location = next(waypoints)
        distance_travelled += 1
print(f"Solution to part A: {distance_travelled}")  # solution to part A: 3969

# Part B
distance_travelled, location = 0, "r"
def compute_cost(candidate_instruction):
    """Compute the cost of moving from the current location to the candidate instruction."""
    cost = ("roygbv".index(candidate_instruction) - "roygbv".index(location)) % 6
    return cost if cost > 0 else 6
while instructions:
    most_expensive_instruction = max(instructions, key=compute_cost)
    instructions.remove(most_expensive_instruction)
    distance_travelled += compute_cost(most_expensive_instruction)
    location = most_expensive_instruction
print(f"Solution to part B: {distance_travelled}")  # solution to part B: 6463
