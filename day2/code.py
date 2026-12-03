command = "bvobbvbvbrrvvoorrrvbvvbvvgvvogbgvgobrooorbvobbvvrvvrorgorbvovvgorvbbvbrbvovvrorbgvvvbvoboggovogrgvovbvgovrrbgbrborovvbgbobbovvrbgggbvorvvvvbbooovrbbvovvvgvboovbvovvvbrbovrvrbvvgogobvobbbvovovobovgrbrrvbovogvrbggbrvgrbobgvoovvbovbvvvvobbooorbbrovrbgvvrvrorgovgbvvoroorbvrgoggrrgobvvvbogbvvorovvrroooorgovgrvvovbvbvborrvobvbvbgvovrorbrggvbgvvogovovrbrvbovbvvbbbvvggvobvbvgrbbbgvbgbgvgvvbrbgvvrvorvooobboggrvgoovvvobgvvbvrvvbbbobovbobbovbovvovvrogoovvobborrbborbrobbbbggrorrrgvbvooogvvvvovvvvgbobrrvbbbgbbgbgbovbvvvobvovorbooobrbvbbovvbbbovbrvrgvbovrobgbroovrrogrrbgrbobovbvogoogvvvogorvvvgovovbrbvbrvvrrrogbovooogbgvvovvvvbogorgvovvvogoobobvvogbroobvovobobbvvbobrbovgogovrrbrgvrbggbvbbovooobovrvvvbgbvovvoobbgbvgbororvobbrobgovobvbbvvvvvogbvvvorbvrggovvovbbgvrvbrbbbboorooobbbgrvobvbvbrbgvvgbrrvbovoovvrrobrvggbborvbvbvoobgvvvborbvvrvorogbovoroorobrvvoogovobogvoogvbvbvvbbvgogvgrorgovbobbgoobbobbgrvgoorvbgvbrrvovovgvbvrrrgbovoobvvbbgobbrogoorrrbovggvvrvrbbbbrrvbvoovbvrvrrvogvrvbrrvovbobrvbvvrvvrggvbvogovvbrbvbobvvobrbogorgobbovoboorbrvogobrooobo"

# part 1

values = {"r":1, "o":2, "y":3, "g":4, "b":5, "v":6}
previous_value = 1
total = 0

for symbol in command:
    if values[symbol] > previous_value:
        total += values[symbol] - previous_value
    else:
        total += 6 - previous_value + values[symbol]
    previous_value = values[symbol]

print(total)

# part 2

distance = (len(command)-5)*6 + 5*5
print(distance)
