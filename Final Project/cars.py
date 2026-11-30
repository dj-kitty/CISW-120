

import time


records = {

    "Fastest electric car":{

        "Name": "The fastest electric car is the Yanwang U9 Xtreme. It is manufactured by BYD.",
        "Speed": "During the first tests in Germany in 2025, it recorded 308.33 mph, which already beat the current record held by Bugatti. Its last test, done in Abu Dhabi in 2026, hit 312.66 mph.",
        "Power generation": "This car has 4 motors that each spin up to 30,000rpm and generate a total of nearly 3000 hp. The system uses 1200 volts to run",
        "Rarity and price": "Only 30 cars where made and each sold for around 3 million USD, although the car is generally not sold outside of China."


    },
    "Fastest gasoline car":{

        "Name": "The fastest gasoline car in the world is the Bugatti Chiron Super Sport 300+. ",
        "Speed": "This car held the record from 2019 to 2025. It had a top speed of 304.773 mph. The customer versions, however, are limited to 273 mph.",
        "Power generation": "This car uses a 8.0L quad turbocharged W16 engine that generated 1,578 hp and 1,180 lb-ft of torque. This is coupled with a 7-speed dual clutch transmission. ",
        "Rarity and price": "There were only 30 cars made, and sold for around 3.9 million USD. Nowadays, these will sell for 6.86 to 8.5 million USD."
    },
    "Fastest manual car":{

        "Name": "The fastest manual car is the Hennessey Venom GT Spyder. This car also holds the official record for fastest convertible.",
        "Speed": "This car has a top speed of 265.6 mph, and set its record in 2016.",
        "Power generation": "This car uses a 7.0L twin turbocharged V8 making 1,451 hp and 1,287 lb-ft of torque. This is coupled with a 6-speed rear-wheel drive manual transmission.",
        "Rarity and price": "After the first one was built and tested, only three more were made. Surpisingly, those only sold for 1.1 to 1.3 million USD. "

    },
    "Theoretically fastest car":{

        "Name": "The theoretically fastest car is the Koenigsegg Jesko Absolut.",
        "Speed": "The car currently has not completed any runs to see what its top speed is. However, simulations have rated the car for 330 mph. The owner of the company says that finding tires rated for that speed is the main roadblock. This car does, however, hold the record for the fastest half mile time, with 12.76 seconds at 232 mph. It also has the fastest 0-100 gasoline time at 3.6-3.8 seconds.",
        "Power generation": "This car uses a 5.0L twin turbocharged flat-plane V8 making 1,600 hp and 1,106 lb-ft of torque. This is on 8-85 fuel, not racing fuel.",
        "Rarity and price": "There are no official sale records for this car, but there was a record of 125 builds of a combination of this car and its sister car, the Attack, which is track focused whereas this is straighline focused.",


    },
    "Fastest 0-60 electric car":{

        "Note": "Although the new Tesla Roadster is technically the fastest 0-60 electric car, because of its odd design it is featured in 'notable cars'",
        "Name": "The otherwise fastest 0-60 electric car is the Rimac Nevera R.",
        "Speed": "This car has a 0-60 time of 1.72 seconds. It has a top speed of 268.2 mph. It also set the record for 0-400km/h-0 (acclerating to 400km/h then slowing to a stop) with a time of 25.79 seconds. It also has the fastest quarter mile time of 7.9 seconds at 186.41 mph. It also has the fastest 0-100 electric time of 2.96 seconds",
        "Power generation": "This car has four motors generating 2,107 hp.",
        "Rarity and price": "Only 40 cars were made, and they sold for 2.3 million USD."

    },
    "Fastest 0-60 gasoline car":{

        "Name": "The gasoline car with the fastest 0-60 time is the Dodge Challenger SRT Demon 170. ",
        "Speed": "This car has a 0-60 time of 1.66 seconds. It's top speed was limited right off the line to 149 mph, so the top speed in unknown. In drag races, however, the car has reached speeds of 151-152 mph before the limiter cut in.",
        "Power generation": "This car has a 6.2L HEMI V8 with a 3.0L supercharger. This engine generates 1,025 hp and 945 lb-ft of torque on E85 fuel.",
        "Rarity and price": "3,300 of these cars were made, and they sold for around 100,000 USD."

    },
    "Fastest 0-60 manual car":{

        "Name": "The fastest 0-60 in a manual only car was done in a Gordon Murray T.50.",
        "Speed": "This car has a 0-60 time is 2.3 seconds, and has a top speed of 226 mph.",
        "Power generation": "This car uses a 4.0L naturally aspirated V12 making 654 hp and 344 lb-ft of torque. It has a redline limit of 12,100 rpm.",
        "Rarity and price": "Only 100 cars were made, and were originally sold for around 3 million USD. Nowadays, they can sell for 5-8 million USD."

    },
    "Fastest 0-100 manual car":{

        "Name": "The fastest 0-100 manual car is the Hennessey Venom GT, the non-convertible version of the Spyder.",
        "Speed": "This car's 0-100 time is 5.6 seconds. It has a top speed of 270.49 mph.",
        "Power generation": "This car uses a 7.0L twin turbocharged V8 making 1,451 hp and 1,287 lb-ft of torque. This is coupled with a 6-speed rear-wheel drive manual transmission.",
        "Rarity and price ": "13 total of these cars were made, and sold for around 1.1 million USD."

    },

}

notableCars = {
    "Aspark Owl":{

        "Reason": "The Aspark Owl is probably the shortest car in the world. It is not even three feet tall.",
        "Speed": "It has a 0-60 time of 1.72 seconds and a top speed of 272.6 mph, although that was only in testing and the sold cars are limited to 217 mph. It originally held the record for fastest electric car before the Yangwang U9 Xtreme took it. It also holds the records for the fastest electric eighth and quarter mile speed, with the eighth mile at 192.02 mph and the quarter mile at 198.13 mph.",
        "Power generation": "It has four electric motors that generate around 2,000 hp.",
        "Pricing": "These were originally sold for around 2.1 million USD."

    },
    "Tesla Roadster": {

        "Reason": "The Tesla Roadster in its base version already beats the 0-60 record time. But its two other trims utterly destroy it.",
        "Speed": "Before this car came out, the fastest recorded 0-60 time any any car was 0.956 seconds in one of AMZ's prototypes, and the fastest in a racing car was 1.4 by the McMurty Speirling, and the fastest in a production car was 1.66 by the Dodge Challenger SRT Demon 170. The base (performance) model of the Roadster has a time of 1.6, the midlevel (thrust) has a time of 0.9, and the top tier (rocket) has a time of 0.59 seconds.",
        "Power generation": "This car has dual motors for rear wheel drive with an 800-1,000 V setup, and generates 1,341 hp and 1,032 lb-ft of torque. The performance model has a fan underneath the car to suction it to the road, the thrust version has gas thrusters in the rear, and the rocket version has thrusters on the side and bottom that let it 'fly'. That version, however, cannot be bought, you can only be invited to drive it somewhere.",
        "Pricing": "Although official prices have not been released since production has not yet started, the performance version can be reserved for $50,000 and the thrust version for $250,000."

    },
    "Volkswagon I.D. R Pikes Peak": {

        "Reason": "This supercar is from a company that generally does not make them. The crazy part is this supercar was designed, built, tested, and raced in only eight months. Most high end supercars take about half a year just to make. One Reason it was so fast is around 2000 parts were 3-D printed.",
        "Speed":"This car has a 0-60mph time of 2.25 seconds and a top speed of 137-149 mph. This car set multiple records for various tracks around the world, among them the Pikes Peak International Hill Climb and Goodwood.",
        "Power generation": "This car has two axle mounted motors that generate 670-680 hp and 479 lb-ft of torque.",
        "Pricing": "This car is not being sold, since it was just a prototype.",


    },
}

def start():
    print("Would you like to learn about: ")
    print("1: Record-setting cars ")
    print("2: Other notable cars ")
    print("3: None (exit)")
    option = int(input("Please input the number of the option you choose: "))
    if option != 1 and option != 2 and option != 3:
        print("Invalid input. Please try again.")
        start()
    return option

breakLine = "\n*******************************\n"

def showRecords():
    print(breakLine)
    print("Record types:\n")

    i = 1
    for keyword in records.keys():
        print(f"{i}: {keyword}")
        i += 1

    record = int(input("Please enter the number of the option you choose: "))

    print(breakLine)
    recordList = []
    for keyword in records.keys():
        recordList.append(keyword)

    index = record - 1
    toPull = recordList[index]

    for item, info in records[toPull].items():
        print(f"{item}: {info}")

def showOther():
    print(2)

while True:
    option = start()
    print()
    if option == 1:
        showRecords()
    elif option == 2:
        showOther()
    else:
        break
    break
    # print("\n\n")
    # time.sleep(3)