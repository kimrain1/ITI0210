Kodutöö 1 (Path finding on a 2D map)

cave300x300

BFS:
Time taken: 0.1224 seconds
Number of iterations: 47233
Path length: 555 steps

Greedy:
Time taken: 0.0115 seconds
Number of iterations: 3358
Path length: 983 steps

A*:
Time taken: 0.0329 seconds
Number of iterations: 8202
Path length: 555 steps

Selle map'iga oli kõige parem aeg Greedy algoritmil, millele järgnes kohe A*, kuid Greedy tegi peaaegu kaks korda rohkem samme, kui A* ja BFS. A*'il ja BFS'il oli sama palju samme, kuid iteratsioon oli BFS'il kõvasti suurem, peaaegu 6 korda isegi. 

cave600x600

BFS:
Time taken: 0.5563 seconds
Number of iterations: 197804
Path length: 1248 steps

Greedy:
Time taken: 0.0233 seconds
Number of iterations: 6293
Path length: 1974 steps

A*:
Time taken: 0.2324 seconds
Number of iterations: 60472
Path length: 1248 steps

600x600 map'iga on sarnane lugu, Greedy'l on kõige väiksem aeg, kuid kõige rohkem samme, aga iteratsioone on Greedyl samuti kõige vähem. Nii Ajaliselt kui ka iteratsioonide poolest jäi teisele kohale A*. Samme oli BFS'il ja A*'il jälle kõige vähem, mis oli 1248.

cave900x900

BFS:
Time taken: 1.2764 seconds
Number of iterations: 450414
Path length: 1844 steps

Greedy:
Time taken: 0.1047 seconds
Number of iterations: 29496
Path length: 4130 steps

A*:
Time taken: 0.4031 seconds
Number of iterations: 93999
Path length: 1844 steps

900x900 map'iga on sarnane seis nagu kahe eelmisega, Greedy'l kõige väiksem aeg, kõige vähem iteratsioone, kõige rohkem samme. BFS jälle kõige aeglasem ja kõige rohkem iteratsioone, kuid jällegi kõige vähem samme koos A*'ga.

Testimise käigus selgus, et Greedy on kõige kiirem ja teeb kõige vähem iteratsioone, kuid palju rohkem samme kui teised kaks. BFS ja A* leiavad tee kõige väiksemate sammudega, kuid BSF teeb seda aeglasemalt ja teeb palju iteratsioone.
