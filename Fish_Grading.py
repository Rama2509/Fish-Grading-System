"""Fish Grading
According to Indonesian National Standard (SNI) Number 2729:2021 about Sensory Evaluation on Fish"""

import pandas as pd
import os

OPTION_LETTERS = ["A", "B", "C"]
INDICATORS = {
    "Fish Eyes": [
        "A. Convex eyeball, cornea and pupil clear, shiny, specific to the fish species",
        "B. Flat eyeball, cornea slightly cloudy and pupil slightly grayish, somewhat shiny",
        "C. Concave eyeball, cornea cloudy and pupil grayish, not shiny",
    ],
    "Gills": [
        "A. Gill color bright red or reddish-brown with a small amount of slightly cloudy mucus",
        "B. Gill color dark red or reddish-brown, brilliant with very little transparent mucus",
        "C. Gill color gray or brownish-gray with cloudy mucus",
    ],
    "Mucus": [
        "A. Layer of mucus clear, transparent, and brightly shiny",
        "B. Layer of mucus beginning to appear slightly cloudy",
        "C. Thick mucus layer for marine fish, with discoloration",
    ],
    "Flesh": [
        "A. Flesh slices are highly brilliant, species-specific, with very strong muscle tissue integrity",
        "B. Flesh slices are slightly less brilliant, with strong muscle tissue integrity",
        "C. Flesh slices begin to fade, with weaker muscle tissue integrity",
    ],

    "Odors" : [
        "A. Very fresh, with strong species-specific odor",
        "B. Fresh, with less pronounced species-specific odor",
        "C. Neutral, with acidic odor",
    ],

    "Texture" : [
        "A. Dense, compact",
        "B. Dense, but less compact",
        "C. Less dense, not compact"
    ]
}
DATA = ["Species", "Fish Eyes", "Gills", "Mucus", "Flesh", "Odors", "Texture"]
data_fish = {key: [] for key in DATA}
data_fish["Quality"] = []



def borders():
   '''BORDERS'''
   return f"{'='*100:^100}" 

def header():
    '''HEADER'''
    return f"{'🐟 SENSORY EVALUATION ON FISH 🐟':^100}"

def end():
    '''END OF PROGRAMME'''
    return f"{'END OF PROGRAMME':^100} \n{'THANK YOU!':^100} \n{'HAVE A NICE DAY🌞':^100}"

def informations():
    """
    Display initial information and usage instructions for the Fish Sensory Evaluation program.

    This function provides:
        - Reference to Indonesian National Standard (SNI) Number 2729:2021
        - List of sensory indicators (Fish Eyes, Gills, Mucus, Flesh, Odor, Texture)
        - Attention note about freshness classification
        - Instructions for user input (choose A, B, or C)
        - Interpretation of scoring values (A = 9, B = 7, C = 5)

    Returns:
        str: A formatted string containing the information and instructions,
             aligned for console display.
    """
    message_1 = "These indicators are according to SNI Number 2729:2021"
    indicators = ["1. Fish Eyes", "2. Gills", "3. Mucus", "4. Flesh", "5. Odor", "6. Texture"]
    attention = f"{'⚠️  ATTENTION ⚠️':^100}"
    message_2 = f"{'If any of the six indicators scores below 7, the fish will classified as not fresh.':^100}"
    message_3 = f"{'In every question, you must choose either A, B, or C.':^100}"
    message_4 = f"\n{'📝  INTERPRETATION📝':^100}\n"
    message_5 = [
    f"{'A = 9':^100}",
    f"{'B = 7':^100}",
    f"{'C = 5':^100}"
]
    return (
        f"{message_1} \n{'\n'.join(indicators)} {'\n'*2}{attention} \n{message_2} {'\n'*3}{message_3}{message_4}{'\n'.join(message_5)}")

class Fish:
    """
    Represent a fish object with sensory evaluation attributes.

    This class stores information about a fish species and its sensory
    indicators according to Indonesian National Standard (SNI) 2729:2021.
    Each attribute is appended to a global data structure for further
    evaluation.

    Attributes:
        Species (str): The name of the fish species.
        Fish_Eyes (str): Sensory evaluation result for fish eyes (A/B/C).
        Gills (str): Sensory evaluation result for gills (A/B/C).
        Mucus (str): Sensory evaluation result for mucus (A/B/C).
        Flesh (str): Sensory evaluation result for flesh (A/B/C).
        Odor (str): Sensory evaluation result for odor (A/B/C).
        Texture (str): Sensory evaluation result for texture (A/B/C).

    Methods:
        __init__(Species, Fish_Eyes, Gills, Mucus, Flesh, Odor, Texture):
            Initialize a Fish object with given attributes and update
            global data structures. Automatically triggers evaluation().
    """

    def __init__(self, Species, Fish_Eyes, Gills, Mucus, Flesh, Odor, Texture):
        values = [Species, Fish_Eyes, Gills, Mucus, Flesh, Odor, Texture]
        for key, value in zip(DATA, values):
            setattr(self, key, value)
            data_fish[key].append(value)
        evaluation()

def user():
    """
    Collect user input for fish sensory evaluation.

    This function iterates through the global DATA list, prompting the user
    to input values for each indicator. For "Species", the input is taken
    directly and converted to uppercase. For sensory indicators (Fish Eyes,
    Gills, Mucus, Flesh, Odor, Texture), the function displays available
    options and validates user input to ensure only A, B, or C are accepted.

    Invalid inputs trigger an error message and re-prompt until valid input
    is provided. The collected values are then passed to the Fish class
    constructor to create a new Fish object.

    Returns:
        Fish: An instance of the Fish class initialized with user-provided values.
    """
    values = []
    for i in DATA:
        if i == "Species":
            val = input(f"Input {i}{'\t'*3}: ").upper()
        else:
            for option in INDICATORS[i]:
                print(f"\n{option}\n")

            while True:
                val = input(f"Input {i}{'\t'*3}: ").upper()
                if val in OPTION_LETTERS:
                    break
                else:
                    print(f"\n{'INVALID INPUT!':^100} \n{'TYPE A, B, or C\n':^100}")
        values.append(val)
    return Fish(*values)

def evaluation():
    """
    Evaluate the freshness quality of the most recently added fish.

    This function retrieves the latest sensory indicator values from
    the global `data_fish` dictionary (excluding species). If any of
    the indicators is "C" (score = 5), the fish is classified as
    "Not Qualified". Otherwise, the fish is classified as "Qualified".

    The resulting quality classification is appended to the global
    `data_fish["Quality"]` list.

    Returns:
        None
    """

    last_data = [data_fish[key][-1] for key in DATA if key != "Species"]
    if "C" in last_data:
        quali = "Not Qualified"
    else:
        quali = "Qualified"

    data_fish["Quality"].append(quali)

def summary():
    """
    Generate a summary table of fish sensory evaluation results.

    This function constructs a pandas DataFrame from the global
    `data_fish` dictionary, which contains species names, sensory
    indicator values, and quality classifications. The DataFrame
    index is adjusted to start from 1 for readability.

    Returns:
        pandas.DataFrame: A table summarizing all fish data entries.
    """

    tabel = pd.DataFrame(data_fish)
    tabel.index = range(1, len(data_fish['Species'])+1)
    return tabel

# Show UI
while True:
    os.system("cls" if os.name == "nt" else clear)
    print(borders())
    print(header())
    print(borders())
    print()
    print(informations())
    print()
    
    user()


    while True:
        isContinue = input(f"\nWould you continue? (yes/no){'\t'}: ")
        if isContinue.lower() in ["yes", "no"]:
            break
        else:
            print("INVALID! Please input either yes or no")
    
    if isContinue.lower() == "no":
        break

print()
print(summary())
print(borders())
print(end())
print(borders())
