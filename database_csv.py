import shelve, csv

def main():
  setMediaPath()
  read_csv_to_db()
  player_db=shelve.open(getMediaPath("player.db"))
  for k, v in player_db.items():
    print k, ":", type(v)
  player_db.close()
  
def read_csv_to_db():
  file = open(getMediaPath("player.csv"),"r")
  reader=csv.reader(file)
  player_db = shelve.open(getMediaPath("player.db"))
  for row in reader:
    if row[1].isdigit():
      player_db[row[0]]=int(row[1])
    elif "," in row[1]:
      player_db[row[0]] = row[1].split(",")
    else:
      player_db[row[0]]=row[1]
  file.close()
  player_db.close()
  
main()