with open("input.txt", "r") as fp:
    lines = fp.readlines()

between_relations: dict[str, list[str]] = {}
from_relations: dict[str, list[str]] = {}
equivalences: dict[str, list[str]] = {}
relations: dict[str, list[str]] = {}
locations: dict[str, tuple[int, int]] = {}
visiting: set[str] = set()

def parse_line(line: str):
    parts = line.split()
    point = parts[0]
    
    if "between" in line:    
        reference1 = parts[-3]
        reference2 = parts[-1]

        if not relations.get(reference1):
            relations[reference1] = []

        if not relations.get(reference2):
            relations[reference2] = []

        if not relations.get(point):
            relations[point] = []

        relations[point].append(f"between {reference1} {reference2}")
        between_key = f"{reference1}, {reference2}"
        alt_between_key = f"{reference2}, {reference1}"

        if between_key in between_relations:
            between_relations[between_key].append(point)
        elif alt_between_key in between_relations:
            between_relations[alt_between_key].append(point)
        else:
            between_relations[between_key] = [point]
    elif "from" in line:
        reference = parts[-1]
        distance = parts[-3]

        if not relations.get(reference):
            relations[reference] = []
            
        if not relations.get(point):
            relations[point] = []

        distance_x, distance_y = distance.split(",", 1)
        distance_x, distance_y = int(distance_x), int(distance_y)

        inverse_distance = f"{-distance_x},{-distance_y}"

        relations[point].append(f"from {reference} {distance}")
        relations[reference].append(f"from {point} {inverse_distance}")
        from_key = (point, distance_x ,distance_y) 
        if from_key in from_relations:
            from_relations[from_key].append(reference)
        else:
            from_relations[from_key] = [reference]
    else:
        diff = parts[-1]
        x, y = diff.split(",", 1)
        x, y = int(x), int(y)

        if not relations.get(point):
            relations[point] = []
        
        locations[point] = (x, y)

def identify_equivalents(point):
    relationships = relations[point]
    for relationship in relationships:
        parts = relationship.split()
        if "between" in relationship:
            ref1 = parts[1]
            ref2 = parts[2]

            between_key = f"{ref1}, {ref2}"
            identicals = between_relations.get(between_key)
            if not identicals:
                between_key = f"{ref2}, {ref1}"

            identicals = between_relations.get(between_key)
            if not identicals:
                continue

            for identical in identicals:
                if identical == point:
                    continue
                
                equivalents = equivalences.get(point)
                if not equivalents:
                    equivalences[point] = []
                equivalences[point].append(identical)

                equivalents = equivalences.get(identical)
                if not equivalents:
                    equivalences[identical] = []
                equivalences[identical].append(point)
        elif "from" in relationship:
            ref = parts[1]
            distance = parts[2]

            distance_x, distance_y = distance.split(",", 1)
            distance_x, distance_y = int(distance_x), int(distance_y)

            from_key = (point, distance_x, distance_y)
            identicals = from_relations.get(from_key)
            #if not identicals:
            #    inverse_distance = f"{-distance_x},{-distance_y}"
            #    from_key = f"{point}, {inverse_distance}"

            #identicals = from_relations.get(from_key)
            if not identicals:
                continue

            for identical in identicals:
                equivalents = equivalences.get(ref)
                if not equivalents:
                    equivalences[ref] = []
                equivalences[ref].append(identical)

                equivalents = equivalences.get(identical)
                if not equivalents:
                    equivalences[identical] = []
                equivalences[identical].append(ref)
    

def calculate_location(point):
    if locations.get(point) or point in visiting:
        return

    visiting.add(point)
    
    relationships = relations[point]
    for relationship in relationships:
        parts = relationship.split()
        can_calc_location = False
        if "between" in relationship:
            ref1 = parts[1]
            ref2 = parts[2]

            position1 = locations.get(ref1)
            if not position1:
                calculate_location(ref1)

            position2 = locations.get(ref2)
            if not position2:
                calculate_location(ref2)

            position1 = locations.get(ref1)
            position2 = locations.get(ref2)

            if position1 and position2:
                can_calc_location = True

            if not can_calc_location:
                continue
            
            x = (position1[0] + position2[0]) / 2
            y = (position1[1] + position2[1]) / 2
            locations[point] = (x, y)    
        elif "from" in relationship:
            ref = parts[1]
            distance = parts[2]
            
            position = locations.get(ref)
            if not position:
                calculate_location(ref)

            distance_x, distance_y = distance.split(",", 1)
            distance_x, distance_y = int(distance_x), int(distance_y)
            
            position = locations.get(ref)
            if not position:   
                continue

            locations[point] = (position[0] + distance_x, position[1] + distance_y)

    equivalents = equivalences.get(point)
    if equivalents:
        for identical in equivalents:
            if identical not in locations:
                calculate_location(identical)

            if identical in locations:
                locations[point] = locations[identical]
                break

    visiting.remove(point)
            
for line in lines:
    parse_line(line)

for point in relations:
    identify_equivalents(point)

calculate_location("X")

print("X:", locations.get("X"))

