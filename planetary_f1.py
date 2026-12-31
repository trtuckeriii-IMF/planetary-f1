"""2025 F1 gravity-only lap calculator. Run this file with Python 3.8+."""

import csv
import math
from io import StringIO

# Surface gravity in meters per second squared.
EARTH_GRAVITY = 9.81
GRAVITY = {"Mercury": 3.70, "Venus": 8.87, "Mars": 3.71, "Moon": 1.62}

DRIVERS = {
    "ALB": "Alex Albon", "ALO": "Fernando Alonso", "ANT": "Kimi Antonelli",
    "BEA": "Oliver Bearman", "BOR": "Gabriel Bortoleto", "COL": "Franco Colapinto",
    "DOO": "Jack Doohan", "GAS": "Pierre Gasly", "HAD": "Isack Hadjar",
    "HAM": "Lewis Hamilton", "HUL": "Nico Hülkenberg", "LAW": "Liam Lawson",
    "LEC": "Charles Leclerc", "NOR": "Lando Norris", "OCO": "Esteban Ocon",
    "PIA": "Oscar Piastri", "RUS": "George Russell", "SAI": "Carlos Sainz",
    "STR": "Lance Stroll", "TSU": "Yuki Tsunoda", "VER": "Max Verstappen",
}

TRACKS = {
    "Australia": "Albert Park", "China": "Shanghai", "Japan": "Suzuka",
    "Bahrain": "Sakhir", "Saudi Arabia": "Jeddah", "Miami": "Miami",
    "Emilia Romagna": "Imola", "Monaco": "Monte Carlo", "Spain": "Barcelona",
    "Canada": "Gilles Villeneuve", "Austria": "Red Bull Ring",
    "Great Britain": "Silverstone", "Belgium": "Spa-Francorchamps",
    "Hungary": "Hungaroring", "Netherlands": "Zandvoort", "Italy": "Monza",
    "Azerbaijan": "Baku", "Singapore": "Marina Bay", "United States": "COTA",
    "Mexico City": "Hermanos Rodríguez", "São Paulo": "Interlagos",
    "Las Vegas": "Las Vegas Strip", "Qatar": "Lusail", "Abu Dhabi": "Yas Marina",
}


def planetary_time(earth_seconds, planet):
    """Assume the entire lap is grip-limited and only gravity changes."""
    return earth_seconds * math.sqrt(EARTH_GRAVITY / GRAVITY[planet])


def lap_clock(seconds):
    minutes, ms = divmod(round(seconds * 1000), 60000)
    return f"{minutes}:{ms // 1000:02d}.{ms % 1000:03d}"


def load_laps():
    # Index the data by team, driver and track. Keep races in calendar order.
    teams = {}
    for row in csv.DictReader(StringIO(LAP_DATA)):
        drivers = teams.setdefault(row["Team"], {})
        tracks = drivers.setdefault(row["Driver"], {})
        tracks[row["Grand Prix"]] = row
    return teams


def choose(title, options, back="Back", label=str):
    options = list(options)
    print(f"\n{title}")
    for number, item in enumerate(options, 1):
        print(f"{number:2}. {label(item)}")
    print(f" 0. {back}")
    while True:
        answer = input("Enter a number: ").strip()
        if answer == "0":
            return None
        if answer.isdecimal() and len(answer) <= 2 and 1 <= int(answer) <= len(options):
            return options[int(answer) - 1]
        print(f"Please enter a number from 0 to {len(options)}.")


def show_result(planet, row):
    earth = float(row["Lap_Time"])
    estimate = planetary_time(earth, planet)
    race = row["Grand Prix"]
    print("\n" + "=" * 46)
    print(f"{DRIVERS[row['Driver']]} | {row['Team']} | 2025")
    print(f"{TRACKS[race]} ({race}) | Race lap {row['Lap']}")
    print(f"Earth          {lap_clock(earth)}  ({earth:.3f} s)")
    print(f"{planet:<14} {lap_clock(estimate)}  ({estimate:.3f} s)")
    print(f"Difference     {estimate - earth:+.3f} s")
    print(f"Gravity only: {earth:.3f} × √(9.81 / {GRAVITY[planet]:.2f})")
    print("=" * 46)


def main():
    teams = load_laps()
    print("2025 F1  |  Planetary lap calculator")
    print("Gravity-only estimates based on fastest recorded race laps.")
    print("Only races with a lap for the selected driver and team appear.")
    while choose("Main menu", ["Calculate a lap time"], "Exit"):
        if run_calculator(teams) == "Exit":
            break


def run_calculator(teams):
    while True:
        planet = choose("Select a planet or the Moon", GRAVITY, "Main menu")
        if planet is None:
            return
        while True:
            team = choose(f"{planet}  /  Select a team", sorted(teams))
            if team is None:
                break
            while True:
                driver = choose(f"{team}  /  Select a driver", sorted(teams[team]),
                                label=lambda code: f"{DRIVERS[code]} ({code})")
                if driver is None:
                    break
                races = teams[team][driver]
                while True:
                    race = choose(f"{DRIVERS[driver]}  /  Select a track", races,
                                  label=lambda gp: f"{TRACKS[gp]} ({gp})")
                    if race is None:
                        break
                    show_result(planet, races[race])
                    action = choose("Next", ["Try another track", "Main menu"], "Exit")
                    if action != "Try another track":
                        return action or "Exit"


# Compact copy of the 2025 fastest-laps CSV so no external files are required.
LAP_DATA = """Team,Driver,Grand Prix,Lap,Lap_Time
McLaren,NOR,Australia,43,82.167
Red Bull,LAW,Australia,43,82.970
Red Bull,VER,Australia,43,83.081
McLaren,PIA,Australia,43,83.242
Sauber,BOR,Australia,43,84.192
Racing Bulls,TSU,Australia,43,84.194
Ferrari,HAM,Australia,43,84.218
Williams,ALB,Australia,43,84.597
Mercedes,ANT,Australia,43,84.901
Alpine,GAS,Australia,43,85.020
Mercedes,RUS,Australia,43,85.065
Sauber,HUL,Australia,43,85.243
Ferrari,LEC,Australia,43,85.271
Aston Martin,STR,Australia,43,85.538
Haas,OCO,Australia,42,86.764
Haas,BEA,Australia,42,87.603
Aston Martin,ALO,Australia,32,88.819
Ferrari,HAM,China,41,95.069
McLaren,NOR,China,53,95.454
Red Bull,VER,China,56,95.488
McLaren,PIA,China,53,95.520
Haas,OCO,China,56,95.740
Mercedes,RUS,China,55,95.816
Racing Bulls,HAD,China,35,95.868
Racing Bulls,TSU,China,49,95.871
Sauber,BOR,China,28,95.874
Red Bull,LAW,China,32,95.985
Aston Martin,STR,China,39,96.044
Mercedes,ANT,China,56,96.046
Ferrari,LEC,China,49,96.157
Williams,ALB,China,52,96.254
Haas,BEA,China,52,96.363
Alpine,DOO,China,52,96.424
Alpine,GAS,China,49,96.425
Williams,SAI,China,50,96.779
Sauber,HUL,China,35,97.275
Aston Martin,ALO,China,3,99.256
Mercedes,ANT,Japan,50,90.965
McLaren,PIA,Japan,53,91.039
Red Bull,VER,Japan,52,91.041
Williams,SAI,Japan,36,91.106
McLaren,NOR,Japan,51,91.116
Williams,ALB,Japan,52,91.125
Racing Bulls,HAD,Japan,52,91.317
Mercedes,RUS,Japan,51,91.357
Ferrari,HAM,Japan,51,91.406
Ferrari,LEC,Japan,47,91.469
Aston Martin,ALO,Japan,51,91.770
Alpine,GAS,Japan,52,91.820
Red Bull,TSU,Japan,51,91.871
Haas,OCO,Japan,48,91.967
Haas,BEA,Japan,49,92.006
Sauber,BOR,Japan,45,92.034
Racing Bulls,LAW,Japan,39,92.043
Aston Martin,STR,Japan,52,92.052
Sauber,HUL,Japan,31,92.572
Alpine,DOO,Japan,47,92.685
McLaren,PIA,Bahrain,36,95.140
Mercedes,RUS,Bahrain,36,95.518
McLaren,NOR,Bahrain,38,95.728
Ferrari,LEC,Bahrain,36,96.132
Red Bull,VER,Bahrain,29,96.167
Ferrari,HAM,Bahrain,37,96.235
Alpine,GAS,Bahrain,39,96.531
Alpine,DOO,Bahrain,31,96.682
Mercedes,ANT,Bahrain,29,96.690
Racing Bulls,HAD,Bahrain,30,96.952
Williams,SAI,Bahrain,16,96.954
Haas,OCO,Bahrain,30,97.098
Williams,ALB,Bahrain,47,97.141
Red Bull,TSU,Bahrain,45,97.225
Haas,BEA,Bahrain,40,97.303
Sauber,HUL,Bahrain,30,97.338
Racing Bulls,LAW,Bahrain,44,97.380
Aston Martin,ALO,Bahrain,38,97.906
Sauber,BOR,Bahrain,38,98.006
Aston Martin,STR,Bahrain,38,98.064
McLaren,NOR,Saudi Arabia,41,91.778
Ferrari,LEC,Saudi Arabia,49,92.192
McLaren,PIA,Saudi Arabia,50,92.228
Red Bull,VER,Saudi Arabia,49,92.280
Mercedes,ANT,Saudi Arabia,50,92.396
Williams,SAI,Saudi Arabia,50,92.466
Ferrari,HAM,Saudi Arabia,43,92.600
Aston Martin,STR,Saudi Arabia,44,92.745
Mercedes,RUS,Saudi Arabia,32,92.893
Racing Bulls,LAW,Saudi Arabia,43,92.998
Aston Martin,ALO,Saudi Arabia,49,93.009
Alpine,DOO,Saudi Arabia,48,93.150
Haas,BEA,Saudi Arabia,50,93.238
Racing Bulls,HAD,Saudi Arabia,39,93.257
Sauber,HUL,Saudi Arabia,39,93.446
Williams,ALB,Saudi Arabia,47,93.477
Haas,OCO,Saudi Arabia,47,94.309
Sauber,BOR,Saudi Arabia,39,94.447
Red Bull,TSU,Saudi Arabia,1,165.662
McLaren,NOR,Miami,36,89.746
McLaren,PIA,Miami,35,89.822
Mercedes,RUS,Miami,31,90.318
Ferrari,LEC,Miami,35,90.461
Red Bull,VER,Miami,41,90.466
Williams,ALB,Miami,55,90.482
Ferrari,HAM,Miami,35,90.562
Williams,SAI,Miami,35,90.703
Mercedes,ANT,Miami,27,90.795
Red Bull,TSU,Miami,55,90.964
Racing Bulls,HAD,Miami,51,90.971
Sauber,HUL,Miami,43,91.015
Haas,OCO,Miami,30,91.122
Alpine,GAS,Miami,35,91.159
Aston Martin,ALO,Miami,38,91.287
Aston Martin,STR,Miami,50,91.769
Racing Bulls,LAW,Miami,30,91.770
Sauber,BOR,Miami,21,92.328
Haas,BEA,Miami,24,92.680
Red Bull,VER,Emilia Romagna,58,77.988
Ferrari,HAM,Emilia Romagna,61,78.265
Williams,ALB,Emilia Romagna,63,78.289
McLaren,NOR,Emilia Romagna,63,78.311
McLaren,PIA,Emilia Romagna,56,78.894
Ferrari,LEC,Emilia Romagna,56,79.048
Racing Bulls,HAD,Emilia Romagna,60,79.473
Haas,BEA,Emilia Romagna,52,79.521
Mercedes,RUS,Emilia Romagna,55,79.733
Williams,SAI,Emilia Romagna,58,79.836
Aston Martin,ALO,Emilia Romagna,61,79.894
Red Bull,TSU,Emilia Romagna,60,80.039
Alpine,COL,Emilia Romagna,57,80.345
Alpine,GAS,Emilia Romagna,58,80.398
Sauber,HUL,Emilia Romagna,62,80.401
Racing Bulls,LAW,Emilia Romagna,60,80.473
Aston Martin,STR,Emilia Romagna,58,80.501
Mercedes,ANT,Emilia Romagna,33,80.620
Sauber,BOR,Emilia Romagna,57,80.630
Haas,OCO,Emilia Romagna,3,81.413
McLaren,NOR,Monaco,78,73.221
Mercedes,RUS,Monaco,74,73.405
Mercedes,ANT,Monaco,74,73.518
McLaren,PIA,Monaco,60,73.745
Williams,SAI,Monaco,68,73.988
Ferrari,LEC,Monaco,36,74.055
Ferrari,HAM,Monaco,73,74.090
Red Bull,VER,Monaco,45,74.230
Williams,ALB,Monaco,74,74.597
Haas,BEA,Monaco,6,74.855
Aston Martin,STR,Monaco,67,74.877
Sauber,BOR,Monaco,37,74.884
Red Bull,TSU,Monaco,75,74.913
Haas,OCO,Monaco,34,75.157
Sauber,HUL,Monaco,47,75.223
Alpine,COL,Monaco,30,75.298
Racing Bulls,LAW,Monaco,54,75.321
Aston Martin,ALO,Monaco,15,75.593
Racing Bulls,HAD,Monaco,16,75.981
Alpine,GAS,Monaco,6,78.054
McLaren,PIA,Spain,61,75.743
McLaren,NOR,Spain,61,76.187
Red Bull,VER,Spain,62,77.019
Mercedes,RUS,Spain,62,77.244
Ferrari,LEC,Spain,62,77.259
Sauber,HUL,Spain,63,77.575
Ferrari,HAM,Spain,62,77.706
Racing Bulls,HAD,Spain,63,77.770
Alpine,GAS,Spain,63,77.896
Red Bull,TSU,Spain,46,77.998
Aston Martin,ALO,Spain,66,78.128
Mercedes,ANT,Spain,52,78.255
Sauber,BOR,Spain,51,78.297
Alpine,COL,Spain,41,78.353
Haas,OCO,Spain,46,78.624
Haas,BEA,Spain,63,78.907
Williams,SAI,Spain,65,79.317
Racing Bulls,LAW,Spain,62,79.424
Williams,ALB,Spain,9,80.508
Mercedes,RUS,Canada,63,74.119
McLaren,NOR,Canada,65,74.229
McLaren,PIA,Canada,64,74.255
Ferrari,LEC,Canada,57,74.261
Red Bull,VER,Canada,62,74.287
Williams,SAI,Canada,59,74.389
Mercedes,ANT,Canada,60,74.455
Haas,OCO,Canada,61,74.593
Ferrari,HAM,Canada,64,74.805
Aston Martin,STR,Canada,57,74.902
Alpine,GAS,Canada,63,74.993
Aston Martin,ALO,Canada,58,75.024
Red Bull,TSU,Canada,59,75.358
Sauber,HUL,Canada,65,75.372
Haas,BEA,Canada,62,75.397
Sauber,BOR,Canada,56,75.414
Alpine,COL,Canada,53,76.076
Williams,ALB,Canada,31,76.197
Racing Bulls,HAD,Canada,51,76.292
Racing Bulls,LAW,Canada,52,76.320
McLaren,PIA,Austria,59,67.924
McLaren,NOR,Austria,61,68.272
Ferrari,HAM,Austria,53,68.628
Ferrari,LEC,Austria,56,68.765
Aston Martin,STR,Austria,55,69.214
Sauber,BOR,Austria,60,69.247
Mercedes,RUS,Austria,47,69.372
Sauber,HUL,Austria,57,69.459
Haas,OCO,Austria,55,69.550
Alpine,COL,Austria,44,69.621
Red Bull,TSU,Austria,62,69.802
Aston Martin,ALO,Austria,39,69.935
Haas,BEA,Austria,42,69.960
Racing Bulls,LAW,Austria,58,69.977
Alpine,GAS,Austria,46,70.151
Racing Bulls,HAD,Austria,40,70.204
Williams,ALB,Austria,9,70.641
McLaren,PIA,Great Britain,51,89.337
McLaren,NOR,Great Britain,48,89.734
Ferrari,HAM,Great Britain,49,90.016
Williams,ALB,Great Britain,50,90.047
Red Bull,VER,Great Britain,49,90.179
Aston Martin,ALO,Great Britain,49,90.353
Williams,SAI,Great Britain,52,90.645
Alpine,GAS,Great Britain,48,90.751
Haas,OCO,Great Britain,52,90.818
Ferrari,LEC,Great Britain,50,90.819
Mercedes,RUS,Great Britain,51,90.869
Red Bull,TSU,Great Britain,49,90.873
Haas,BEA,Great Britain,50,90.921
Sauber,HUL,Great Britain,51,90.933
Aston Martin,STR,Great Britain,50,92.088
Mercedes,ANT,Great Britain,9,99.336
Racing Bulls,HAD,Great Britain,9,101.705
Sauber,BOR,Great Britain,1,135.202
Mercedes,ANT,Belgium,32,104.861
Sauber,HUL,Belgium,39,105.068
McLaren,NOR,Belgium,42,105.257
McLaren,PIA,Belgium,43,105.706
Aston Martin,ALO,Belgium,32,105.849
Williams,SAI,Belgium,30,106.073
Red Bull,VER,Belgium,40,106.096
Alpine,COL,Belgium,30,106.104
Ferrari,LEC,Belgium,40,106.174
Ferrari,HAM,Belgium,43,106.534
Mercedes,RUS,Belgium,43,106.566
Racing Bulls,LAW,Belgium,38,106.649
Haas,BEA,Belgium,43,106.709
Haas,OCO,Belgium,44,106.744
Williams,ALB,Belgium,38,106.813
Sauber,BOR,Belgium,41,106.966
Alpine,GAS,Belgium,42,107.177
Aston Martin,STR,Belgium,38,107.212
Red Bull,TSU,Belgium,42,107.241
Racing Bulls,HAD,Belgium,43,107.667
Mercedes,RUS,Hungary,45,79.409
McLaren,PIA,Hungary,56,79.412
Red Bull,VER,Hungary,50,79.576
Williams,SAI,Hungary,53,79.790
McLaren,NOR,Hungary,57,79.918
Sauber,HUL,Hungary,67,80.013
Ferrari,HAM,Hungary,55,80.022
Aston Martin,ALO,Hungary,54,80.113
Ferrari,LEC,Hungary,47,80.440
Racing Bulls,LAW,Hungary,56,80.457
Sauber,BOR,Hungary,48,80.705
Aston Martin,STR,Hungary,55,80.708
Mercedes,ANT,Hungary,54,80.745
Williams,ALB,Hungary,49,80.779
Racing Bulls,HAD,Hungary,48,80.802
Alpine,COL,Hungary,37,80.827
Red Bull,TSU,Hungary,46,81.180
Alpine,GAS,Hungary,46,81.433
Haas,OCO,Hungary,17,81.916
Haas,BEA,Hungary,37,81.989
McLaren,PIA,Netherlands,60,72.271
McLaren,NOR,Netherlands,59,72.379
Red Bull,VER,Netherlands,70,72.921
Alpine,COL,Netherlands,72,73.049
Racing Bulls,HAD,Netherlands,70,73.327
Mercedes,ANT,Netherlands,70,73.480
Williams,ALB,Netherlands,70,73.687
Aston Martin,ALO,Netherlands,42,73.719
Mercedes,RUS,Netherlands,70,73.728
Williams,SAI,Netherlands,58,73.808
Aston Martin,STR,Netherlands,70,73.822
Racing Bulls,LAW,Netherlands,60,73.879
Haas,BEA,Netherlands,70,73.950
Haas,OCO,Netherlands,71,73.986
Sauber,BOR,Netherlands,63,74.307
Red Bull,TSU,Netherlands,71,74.354
Ferrari,LEC,Netherlands,33,74.557
Sauber,HUL,Netherlands,61,74.912
Alpine,GAS,Netherlands,59,75.248
Ferrari,HAM,Netherlands,6,75.684
McLaren,NOR,Italy,53,80.901
Red Bull,VER,Italy,52,81.003
McLaren,PIA,Italy,47,81.245
Ferrari,LEC,Italy,53,81.294
Williams,ALB,Italy,53,81.368
Ferrari,HAM,Italy,50,81.546
Williams,SAI,Italy,47,81.740
Mercedes,RUS,Italy,45,81.800
Haas,BEA,Italy,53,81.820
Mercedes,ANT,Italy,53,81.968
Racing Bulls,HAD,Italy,46,82.133
Sauber,BOR,Italy,51,82.139
Aston Martin,STR,Italy,51,82.164
Alpine,GAS,Italy,52,82.185
Alpine,COL,Italy,48,82.239
Red Bull,TSU,Italy,52,82.712
Racing Bulls,LAW,Italy,49,82.777
Haas,OCO,Italy,48,82.892
Aston Martin,ALO,Italy,23,83.757
Red Bull,VER,Azerbaijan,50,103.388
Mercedes,RUS,Azerbaijan,42,103.754
Racing Bulls,HAD,Azerbaijan,50,103.884
Williams,SAI,Azerbaijan,47,103.972
Ferrari,HAM,Azerbaijan,40,103.977
Mercedes,ANT,Azerbaijan,47,104.091
Williams,ALB,Azerbaijan,51,104.152
McLaren,NOR,Azerbaijan,42,104.155
Ferrari,LEC,Azerbaijan,50,104.274
Haas,BEA,Azerbaijan,31,104.288
Sauber,HUL,Azerbaijan,47,104.370
Red Bull,TSU,Azerbaijan,41,104.434
Racing Bulls,LAW,Azerbaijan,49,104.531
Sauber,BOR,Azerbaijan,45,104.930
Aston Martin,ALO,Azerbaijan,50,105.002
Aston Martin,STR,Azerbaijan,50,105.083
Haas,OCO,Azerbaijan,50,105.388
Alpine,GAS,Azerbaijan,37,105.492
Alpine,COL,Azerbaijan,40,106.055
Ferrari,HAM,Singapore,48,93.808
Alpine,GAS,Singapore,53,94.573
Williams,SAI,Singapore,61,94.963
Mercedes,ANT,Singapore,27,95.303
Sauber,HUL,Singapore,47,95.404
McLaren,PIA,Singapore,31,95.408
McLaren,NOR,Singapore,36,95.555
Racing Bulls,LAW,Singapore,61,95.641
Williams,ALB,Singapore,60,95.648
Red Bull,VER,Singapore,30,95.649
Mercedes,RUS,Singapore,27,95.676
Aston Martin,STR,Singapore,60,95.851
Aston Martin,ALO,Singapore,52,95.862
Ferrari,LEC,Singapore,41,95.983
Haas,BEA,Singapore,56,96.201
Haas,OCO,Singapore,32,96.646
Red Bull,TSU,Singapore,45,96.831
Racing Bulls,HAD,Singapore,54,96.938
Sauber,BOR,Singapore,16,97.126
Alpine,COL,Singapore,17,97.182
Mercedes,ANT,United States,33,97.577
McLaren,NOR,United States,35,97.620
Red Bull,VER,United States,35,97.991
Mercedes,RUS,United States,35,98.224
Ferrari,LEC,United States,47,98.231
Sauber,BOR,United States,39,98.275
Williams,ALB,United States,38,98.328
Ferrari,HAM,United States,55,98.361
Sauber,HUL,United States,54,98.372
McLaren,PIA,United States,55,98.564
Racing Bulls,HAD,United States,54,98.724
Aston Martin,ALO,United States,54,98.789
Red Bull,TSU,United States,54,98.803
Racing Bulls,LAW,United States,53,98.983
Aston Martin,STR,United States,54,99.071
Haas,BEA,United States,32,99.119
Alpine,COL,United States,54,99.173
Haas,OCO,United States,31,99.263
Alpine,GAS,United States,30,99.270
Williams,SAI,United States,3,100.327
Mercedes,RUS,Mexico City,50,80.052
Williams,SAI,Mexico City,48,80.098
McLaren,PIA,Mexico City,53,80.422
Williams,ALB,Mexico City,45,80.480
Aston Martin,STR,Mexico City,45,80.593
Ferrari,HAM,Mexico City,50,80.601
Haas,BEA,Mexico City,51,80.705
McLaren,NOR,Mexico City,45,80.764
Mercedes,ANT,Mexico City,58,80.826
Red Bull,VER,Mexico City,50,81.108
Sauber,BOR,Mexico City,39,81.121
Alpine,COL,Mexico City,50,81.342
Red Bull,TSU,Mexico City,44,81.486
Ferrari,LEC,Mexico City,45,81.588
Aston Martin,ALO,Mexico City,22,81.708
Racing Bulls,HAD,Mexico City,44,81.714
Haas,OCO,Mexico City,65,81.869
Alpine,GAS,Mexico City,43,82.271
Sauber,HUL,Mexico City,14,83.091
Racing Bulls,LAW,Mexico City,4,85.124
Williams,ALB,São Paulo,59,72.400
Red Bull,VER,São Paulo,56,72.447
McLaren,PIA,São Paulo,54,72.742
Red Bull,TSU,São Paulo,49,72.774
Alpine,COL,São Paulo,45,72.816
McLaren,NOR,São Paulo,66,73.040
Aston Martin,STR,São Paulo,56,73.094
Mercedes,RUS,São Paulo,52,73.097
Mercedes,ANT,São Paulo,52,73.123
Aston Martin,ALO,São Paulo,48,73.312
Sauber,HUL,São Paulo,39,73.474
Haas,OCO,São Paulo,10,73.481
Haas,BEA,São Paulo,48,73.483
Williams,SAI,São Paulo,19,73.683
Racing Bulls,HAD,São Paulo,40,73.694
Alpine,GAS,São Paulo,42,73.736
Ferrari,HAM,São Paulo,35,73.844
Racing Bulls,LAW,São Paulo,21,74.029
Ferrari,LEC,São Paulo,1,79.556
Red Bull,VER,Las Vegas,50,93.365
McLaren,NOR,Las Vegas,41,93.965
Mercedes,ANT,Las Vegas,48,93.998
McLaren,PIA,Las Vegas,47,94.086
Ferrari,LEC,Las Vegas,43,94.304
Williams,SAI,Las Vegas,42,94.496
Haas,BEA,Las Vegas,50,94.519
Ferrari,HAM,Las Vegas,49,94.553
Haas,OCO,Las Vegas,48,94.557
Sauber,HUL,Las Vegas,49,94.592
Mercedes,RUS,Las Vegas,50,94.592
Racing Bulls,HAD,Las Vegas,50,94.620
Racing Bulls,LAW,Las Vegas,47,94.837
Red Bull,TSU,Las Vegas,49,94.967
Williams,ALB,Las Vegas,26,95.184
Aston Martin,ALO,Las Vegas,41,95.629
Alpine,GAS,Las Vegas,44,95.674
Alpine,COL,Las Vegas,38,95.780
Sauber,BOR,Las Vegas,1,130.427
McLaren,PIA,Qatar,44,82.996
McLaren,NOR,Qatar,47,83.197
Mercedes,RUS,Qatar,56,83.198
Aston Martin,STR,Qatar,51,83.484
Red Bull,VER,Qatar,50,83.498
Williams,SAI,Qatar,48,83.859
Aston Martin,ALO,Qatar,57,83.940
Mercedes,ANT,Qatar,55,83.955
Racing Bulls,LAW,Qatar,54,83.971
Red Bull,TSU,Qatar,57,84.139
Williams,ALB,Qatar,57,84.261
Racing Bulls,HAD,Qatar,52,84.317
Ferrari,LEC,Qatar,56,84.432
Ferrari,HAM,Qatar,52,84.848
Haas,BEA,Qatar,34,84.930
Haas,OCO,Qatar,36,85.056
Sauber,BOR,Qatar,54,85.233
Alpine,GAS,Qatar,54,85.376
Alpine,COL,Qatar,52,85.644
Sauber,HUL,Qatar,5,88.139
Ferrari,LEC,Abu Dhabi,45,86.725
McLaren,PIA,Abu Dhabi,44,86.765
McLaren,NOR,Abu Dhabi,48,86.818
Sauber,HUL,Abu Dhabi,46,87.050
Red Bull,VER,Abu Dhabi,39,87.625
Aston Martin,STR,Abu Dhabi,52,87.626
Alpine,COL,Abu Dhabi,42,87.710
Alpine,GAS,Abu Dhabi,46,87.767
Mercedes,ANT,Abu Dhabi,34,88.029
Ferrari,HAM,Abu Dhabi,36,88.094
Aston Martin,ALO,Abu Dhabi,54,88.279
Williams,ALB,Abu Dhabi,45,88.367
Red Bull,TSU,Abu Dhabi,44,88.557
Mercedes,RUS,Abu Dhabi,57,88.599
Haas,OCO,Abu Dhabi,56,88.655
Racing Bulls,LAW,Abu Dhabi,39,88.886
Haas,BEA,Abu Dhabi,50,88.976
Williams,SAI,Abu Dhabi,51,89.052
Sauber,BOR,Abu Dhabi,47,89.114
Racing Bulls,HAD,Abu Dhabi,52,89.375
"""

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
