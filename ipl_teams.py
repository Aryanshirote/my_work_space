class Player:
    
    def __init__(self, jn, pn, r, w,):
        self.j_no =jn
        self.p_name =pn
        self.runs =r
        self.wickets =w
    
    def __str__(self):
        return f"Jersey Number:{self.j_no}\nPlayer name{self.p_name}\nPlayer Runs: {self.runs}\nPlayer Wickets: {self.wickets}"


# CSK Players

cp1 = Player(7, "Mahendra Singh Dhoni", 5082, 0)
cp2 = Player(8, "Ravindra Jadeja", 2664, 152  )
cp3 = Player(25, "Shivam Dube", 1650, 6)
cp4 = Player(31, "Ruturaj gaikwad", 1965, 0)
cp5 = Player(88, "Devon Conway", 924,0)
cp6 = Player(17, "Dewald Brevis", 506,0)
cp7 = Player(28, "rahul Tripathi", 2829, 0)
cp8 = Player(55, "mukesh Choudhary", 0, 17)
cp9 = Player(23, "noor Ahmad", 0, 63)
cp10 = Player(27, "Khaleel Ahmad", 0, 63)
cp11= Player(28, "Rahul Chahar", 102, 65)

# MI Players

miP1 = Player(45, "Rohit Sharma", 6211, 15)
miP2 = Player(23, "Ishan Kishan", 2384, 0)
miP3 = Player(63, "Suryakumar Yadav", 3586, 0)
miP4 = Player(33, "Hardik Pandya", 2309, 53) 
miP5 = Player(9, "Tilak Varma", 740, 0)
miP6 = Player(6, "Tim David", 650, 0)
miP7 = Player(55, "kieron Polard", 3412, 69)
miP8 = Player(93, "Jasprit Bumrah", 56, 145)
miP9 = Player(33, "Piyush Chawla", 609, 174)
miP10 = Player(18, "Nehal Wadhera", 241, 0)
miP11= Player(24, "Arjun Tendular", 13, 2)

# RCB Players

rcbP1  = Player(18, "Virat Kohli", 7971, 4)
rcbP2  = Player(13, "Faf du Plessis", 4239, 0)
rcbP3  = Player(32, "Glenn Maxwell", 2982, 40)
rcbP4  = Player(21, "Dinesh Karthik", 4516, 0)
rcbP5  = Player(19, "Rajat Patidar", 799, 0)
rcbP6  = Player(15, "Anuj Rawat", 391, 0)
rcbP7  = Player(42, "Cameron Green", 312, 11)
rcbP8  = Player(13, "Mohammed Siraj", 120, 78)
rcbP9  = Player(33, "Karn Sharma", 394, 63)
rcbP10 = Player(11, "Akash Deep", 55, 16)
rcbP11 = Player(31, "Mayank Dagar", 102, 12)

# GT Players

gtP1  = Player(7, "Shubman Gill", 3204, 0)
gtP2  = Player(23, "Sai Sudharsan", 1112, 0)
gtP3  = Player(14, "Rahul Tewatia", 1049, 32)
gtP4  = Player(10, "David Miller", 2714, 0)
gtP5  = Player(6, "Wriddhiman Saha", 2793, 0)
gtP6  = Player(7, "Dasun Shanaka", 154, 5)
gtP7  = Player(19, "Rashid Khan", 659, 139)
gtP8  = Player(11, "Mohammed Shami", 83, 133)
gtP9  = Player(24, "Prasidh Krishna", 12, 55)
gtP10 = Player(99, "Sai Kishore", 45, 12)
gtP11 = Player(22, "Jayant Yadav", 192, 40)




ipl_teams = {
    "CSK":[cp1,cp2,cp3,cp4,cp5,cp6,cp7,cp8,cp9,cp10,cp11],
    "MI":[miP1,miP2,miP3,miP4,miP5,miP6,miP7,miP8,miP9,miP10,miP11],
    "RCB":[rcbP1,rcbP2,rcbP3,rcbP4,rcbP5,rcbP6,rcbP7, rcbP8,rcbP9,rcbP10,rcbP11],
    "GT":[gtP1,gtP2,gtP3,gtP4,gtP5,gtP6,gtP7,gtP8,gtP9,gtP10,gtP11]
}




allPlayers = ipl_teams["CSK"] + ipl_teams ["GT"] + ipl_teams["MI"] + ipl_teams["RCB"]
count = 0

for player in allPlayers:
    if player.runs>5000:
        count = count+1
        print(f"\n{count}\n{player.p_name, player.runs}")
print(f"\nThere are total {count} players with more than 5000 runs in the combined teams of CSK MI RCB GT")



